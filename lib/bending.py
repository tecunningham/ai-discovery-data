"""Fit a pre-trend, extrapolate it, and measure what happened next.

The reference-trend collection in `trends/` holds series chosen for one
property the discovery series are not chosen for: a long stretch that is close
to straight, on a linear or a log axis. That stretch is what makes a later
departure measurable rather than merely visible, and it is what makes the
question "has this curve bent?" answerable with a number.

Three quantities are computed here and used by both dashboards.

*Deviation.* Fit an ordinary least squares line to the transformed series over
a window ending at a break year, extrapolate, and take the residual of each
later observation. In log space the residual exponentiates to a factor — "3.1x
further along than the fitted trend predicted".

*Years ahead.* Divide that residual by the fitted slope. The result is in
years: how much earlier the observed level arrived than the pre-trend said it
would. It carries the direction of improvement automatically, because a series
where lower is better has a negative slope and a beating observation has a
negative residual, so the quotient is positive either way. It is the one
quantity on this collection's axes that is comparable between a marathon
record, an atomic clock and the distance to the nearest known black hole.

*Break.* Scan every candidate break year, fit two independent lines, and take
the split that minimises the residual sum of squares; the Chow statistic
against a single line says how much that split buys. A series with no bend
returns a best break with a small statistic, which is the result, not a
failure.

Everything is ordinary least squares on stdlib floats. No fitting happens in
the browser: `tools/build_dashboards.py` evaluates this module over the grid of
control settings the pages offer and inlines the coefficients, so a reader
moving a slider is reading this code's output rather than a second
implementation of it.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRENDS = ROOT / "trends"

# Fits need enough span to have a slope that is not an artifact of two adjacent
# observations, and enough points to have a residual at all. The point floor is
# deliberately low. Raising it to five would drop the series this collection was
# built around: the distance to the nearest known black hole has three
# observations before 2026, and a three-point fit is exactly what the chart that
# prompted these pages drew. Hiding that would answer the question by refusing
# to ask it. Instead every fit reports its n, a fit under THIN_POINTS is badged,
# and the aggregate statistics exclude thin fits unless the reader asks for them.
MIN_POINTS = 3
THIN_POINTS = 5
MIN_SPAN_YEARS = 8.0


def year_fraction(value: str) -> float:
    """A date as a decimal year: `1987`, `1987-06` and `1987-06-30` all work.

    Mirrors lib/chart.py's function of the same name so the dashboards and the
    committed PNGs put an observation at the same place on the axis. It is
    restated rather than imported because this module is stdlib-only and
    lib/chart.py pulls in matplotlib.
    """
    parts = [int(part) for part in str(value).strip().split("-")]
    if len(parts) == 1:
        return float(parts[0])
    if len(parts) == 2:
        return parts[0] + (parts[1] - 0.5) / 12
    day = date(*parts[:3])
    return day.year + (day.timetuple().tm_yday - 1) / 365.25


@dataclass(frozen=True)
class Fit:
    """One least-squares line through transformed observations."""

    slope: float
    intercept: float
    n: int
    sigma: float          # residual standard deviation, with n-2 denominator
    t_mean: float
    sxx: float            # sum of squared deviations of t about its mean
    r2: float
    t_first: float
    t_last: float
    ssr: float

    def at(self, t: float) -> float:
        return self.intercept + self.slope * t

    def se_mean(self, t: float) -> float:
        """Standard error of the fitted line itself at t."""
        if self.sxx <= 0:
            return float("inf")
        return self.sigma * math.sqrt(1 / self.n + (t - self.t_mean) ** 2 / self.sxx)

    def se_pred(self, t: float) -> float:
        """Standard error of a single new observation at t.

        The extra 1 under the root is the observation's own scatter. It is the
        right band for "would this point have surprised the earlier trend?",
        which is the question both dashboards ask; `se_mean` would ask instead
        whether the trend line had moved, which is not it.
        """
        if self.sxx <= 0:
            return float("inf")
        return self.sigma * math.sqrt(
            1 + 1 / self.n + (t - self.t_mean) ** 2 / self.sxx
        )

    def as_dict(self) -> dict:
        return {
            "slope": self.slope,
            "intercept": self.intercept,
            "n": self.n,
            "sigma": self.sigma,
            "tMean": self.t_mean,
            "sxx": self.sxx,
            "r2": self.r2,
            "tFirst": self.t_first,
            "tLast": self.t_last,
        }


def ols(ts: list[float], zs: list[float]) -> Fit | None:
    """Least squares of z on t, or None when the sample cannot support one."""
    n = len(ts)
    if n < 3 or n != len(zs):
        return None
    t_mean = sum(ts) / n
    z_mean = sum(zs) / n
    sxx = sum((t - t_mean) ** 2 for t in ts)
    if sxx <= 0:
        return None
    sxy = sum((t - t_mean) * (z - z_mean) for t, z in zip(ts, zs))
    slope = sxy / sxx
    intercept = z_mean - slope * t_mean
    residuals = [z - (intercept + slope * t) for t, z in zip(ts, zs)]
    ssr = sum(r * r for r in residuals)
    sigma = math.sqrt(ssr / (n - 2)) if n > 2 else 0.0
    szz = sum((z - z_mean) ** 2 for z in zs)
    r2 = 1 - ssr / szz if szz > 0 else 1.0
    return Fit(slope=slope, intercept=intercept, n=n, sigma=sigma, t_mean=t_mean,
               sxx=sxx, r2=r2, t_first=min(ts), t_last=max(ts), ssr=ssr)


@dataclass
class Series:
    """A reference trend, in native units and in the units the fit works in."""

    slug: str
    title: str
    subtitle: str
    unit: str
    direction: str        # "higher_better" | "lower_better"
    scale: str            # "log" | "linear"
    domain: str
    kind: str             # "record" | "count" | "level"
    pre_trend: str
    bend: str
    ai_exposure: str
    upstream: list[str]
    caveats: list[str]
    # Observations after this date are drawn but never fitted against. It is for
    # a series whose recent tail is a known artifact of the source rather than a
    # measurement: minor-planet numbering lags discovery by years, so the last
    # fifteen bins are an undercount that will be revised upward, and fitting
    # through them would manufacture a deceleration that is not there.
    valid_through: float | None
    # Where the straight stretch starts. Every series in this collection was
    # chosen for having one, and where it starts is a judgment the source makes
    # in prose ("log-linear from 1995 to 2013") rather than a column; it is
    # recorded in trends/curation.json with that prose as the reason. Fitting
    # from the first row instead would, for the largest known prime, average
    # four centuries of hand computation into the slope and report the 2024
    # record as a century ahead of trend.
    fit_from: float | None
    # The break the source itself names — the instrument, the release, the rule
    # change. The dashboards default to it, and offer the best data-driven split
    # and a common year as the alternatives.
    break_at: float | None
    # "regular" means the series has the straight stretch this collection
    # selects for. "irregular" is declared, not inferred: a series whose shape
    # is set by when an instrument was switched on cannot be extrapolated, and
    # saying so is the finding. Irregular series are drawn and are excluded from
    # the aggregate statistics unless the reader asks for them.
    trend_quality: str
    t: list[float] = field(default_factory=list)
    y: list[float] = field(default_factory=list)
    labels: list[str] = field(default_factory=list)
    credits: list[str] = field(default_factory=list)
    confidences: list[str] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    annual: list[tuple[float, float]] = field(default_factory=list)

    # ---- transform -------------------------------------------------------

    def to_z(self, value: float) -> float:
        if self.scale == "log":
            if value <= 0:
                raise ValueError(f"{self.slug}: log scale needs positive values")
            return math.log10(value)
        return value

    def from_z(self, z: float) -> float:
        return 10 ** z if self.scale == "log" else z

    @property
    def z(self) -> list[float]:
        return [self.to_z(value) for value in self.y]

    @property
    def improving_sign(self) -> int:
        return -1 if self.direction == "lower_better" else 1

    def level_at(self, t: float) -> float | None:
        """The series' standing value at t: the last observation at or before t.

        A record series is a staircase and a cumulated count series is a
        staircase too, so "where had this reached by then?" is the same lookup
        for both. A level series is not a staircase, but the last reading before
        t is still the only answer available at t, which is the quantity a
        forecast made then would be scored against. Before the first observation
        there is no answer.
        """
        standing = None
        for ti, yi in zip(self.t, self.y):
            if ti <= t:
                standing = yi
            else:
                break
        return standing

    # ---- fits ------------------------------------------------------------

    def window(self, start: float | None, end: float) -> tuple[list[float], list[float]]:
        ts, zs = [], []
        if self.valid_through is not None:
            end = min(end, self.valid_through)
        for ti, yi in zip(self.t, self.y):
            if ti > end:
                continue
            if start is not None and ti < start:
                continue
            ts.append(ti)
            zs.append(self.to_z(yi))
        return ts, zs

    def fit(self, start: float | None, end: float) -> Fit | None:
        ts, zs = self.window(start, end)
        if len(ts) < MIN_POINTS or (max(ts) - min(ts)) < MIN_SPAN_YEARS:
            return None
        return ols(ts, zs)

    def deviations(self, fit: Fit, after: float) -> list[dict]:
        """Every observation after the break, against the extrapolated line."""
        out = []
        for ti, yi, label in zip(self.t, self.y, self.labels):
            if ti <= after:
                continue
            if self.valid_through is not None and ti > self.valid_through:
                continue
            z = self.to_z(yi)
            residual = z - fit.at(ti)
            se = fit.se_pred(ti)
            out.append({
                "t": ti,
                "value": yi,
                "label": label,
                "residual": residual,
                "factor": self.from_z(residual) if self.scale == "log" else None,
                "sigmas": residual / se if se and math.isfinite(se) else None,
                "yearsAhead": residual / fit.slope if fit.slope else None,
            })
        return out


def chow_scan(series: Series, *, start: float | None = "declared",
              min_gap: float = MIN_SPAN_YEARS) -> dict | None:
    """Best two-segment split of the series, and what the split buys.

    Both segments are fitted independently — the line is allowed to jump at the
    break as well as turn — because several of these series do jump: a new
    instrument does not ease a record down, it drops it. The statistic is the
    usual Chow F against one line over the whole span, 2 and n-4 degrees of
    freedom.
    """
    if start == "declared":
        start = series.fit_from
    ts, zs = series.window(start, float("inf"))
    n = len(ts)
    if n < 2 * MIN_POINTS:
        return None
    whole = ols(ts, zs)
    if whole is None:
        return None
    best = None
    for index in range(MIN_POINTS, n - MIN_POINTS + 1):
        left_t, left_z = ts[:index], zs[:index]
        right_t, right_z = ts[index:], zs[index:]
        if (left_t[-1] - left_t[0]) < min_gap or (right_t[-1] - right_t[0]) < min_gap:
            continue
        left = ols(left_t, left_z)
        right = ols(right_t, right_z)
        if left is None or right is None:
            continue
        ssr = left.ssr + right.ssr
        if best is None or ssr < best["ssr"]:
            best = {
                "ssr": ssr,
                "index": index,
                # The break sits between the last pre point and the first post
                # point; naming either would put it a step early or late.
                "break": (left_t[-1] + right_t[0]) / 2,
                "left": left,
                "right": right,
            }
    if best is None:
        return None
    df_denominator = n - 4
    if df_denominator <= 0 or best["ssr"] <= 0:
        f_stat = float("inf") if whole.ssr > best["ssr"] else 0.0
    else:
        f_stat = ((whole.ssr - best["ssr"]) / 2) / (best["ssr"] / df_denominator)
    left, right = best["left"], best["right"]
    return {
        "break": best["break"],
        "f": f_stat,
        "n": n,
        "leftSlope": left.slope,
        "rightSlope": right.slope,
        "slopeRatio": right.slope / left.slope if left.slope else None,
        "left": left.as_dict(),
        "right": right.as_dict(),
    }


def backtest(series: Series, horizons: list[int], *,
             window: float | None = None) -> list[dict]:
    """Refit at each origin, extrapolate, and score against what happened.

    The origin runs over the series' own observation dates: at each one, fit
    everything up to and including it, then ask where the line says the series
    will stand `h` years later and compare with where it actually stood. This
    is the question the dashboards call naive extrapolation, and it is the same
    arithmetic as the pre-trend fit — only repeated at every vintage, so the
    error can be read against the horizon and against the calendar.
    """
    out = []
    last_t = series.t[-1] if series.t else None
    if last_t is None:
        return out
    if series.valid_through is not None:
        last_t = min(last_t, series.valid_through)
    for origin in series.t:
        if origin > last_t:
            continue
        start = origin - window if window else None
        fit = series.fit(start, origin)
        if fit is None:
            continue
        for horizon in horizons:
            target = origin + horizon
            if target > last_t:
                continue
            actual = series.level_at(target)
            if actual is None:
                continue
            predicted_z = fit.at(target)
            actual_z = series.to_z(actual)
            residual = actual_z - predicted_z
            out.append({
                "origin": origin,
                "horizon": horizon,
                "target": target,
                "predicted": series.from_z(predicted_z),
                "actual": actual,
                "residual": residual,
                "logRatio": residual if series.scale == "log" else None,
                "sigmas": (residual / fit.se_pred(target)
                           if math.isfinite(fit.se_pred(target)) else None),
                "yearsAhead": residual / fit.slope if fit.slope else None,
                "fitN": fit.n,
            })
    return out


# ---- loading -------------------------------------------------------------

_NUMBER = re.compile(r"^-?\d+(\.\d+)?([eE][-+]?\d+)?$")


def _number(value: str, where: str) -> float:
    text = (value or "").strip().replace(",", "")
    if not _NUMBER.match(text):
        raise ValueError(f"{where}: {value!r} is not a bare number")
    return float(text)


def load_curation(directory: Path | None = None) -> dict:
    """Editorial corrections applied on top of each series' delivered header.

    The JSON beside each CSV describes the series as its source gives it. What
    this collection does with it — where the usable record stops, whether the
    series has the straight stretch the pages select for — is a judgment made
    here, so it is kept in one visible file with a reason attached to every
    entry rather than edited into files that otherwise mirror upstream. Refetch
    a series and these survive.
    """
    path = (directory or TRENDS) / "curation.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8")).get("series", {})


def load_series(slug: str, directory: Path | None = None,
                curation: dict | None = None) -> Series:
    """Read one reference trend: its CSV of observations and its JSON header."""
    directory = directory or (TRENDS / "series")
    meta = json.loads((directory / f"{slug}.json").read_text(encoding="utf-8"))
    if curation is None:
        curation = load_curation(directory.parent)
    meta.update(curation.get(slug, {}))
    rows = []
    import csv as _csv
    with (directory / f"{slug}.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(_csv.DictReader(handle))
    series = Series(
        slug=meta["slug"],
        title=meta["title"],
        subtitle=meta.get("subtitle", ""),
        unit=meta.get("unit", ""),
        direction=meta.get("direction", "higher_better"),
        scale=meta.get("scale", "linear"),
        domain=meta.get("domain", "other"),
        kind=meta.get("kind", "record"),
        pre_trend=meta.get("pre_trend", ""),
        bend=meta.get("bend", ""),
        ai_exposure=meta.get("ai_exposure", ""),
        upstream=meta.get("upstream", []),
        caveats=meta.get("caveats", []),
        valid_through=(year_fraction(meta["valid_through"])
                       if meta.get("valid_through") else None),
        fit_from=(year_fraction(meta["fit_from"]) if meta.get("fit_from") else None),
        break_at=(year_fraction(meta["break_at"]) if meta.get("break_at") else None),
        trend_quality=meta.get("trend_quality", "regular"),
    )
    parsed = []
    for line, row in enumerate(rows, 2):
        where = f"{slug}.csv:{line}"
        parsed.append((
            year_fraction(row["date"]),
            _number(row["value"], where),
            (row.get("label") or "").strip(),
            (row.get("credit") or "unknown").strip(),
            (row.get("confidence") or "medium").strip(),
            (row.get("source_url") or "").strip(),
            (row.get("note") or "").strip(),
        ))
    parsed.sort(key=lambda item: item[0])

    if series.kind == "count":
        # The CSV holds a per-period count; the curve the dashboards fit is the
        # running total, because that is the thing with a trend. The annual
        # counts are kept so a panel can show them underneath.
        series.annual = [(item[0], item[1]) for item in parsed]
        running = 0.0
        for item in parsed:
            running += item[1]
            series.t.append(item[0])
            series.y.append(running)
            series.labels.append(item[2])
            series.credits.append(item[3])
            series.confidences.append(item[4])
            series.sources.append(item[5])
            series.notes.append(item[6])
    else:
        for item in parsed:
            series.t.append(item[0])
            series.y.append(item[1])
            series.labels.append(item[2])
            series.credits.append(item[3])
            series.confidences.append(item[4])
            series.sources.append(item[5])
            series.notes.append(item[6])
        if series.kind == "record":
            _assert_monotone(series)
    return series


def _assert_monotone(series: Series) -> None:
    """A record series must be a staircase; a level series stays as given.

    A row that is not a record at the time it was set is a data error rather
    than a shape the dashboards should accommodate, and it would bias every fit
    through it. The check names the offending row so it can be removed from the
    CSV rather than silently dropped here.
    """
    sign = series.improving_sign
    for index in range(1, len(series.y)):
        previous, current = series.y[index - 1], series.y[index]
        if sign * (current - previous) < 0:
            raise ValueError(
                f"{series.slug}: row {index + 1} ({series.labels[index]!r}, "
                f"{current}) is worse than the standing record {previous}; a "
                "record series holds only rows that were records when set"
            )


def load_all(directory: Path | None = None) -> list[Series]:
    directory = directory or (TRENDS / "series")
    curation = load_curation(directory.parent)
    slugs = sorted(path.stem for path in directory.glob("*.json"))
    return [load_series(slug, directory, curation) for slug in slugs]
