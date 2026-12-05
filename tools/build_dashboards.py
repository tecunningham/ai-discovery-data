#!/usr/bin/env python3
"""Generate the four cross-series pages in docs/ that are built from `trends/`.

    python3 tools/build_dashboards.py

Two pairs of pages:

  records    bending.html         is a discovery record off its own pre-trend?
             forecast-error.html  what was extrapolating that trend worth?
  forecasts  forecast-skill.html  has realised forecast error fallen over decades?
             forecast-2026.html   is that error off its own path in 2026?

`trends/` holds reference trends — series chosen because a long stretch of each
is close to straight on a linear or a log axis. The problem folders answer
"what happened?"; these pages answer "was it off trend, and by how much?",
which needs a different selection rule and so lives in a different directory.

`bending.html` fits a pre-trend up to a break year the reader chooses,
extrapolates it, and shows every later observation against that extrapolation —
in native units in the small multiples, and in years ahead of schedule in the
overlay, which is the one axis a marathon record and an atomic clock share.

`forecast-skill.html` asks a different question with the same arithmetic:
in the domains that forecast the same thing over and over and publish their own
scores — weather, elections, macroeconomics, actuarial projection, sport,
epidemics — has the realised error actually fallen, and how fast? Those series
live in `trends/skill/` and are verification statistics, not records.

`forecast-2026.html` is the second half of that question: the same kind of
series at monthly, quarterly or weekly frequency (`trends/skill-hf/`), each
2026 period held against the same period of earlier years. The two pages open
with one shared statement of the question, how it is measured and the main
findings, which lives in tools/dashboard_question.py.

`forecast-error.html` asks what that extrapolation was worth. It refits at every
vintage in each series' own history, scores the forecast against what happened,
and puts the result beside published institutional forecasts of the same shape
— the IEA's solar projections, the EIA's oil price, the IPCC's temperature
paths, forecasters' AI benchmark predictions.

No fitting happens in the browser. lib/bending.py is evaluated here over the
whole grid of control settings the pages offer and the coefficients are inlined,
so moving a slider evaluates a stored line rather than running a second
implementation of the regression. The pages are self-contained apart from the
Vega-Lite CDN, matching the model tools/build_docs.py already uses.
"""

from __future__ import annotations

import html
import json
import re
import math
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.bending import (  # noqa: E402
    MIN_POINTS,
    MIN_SPAN_YEARS,
    THIN_POINTS,
    Series,
    backtest,
    chow_scan,
    load_all,
    year_fraction,
)

DOCS = ROOT / "docs"
TRENDS = ROOT / "trends"
REPO_BASE = "https://github.com/tecunningham/ai-discovery-data"
BLOB_BASE = f"{REPO_BASE}/blob/main"

AS_OF = date(2026, 12, 4)

# The fit windows the pages offer. "declared" starts at the series' own
# fit_from, the beginning of the straight stretch its source describes, and is
# the default; "all" takes every observation up to the break, which for a series
# with a pre-machine era is a different and usually worse question; the numbered
# windows cut the fit to the last N years before the break, which is how a
# reader asks whether a series' recent behaviour alone predicted what came next.
WINDOWS: list[tuple[str, object]] = [
    ("declared", "declared"), ("all", None), ("20", 20.0), ("30", 30.0),
    ("50", 50.0),
]
HORIZONS = [1, 2, 3, 5, 10, 15, 20]

# lib/chart.py's palette, restated so the dashboards read as the same
# collection as the committed PNGs and the per-series pages.
AI = "#c1442f"
HUMAN = "#2f6cc1"
NEUTRAL = "#aaaaaa"
INK = "#1f2328"
MUTED = "#57606a"

DOMAIN_COLOURS = {
    "astronomy": "#4c6ef5",
    "computing": "#c1442f",
    "mathematics": "#0b7285",
    "materials": "#c98a00",
    "energy": "#e8590c",
    "biology": "#2b8a3e",
    "physics": "#7048e8",
    "human-performance": "#868e96",
    "climate": "#1098ad",
    "ai": "#c1442f",
    # the forecast-skill page's own domains
    "weather": "#1098ad",
    "elections": "#7048e8",
    "macroeconomics": "#c98a00",
    "judgmental": "#c1442f",
    "finance": "#5c940d",
    "medicine": "#d6336c",
    "actuarial": "#2b8a3e",
    "sport": "#868e96",
    "epidemiology": "#c1442f",
    "other": "#777777",
}


def _round(value, digits: int = 7):
    """Trim float noise so the inlined JSON stays small and stable.

    Significant digits rather than decimal places: the payload carries both
    0.0000000012 (a clock uncertainty) and 41024320 (a prime's digit count), and
    rounding either to a fixed number of places throws away one or the other.
    """
    if value is None:
        return None
    if isinstance(value, float):
        if not math.isfinite(value):
            return None
        if value == 0:
            return 0
        exponent = math.floor(math.log10(abs(value)))
        rounded = round(value, digits - 1 - exponent)
        return int(rounded) if rounded.is_integer() and abs(rounded) < 1e15 else rounded
    return value


def _clean(obj):
    if isinstance(obj, dict):
        return {key: _clean(value) for key, value in obj.items()}
    if isinstance(obj, list):
        return [_clean(item) for item in obj]
    return _round(obj)


# ---------------------------------------------------------------- series ----

_CURATION: dict = {}


def series_meta(series: Series) -> dict:
    """The curation entry for a series, for the reasons shown on its card."""
    return _CURATION.get(series.slug, {})


def break_candidates(series: Series) -> list[int]:
    """Integer break years a fit could actually be made at.

    A break needs MIN_POINTS observations and MIN_SPAN_YEARS of span behind it,
    so the slider should not offer years where every panel would go blank.
    Older than sixty years back the grid thins to one year in five: a series
    running from 1801 would otherwise carry two hundred stored fits per window
    for a stretch nobody sets a break in, and the page has to ship all of them.
    The series' own declared break and best split are always kept, whenever they
    fall, so the two default modes are never snapped to a coarse grid.
    """
    if len(series.t) < MIN_POINTS:
        return []
    last = series.valid_through if series.valid_through is not None else series.t[-1]
    earliest = max(series.t[MIN_POINTS - 1], series.t[0] + MIN_SPAN_YEARS)
    first_year, last_year = math.ceil(earliest), math.floor(last)
    dense_from = max(first_year, last_year - 60)
    years = {year for year in range(first_year, dense_from) if year % 5 == 0}
    years.update(range(dense_from, last_year + 1))
    for pinned in (series.break_at, (chow_scan(series) or {}).get("break")):
        if pinned is not None and first_year <= math.floor(pinned) <= last_year:
            years.add(math.floor(pinned))
    return sorted(years)


def series_payload(series: Series) -> dict:
    fits: dict[str, dict] = {}
    for year in break_candidates(series):
        for name, span in WINDOWS:
            if span == "declared":
                start = series.fit_from
            elif span is None:
                start = None
            else:
                start = year - span
            fit = series.fit(start, float(year))
            if fit is not None:
                fits[f"{name}|{year}"] = fit.as_dict()
    chow = chow_scan(series)
    vintages = []
    for origin in series.t:
        if series.valid_through is not None and origin > series.valid_through:
            continue
        fit = series.fit(series.fit_from, origin)
        if fit is not None:
            vintages.append({"origin": origin, **fit.as_dict()})
    points = [
        {
            "t": t, "y": y, "label": label, "credit": credit,
            "confidence": confidence, "url": url, "note": note[:160],
            "fitted": series.valid_through is None or t <= series.valid_through,
        }
        for t, y, label, credit, confidence, url, note in zip(
            series.t, series.y, series.labels, series.credits,
            series.confidences, series.sources, series.notes)
    ]
    return _clean({
        "slug": series.slug,
        "title": series.title,
        "subtitle": series.subtitle,
        "unit": series.unit,
        "direction": series.direction,
        "scale": series.scale,
        "domain": series.domain,
        "kind": series.kind,
        "preTrend": series.pre_trend,
        "bend": series.bend,
        "aiExposure": series.ai_exposure,
        "trendQuality": series.trend_quality,
        "validThrough": series.valid_through,
        "fitFrom": series.fit_from,
        "breakAt": series.break_at,
        "curation": {key: value for key, value in [
            ("fitFromReason", series_meta(series).get("fit_from_reason")),
            ("breakAtReason", series_meta(series).get("break_at_reason")),
            ("validThroughReason", series_meta(series).get("valid_through_reason")),
            ("trendQualityReason", series_meta(series).get("trend_quality_reason")),
            ("kindReason", series_meta(series).get("kind_reason")),
        ] if value},
        "upstream": series.upstream,
        "caveats": series.caveats,
        "points": points,
        "annual": [{"t": t, "v": v} for t, v in series.annual],
        "breaks": break_candidates(series),
        "fits": fits,
        "chow": chow,
        "vintages": vintages,
        "backtest": [
            {"o": row["origin"], "h": row["horizon"], "p": row["predicted"],
             "a": row["actual"], "y": row["yearsAhead"], "s": row["sigmas"],
             "n": row["fitN"]}
            for row in backtest(series, HORIZONS, window=None)
        ],
    })


# -------------------------------------------------------------- forecasts ----

def load_forecast_topics() -> list[dict]:
    """Read trends/forecasts/: a JSON header, a forecast CSV, an actuals CSV."""
    import csv

    directory = TRENDS / "forecasts"
    if not directory.exists():
        return []
    from lib.bending import load_curation
    import json as _json
    path = TRENDS / "curation.json"
    curation = (_json.loads(path.read_text(encoding="utf-8")).get("forecasts", {})
                if path.exists() else {})
    del load_curation
    topics = []
    for meta_path in sorted(directory.glob("*.json")):
        slug = meta_path.stem
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta.update(curation.get(slug, {}))
        forecasts_path = directory / f"{slug}-forecasts.csv"
        actual_path = directory / f"{slug}-actual.csv"
        if not forecasts_path.exists() or not actual_path.exists():
            print(f"  skipping {slug}: missing a CSV")
            continue
        with forecasts_path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        # Notes and source URLs repeat almost verbatim down a transcribed
        # table — one sentence of provenance per row, the same sentence for a
        # whole edition. Stored inline they are most of the page's bytes, so
        # they go into a table the rows index into.
        strings: list[str] = []
        index: dict[str, int] = {}

        def intern(text: str) -> int | None:
            text = (text or "").strip()
            if not text:
                return None
            if text not in index:
                index[text] = len(strings)
                strings.append(text)
            return index[text]

        forecasts = [
            {
                "vintage": year_fraction(row["vintage"]),
                "vintageLabel": row["vintage"],
                "target": year_fraction(row["target"]),
                "value": float(str(row["forecast_value"]).replace(",", "")),
                "scenario": (row.get("scenario") or "central").strip(),
                "forecaster": (row.get("forecaster") or "").strip(),
                "confidence": (row.get("confidence") or "medium").strip(),
                "u": intern(row.get("source_url")),
                "n": intern((row.get("note") or "")[:300]),
            }
            for row in rows
        ]
        with actual_path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        actual = [
            {
                "t": year_fraction(row["date"]),
                "v": float(str(row["value"]).replace(",", "")),
                "u": intern(row.get("source_url")),
                "n": intern((row.get("note") or "")[:300]),
            }
            for row in rows
        ]
        actual.sort(key=lambda item: item["t"])
        topics.append(_clean({
            "slug": slug,
            "title": meta.get("title", slug),
            "subtitle": meta.get("subtitle", ""),
            "unit": meta.get("unit", ""),
            "scale": meta.get("scale", "linear"),
            "errorMetric": meta.get("error_metric", "ratio"),
            "chart": meta.get("chart", "fan"),
            "chartReason": meta.get("chart_reason", ""),
            "domain": meta.get("domain", "other"),
            "bias": meta.get("direction_of_bias", ""),
            # Some topics have an "actual" series that is only independent of
            # the forecaster over part of its span. Scoring the rest would
            # measure the forecaster against its own nowcast.
            "scoreFrom": (year_fraction(str(meta["score_from"]))
                          if meta.get("score_from") else None),
            "scoreFromReason": meta.get("score_from_reason", ""),
            "upstream": meta.get("upstream", []),
            "caveats": meta.get("caveats", []),
            "forecasts": forecasts,
            "actual": actual,
            "strings": strings,
        }))
    return topics


# ------------------------------------------------------------------ page ----

STYLE = """
:root { --ink:#1f2328; --muted:#57606a; --rule:#d8dee4; --panel:#f6f8fa; }
* { box-sizing: border-box; }
body { font: 15px/1.55 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif;
       color: var(--ink); margin: 0 auto; max-width: 1180px;
       padding: 24px 18px 80px; }
h1 { font-size: 1.6em; margin: 0 0 0.15em; }
h2 { font-size: 1.18em; margin: 2.2em 0 0.5em; border-bottom: 1px solid
     var(--rule); padding-bottom: 0.25em; }
h3 { font-size: 1.0em; margin: 1.5em 0 0.3em; }
p.lede { color: var(--muted); margin: 0 0 1.2em; max-width: 72ch; }
p, li { max-width: 78ch; }
a { color: #0969da; }
code { background: var(--panel); padding: 0.1em 0.3em; border-radius: 4px;
       font-size: 0.88em; }
.links a { margin-right: 1.2em; }
.note { color: var(--muted); font-size: 0.88em; margin: 0.3em 0 0; max-width: 78ch; }
.controls { position: sticky; top: 0; z-index: 20; background: #fff;
            border: 1px solid var(--rule); border-radius: 8px;
            padding: 10px 14px; margin: 1.2em 0 1.6em;
            display: flex; flex-wrap: wrap; gap: 18px; align-items: center;
            box-shadow: 0 1px 0 rgba(0,0,0,0.04); }
.control { display: flex; align-items: center; gap: 7px; font-size: 0.9em; }
.control[hidden] { display: none; }
.control label { color: var(--muted); white-space: nowrap; }
.control input[type=range] { width: 190px; }
.control output { font-variant-numeric: tabular-nums; font-weight: 600;
                  min-width: 3.4em; }
.chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 0 0 1em; }
.chip { font-size: 0.82em; border: 1px solid var(--rule); border-radius: 999px;
        padding: 2px 10px; cursor: pointer; background: #fff; color: var(--muted); }
.chip[aria-pressed=true] { background: var(--ink); border-color: var(--ink);
                           color: #fff; }
table { border-collapse: collapse; margin: 0.8em 0; font-size: 0.88em;
        width: 100%; display: block; overflow-x: auto; }
th, td { border: 1px solid var(--rule); padding: 4px 9px; text-align: right;
         white-space: nowrap; }
th:first-child, td:first-child { text-align: left; white-space: normal;
                                 min-width: 16em; }
th { background: var(--panel); cursor: pointer; position: sticky; top: 0; }
tbody tr:hover { background: #fbfcfd; }
td.num { font-variant-numeric: tabular-nums; }
.pos { color: #1a7f37; } .neg { color: #b42318; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
        gap: 18px; margin: 1em 0; }
.card { border: 1px solid var(--rule); border-radius: 8px; padding: 10px 12px 6px; }
.card h4 { margin: 0 0 2px; font-size: 0.95em; }
.card .meta { color: var(--muted); font-size: 0.8em; margin: 0 0 6px; }
.card .stat { font-size: 0.82em; margin: 4px 0 0; color: var(--muted); }
/* vega-embed adds its own class to the element it is handed, and that class is
   display:inline-block. A chart asked to size itself to its container then
   measures a shrink-to-fit box and draws about forty pixels wide. Every host
   element therefore declares its own width. */
.chartbox, .fanbox, .errbox, .revbox { width: 100%; display: block; }
.badge { display: inline-block; font-size: 0.72em; border-radius: 3px;
         padding: 1px 5px; margin-left: 5px; vertical-align: 1px; }
.wide { width: 100%; }
details { margin: 0.6em 0; }
summary { cursor: pointer; color: var(--muted); font-size: 0.9em; }
footer { margin-top: 3.5em; color: var(--muted); font-size: 0.85em;
         border-top: 1px solid var(--rule); padding-top: 0.8em; }
.empty { color: var(--muted); font-style: italic; padding: 1em 0; }
.kicker { color: var(--muted); font-size: 0.8em; letter-spacing: 0.05em;
          text-transform: uppercase; margin: 0 0 0.35em; }
.question { font-size: 1.18em; line-height: 1.45; margin: 0.5em 0 0.9em;
            padding: 0.15em 0 0.15em 0.9em; border-left: 3px solid var(--ink);
            max-width: 66ch; }
.toc { font-size: 0.88em; color: var(--muted); margin: 0 0 0.4em; }
/* The control bar is sticky, so a heading reached from the contents line
   would otherwise land underneath it. */
h2[id] { scroll-margin-top: 230px; }
ol > li { margin-bottom: 0.5em; }
/* The by-domain summary under "Main findings": a short table with a two-row
   header, so none of the wide-table rules above (sticky header, a wide first
   column, full width) should apply to it. */
table.compact { width: auto; max-width: 100%; }
table.compact th { position: static; cursor: default; white-space: normal;
                   text-align: right; min-width: 0; vertical-align: bottom; }
table.compact th:first-child, table.compact td:first-child { min-width: 9em; }
table.compact thead tr + tr th:first-child { min-width: 0; text-align: right; }
table.compact thead th[colspan] { text-align: center; }
table.compact thead tr:first-child th:first-child { text-align: left; }
table.compact tbody tr:last-child td { border-top: 2px solid var(--muted); }
/* The prediction scoreboard is prose in cells, so it wraps and aligns left. */
table.scoreboard td { white-space: normal; text-align: left; vertical-align: top; }
table.scoreboard td.num { text-align: right; white-space: nowrap; }
table.scoreboard th { text-align: left; }
table.scoreboard td:nth-child(3) { min-width: 13em; }
table.scoreboard td:nth-child(5) { min-width: 20em; }
/* A phone is narrower than the longest control label and than most source
   URLs, linked or quoted in a caveat; let them wrap instead of widening the page. */
@media (max-width: 640px) {
  .control { flex-wrap: wrap; }
  .control label { white-space: normal; }
  .control input[type=range] { width: 140px; }
  body { overflow-wrap: anywhere; }
}
"""

VEGA_CDN = (
    '<script src="https://cdn.jsdelivr.net/npm/vega@5"></script>\n'
    '<script src="https://cdn.jsdelivr.net/npm/vega-lite@5"></script>\n'
    '<script src="https://cdn.jsdelivr.net/npm/vega-embed@6"></script>'
)

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__ — ai-discovery-data</title>
<base target="_blank">
__VEGA__
<style>__STYLE__</style>
</head>
<body>
<p class="links"><a href="index.html" target="_self">← all series</a>
<a href="cumulative.html" target="_self">cumulative index</a>
__SIBLINGS__</p>
__BODY__
<footer>__FOOTER__</footer>
<script>
const DATA = __DATA__;
__SCRIPT__
</script>
</body>
</html>
"""


# Panel titles for the small-multiples grid on the skill page, where the full
# title does not fit above a 170-pixel chart. A series may carry its own
# "short" in its metadata; this is the fallback for the ones vendored before
# the grid existed. Presentation only: nothing is computed from these.
SKILL_SHORT = {
    "wx-nhc-track-24h": "NHC track · 24 h",
    "wx-nhc-track-48h": "NHC track · 48 h",
    "wx-nhc-track-72h": "NHC track · 72 h",
    "wx-nhc-track-120h": "NHC track · 120 h",
    "wx-nhc-intensity-24h": "NHC intensity · 24 h",
    "wx-nhc-intensity-48h": "NHC intensity · 48 h",
    "wx-nhc-intensity-72h": "NHC intensity · 72 h",
    "wx-nhc-intensity-120h": "NHC intensity · 120 h",
    "wx-ecmwf-acc-d3": "ECMWF 500 hPa · day 3",
    "wx-ecmwf-acc-d5": "ECMWF 500 hPa · day 5",
    "wx-ecmwf-acc-d7": "ECMWF 500 hPa · day 7",
    "wx-ecmwf-acc-d10": "ECMWF 500 hPa · day 10",
    "elec-polling-error-world": "Polls, 45 countries",
    "elec-polling-error-us": "Polls, US final week",
    "elec-us-pres-gallup": "Gallup final poll",
    "elec-us-pres-aapor": "US national polls (AAPOR)",
    "elec-us-pres-rcp": "RCP final average",
    "elec-generic-ballot": "House generic ballot",
    "med-mimic3-ihm-all": "ICU mortality · MIMIC-III benchmark",
    "med-physionet2012-auc-all": "ICU mortality · PhysioNet 2012",
    "med-physionet2012-rerun-2026": "PhysioNet 2012 · methods rerun",
    "med-ehrshot-operational-all": "EHRSHOT · incl. LLM encoders",
    "med-ehrshot-rerun-2026": "EHRSHOT · methods rerun",
    "med-ehrshot-mean14-best": "EHRSHOT · stated best",
    "med-cvd-thin-women": "Heart risk, UK women · 3 scores",
    "med-cvd-thin-men": "Heart risk, UK men · 3 scores",
    "med-cvd-kpsc-pce-prevent": "Heart risk, US · PCE vs PREVENT",
    "med-cvd-qr4-england-women40": "Heart risk, England · to QR4",
    "med-cvd-qrisk3-qr4-england-women": "Heart risk · QRISK3 vs QR4",
    "med-icu-keegan2012-auroc": "ICU scores, one cohort (2012)",
    "med-icu-keegan2012-brier": "ICU scores, one cohort · Brier",
    "med-icu-kuzniewicz2008-auroc": "ICU scores, one cohort (2008)",
    "med-cardiac-ad2016-auroc": "Cardiac surgery · 3 scores",
    "med-cardiac-ad2016-calib": "Cardiac surgery · calibration",
    "med-sepsis-seymour-icu": "Sepsis criteria · in the ICU",
    "med-sepsis-seymour-nonicu": "Sepsis criteria · outside the ICU",
    "med-sepsis-raith-icu": "Sepsis criteria · ANZ ICUs",
    "med-liver-meld-kim2021": "Liver waitlist · MELD versions",
    "med-af-stroke-friberg2012": "Stroke in AF · CHADS2 versions",
    "med-ews-pimentel2019": "Early warning · NEWS vs NEWS2",
    "med-euroscore-drift-calib": "EuroSCORE calibration drift",
    "elec-sengov-polling-avg": "Senate & governor polls",
    "macro-spf-rgdp-q1": "SPF real GDP · nowcast",
    "macro-spf-rgdp-1y": "SPF real GDP · 1 year",
    "macro-spf-unemployment-1y": "SPF unemployment · 1 year",
    "macro-spf-cpi-1y": "SPF CPI · 1 year",
    "macro-imf-world-1y": "IMF world GDP · autumn",
    "macro-imf-world-spring-1y": "IMF world GDP · spring",
    "macro-imf-g7-1y": "IMF G7 GDP · autumn",
    "macro-imf-country-1y": "IMF countries · median error",
    "macro-imf-country-mean-1y": "IMF countries · mean error",
    "macro-imf-country-spring-1y": "IMF countries · median, spring",
    "macro-imf-country-rel-1y": "IMF countries · relative growth",
    "macro-imf-country-rel-spring-1y": "IMF countries · relative, spring",
    "macro-imf-country-rank-1y": "IMF countries · ranking",
    "macro-imf-country-rank-spring-1y": "IMF countries · ranking, spring",
    "macro-imf-country-skill-1y": "IMF countries · vs naive rule",
    "macro-imf-country-skill-spring-1y": "IMF countries · vs naive, spring",
    "act-le-onsuk-male-10y": "UK life exp., men · 10 y",
    "act-le-onsuk-male-20y": "UK life exp., men · 20 y",
    "act-le-onsuk-female-10y": "UK life exp., women · 10 y",
    "act-le-onsuk-female-20y": "UK life exp., women · 20 y",
    "act-population-onsuk-10y": "UK population · 10 y",
    "act-population-onsuk-20y": "UK population · 20 y",
    "act-ssa-cost-4y": "SSA cost · 4 y",
    "act-ssa-benefits-4y": "SSA benefits · 4 y",
    "sport-football-closing-brier": "Football closing odds",
    "sport-football-odds-brier": "Football pre-match odds",
    "sport-spi-brier": "FiveThirtyEight SPI",
    "sport-nfl-brier": "NFL Elo",
    "sport-nba-brier": "NBA Elo",
    "epi-covid-relwis-1wk": "COVID hub · 1 week",
    "epi-covid-relwis-4wk": "COVID hub · 4 weeks",
    # trends/skill-hf/: the sub-annual series behind forecast-2026.html
    "sport-football-closing-vs-elo-m": "Football closing odds ÷ fixed Elo",
    "sport-football-odds-vs-elo-m": "Football pre-match odds ÷ fixed Elo",
    "sport-football-closing-vs-prematch-m": "Football closing ÷ pre-match odds",
    "sport-football-closing-brier-m": "Football closing odds · Brier",
    "sport-football-odds-brier-m": "Football pre-match odds · Brier",
    "sport-football-elo-brier-m": "Football fixed Elo · Brier",
    "sport-nfl-closing-vs-elo-m": "NFL moneyline ÷ fixed Elo",
    "sport-nfl-closing-brier-m": "NFL moneyline · Brier",
    "sport-nfl-elo-brier-m": "NFL fixed Elo · Brier",
    "sport-nba-closing-vs-elo-m": "NBA moneyline ÷ fixed Elo",
    "sport-nba-closing-brier-m": "NBA moneyline · Brier",
    "sport-nba-elo-brier-m": "NBA fixed Elo · Brier",
    "sport-tennis-closing-brier-m": "Tennis closing odds · Brier",
}


# The sub-annual folder holds families of series that differ in one or two
# slots of the slug (which grid, which lead, which model), so their panel
# titles are built from the slug rather than listed one by one. Presentation
# only, like SKILL_SHORT; a "short" in the series' own metadata still wins.
_GRID = {"be": "Belgium", "ciso": "CAISO", "erco": "ERCOT", "gb": "Britain",
         "isne": "ISO-NE", "miso": "MISO", "nyis": "NYISO", "pjm": "PJM",
         "swpp": "SPP"}
_HUB = {"covidhub": "COVID", "flusight": "FluSight", "rsvhub": "RSV",
        "respicast-ili": "RespiCast"}
_HUB_MODEL = {"ens": "ensemble", "base": "baseline", "googlesai": "Google SAI",
              "deepoutbreak": "DeepOutbreak", "xilabagents": "Xi-lab agents"}
_MACRO_VAR = {"rgdp": "GDP", "cpi": "CPI", "unemployment": "unemp.",
              "corecpi": "core CPI", "pce": "PCE", "corepce": "core PCE"}
_MACRO_LEAD = {"q1": "nowcast", "1y": "1 year"}
_NHC_WHO = {
    "": ("NHC", "NHC"),
    "gdmi": ("GDMI", "GDMI"),
    "ocd5": ("CLIPER5", "SHIFOR5"),
    "ofcl-gdmisample": ("NHC (GDMI set)", "NHC (GDMI set)"),
    "vs-ocd5": ("NHC ÷ CLIPER5", "NHC ÷ SHIFOR5"),
}


def _short_from_slug(slug: str) -> str:
    """A panel title for a slug in one of the sub-annual families, or ""."""
    match = re.fullmatch(r"energy-(load|wind|solar)-(da|naive7|naive48)-([a-z]+)"
                         r"(-asfiled)?(-rel)?-m", slug)
    if match:
        what, kind, grid, asfiled, rel = match.groups()
        where = _GRID.get(grid, grid.upper())
        if kind != "da":
            days = "7-day" if kind == "naive7" else "2-day"
            return f"{where} {what} · {days} persistence"
        if rel:
            return f"{where} {what} ÷ persistence"
        return f"{where} {what}" + (", as filed" if asfiled else " · day ahead")
    match = re.fullmatch(r"epi-(covidhub|flusight|rsvhub|respicast-ili)-([a-z]+)-"
                         r"(wisratio|cov95)-h(\d)-w", slug)
    if match:
        hub, model, metric, lead = match.groups()
        cover = " cover" if metric == "cov95" else ""
        return (f"{_HUB[hub]} {_HUB_MODEL.get(model, model)}{cover}"
                f" · {lead} wk")
    match = re.fullmatch(r"macro-(spf|nochange)-([a-z]+)-(q1|1y)(-rel)?-q", slug)
    if match:
        who, var, lead, rel = match.groups()
        var, lead = _MACRO_VAR.get(var, var), _MACRO_LEAD[lead]
        if rel:
            return f"SPF ÷ no-change · {var} {lead}"
        return f"{'SPF' if who == 'spf' else 'No-change'} {var} · {lead}"
    match = re.fullmatch(r"macro-clevfed-([a-z]+)-m", slug)
    if match:
        return f"Cleveland Fed · {_MACRO_VAR.get(match.group(1), match.group(1))}"
    fixed = {
        "macro-clevfed-cpi-spfdate-q": "Cleveland Fed CPI, SPF date",
        "macro-gdpnow-rgdp-final-q": "GDPNow · final nowcast",
        "macro-gdpnow-rgdp-spfdate-q": "GDPNow, SPF date",
        "macro-nyfed-rgdp-final-q": "NY Fed · final nowcast",
        "macro-stlfed-rgdp-final-q": "St. Louis Fed · final nowcast",
        "macro-spf-cpi-q1-relclevfed-q": "SPF ÷ Cleveland Fed · CPI",
        "macro-spf-rgdp-q1-relgdpnow-q": "SPF ÷ GDPNow · GDP",
        "wx-nws-torwarn-far-m": "Tornado warnings · false alarms",
        "wx-nws-torwarn-leadtime-m": "Tornado warnings · lead time",
        "wx-nws-torwarn-miss-m": "Tornado warnings · missed",
        "wx-clim-rmsanom-m": "500 hPa anomaly size (control)",
        "med-shmi-cstat-m": "NHS mortality models · mean",
        "med-shmi-cstat-median-m": "NHS mortality models · median",
        "fin-sp500-eps-surprise-q": "S&P 500 earnings surprise",
        "fin-sp500-eps-eoq-error-q": "Earnings consensus · quarter end",
        "fin-sp500-eps-soq-error-q": "Earnings consensus · quarter start",
        "fin-sp500-eps-naive-q": "Earnings · same as a year ago",
        "fin-sp500-eps-eoq-rel-q": "Earnings consensus ÷ naive",
        "fin-sp500-eps-beatmiss-q": "Earnings beats minus misses",
        "fin-tbill-fwd3m-m": "T-bill forward · 3 months",
        "fin-tbill-rw3m-m": "T-bill no-change · 3 months",
        "fin-tbill-fwd3m-rel-m": "T-bill forward ÷ no-change",
        "fin-vix-rv-1m-m": "VIX vs realised volatility",
        "fin-vix-naive-1m-m": "Last month's volatility (naive)",
        "fin-sofr-mpt-1q-q": "Options-implied SOFR · 1 quarter",
        "fin-sofr-nochange-1q-q": "SOFR no-change · 1 quarter",
        "swx-swpc-mflare-1d-m": "SWPC flare probability · Brier",
        "swx-persist-mflare-1d-m": "Flare persistence · Brier",
        "swx-clim-mflare-1d-m": "Flare climatology · Brier",
        "judg-fb-llm-super-ratio-overall-m": "Best LLM ÷ superforecasters",
        "judg-fb-llm-super-ratio-dataset-m": "LLM ÷ superforecasters · data qs",
        "judg-fb-llm-super-ratio-market-m": "LLM ÷ superforecasters · markets",
        "judg-fb-baseline-llm-super-ratio-overall-m": "No-tools LLM ÷ superforecasters",
        "judg-fb-top-llm-overall-m": "Best LLM · adjusted Brier",
        "judg-fb-superforecaster-overall-m": "Superforecasters · adj. Brier",
        "judg-fb-public-overall-m": "General public · adj. Brier",
        "judg-fb-release-best-overall-q": "Best LLM by release quarter",
        "judg-fb-release-best-fbrun-overall-q": "Best benchmark-run LLM, by release",
        "judg-fb-release-superforecaster-q": "Superforecasters (reference)",
        "judg-metaculus-pro-lead-over-bots-q": "Metaculus pros' lead over bots",
        "judg-metaculus-topbots-vs-gpt4o-q": "Metaculus top bots ÷ GPT-4o bot",
        "judg-metaculus-cp-logloss-q": "Metaculus community · log loss",
        "judg-kalshi-econ-rps-1d-q": "Kalshi economic releases · RPS",
        "judg-kalshi-econ-brier-1d-q": "Kalshi economic releases · Brier",
        "judg-polymarket-oneoff-brier-1d-m": "Polymarket one-offs · 1 day",
        "judg-polymarket-oneoff-brier-7d-m": "Polymarket one-offs · 7 days",
        "judg-polymarket-brier-1d-m": "Polymarket all markets · 1 day",
        "judg-polymarket-brier-7d-m": "Polymarket all markets · 7 days",
    }
    if slug in fixed:
        return fixed[slug]
    match = re.fullmatch(r"wx-nhc-(track|intensity)-(atl|epac)-"
                         r"(?:(gdmi|ocd5|ofcl-gdmisample|vs-ocd5)-)?(\d+)h-m", slug)
    if match:
        what, basin, variant, lead = match.groups()
        who = _NHC_WHO[variant or ""][0 if what == "track" else 1]
        basin = "Atl" if basin == "atl" else "EPac"
        what = "track" if what == "track" else "int."
        return f"{who} {basin} {what} {lead}h"
    match = re.fullmatch(r"wx-(ifs|aifs|persist)-(rmse|relpersist)-d(\d+)-m", slug)
    if match:
        who, metric, day = match.groups()
        who = {"ifs": "ECMWF physics (IFS)", "aifs": "ECMWF AI (AIFS)",
               "persist": "Persistence"}[who]
        tail = " ÷ persistence" if metric == "relpersist" else ""
        return f"{who}{tail} · day {day}"
    match = re.fullmatch(r"wx-aifs-ifs-ratio-d(\d+)-m", slug)
    if match:
        return f"ECMWF AI ÷ physics · day {match.group(1)}"
    match = re.fullmatch(r"wx-(cmc|ecmwf)-rmseob-d(\d+)-m", slug)
    if match:
        return f"{match.group(1).upper()} vs radiosondes · day {match.group(2)}"
    match = re.fullmatch(r"wx-emc-(gfs|aigfs|ecmwf)-acc-d5-q", slug)
    if match:
        return {"gfs": "GFS", "aigfs": "NOAA AI (AIGFS)",
                "ecmwf": "ECMWF"}[match.group(1)] + " · day 5 (EMC)"
    match = re.fullmatch(r"wx-([a-z]+)-(acc|rmse)(-rel)?-d(\d+)-m", slug)
    if match:
        centre, metric, rel, day = match.groups()
        what = ("500 hPa" if metric == "acc"
                else "RMSE ÷ climatology" if rel else "RMSE")
        return f"{centre.upper()} {what} · day {day}"
    match = re.fullmatch(r"act-(wpp-e0|wpp-imr|onsuk-qx|europop-qx)"
                         r"(?:-(rel|rank|naive|skill|chgskill))?-(\d+)y", slug)
    if match:
        family, variant, lead = match.groups()
        family = {"wpp-e0": "UN life exp.", "wpp-imr": "UN infant mort.",
                  "onsuk-qx": "UK death rates", "europop-qx": "EU death rates"}[family]
        variant = {None: "", "rel": " relative", "rank": " ranking",
                   "naive": " trend rule", "skill": " ÷ trend rule",
                   "chgskill": " change ÷ trend rule"}[variant]
        return f"{family}{variant} · {lead} y"
    match = re.fullmatch(r"swx-(swpc|persist)-(f107|ap)-(\d)d(-rel)?-m", slug)
    if match:
        who, what, day, rel = match.groups()
        what = "F10.7" if what == "f107" else "Ap index"
        if rel:
            return f"SWPC ÷ persistence · {what} {day} d"
        return f"{'SWPC' if who == 'swpc' else 'Persistence'} {what} · {day} d"
    match = re.fullmatch(r"transit-mbta-(subway|bus)-(\d+)to(\d+)min-m", slug)
    if match:
        mode, lo, hi = match.groups()
        return f"MBTA {mode} · {lo}–{hi} min ahead"
    match = re.fullmatch(r"energy-(steo|nochange)-(brent|wti|hh)-12m(-rel)?-m", slug)
    if match:
        who, fuel, rel = match.groups()
        fuel = {"brent": "Brent", "wti": "WTI", "hh": "Henry Hub"}[fuel]
        if rel:
            return f"EIA ÷ no-change · {fuel} 12 mo"
        return f"{'EIA' if who == 'steo' else 'No-change'} {fuel} · 12 mo"
    match = re.fullmatch(r"macro-(ecbspf|nochange-ea)-(hicp|rgdp)-1y(-rel)?-q", slug)
    if match:
        who, var, rel = match.groups()
        var = "HICP" if var == "hicp" else "GDP"
        if rel:
            return f"ECB SPF ÷ no-change · {var}"
        return f"{'ECB SPF' if who == 'ecbspf' else 'No-change'} euro {var} · 1 year"
    return ""


def _as_list(value) -> list:
    """A metadata field the pages iterate over, whatever shape it was written in.

    Most series give `caveats` and `upstream` as lists; a few give one string.
    The pages map over them, so a bare string must not reach the browser.
    """
    if value is None or value == "":
        return []
    return list(value) if isinstance(value, (list, tuple)) else [value]


def _period(value: str) -> tuple[int, int]:
    """(year, period within the year) of a date, for same-period comparisons.

    `2026-03` is (2026, 3); a quarterly row dated at its middle month falls out
    of the same rule. A full date is a weekly row and gets its ISO year and
    week, so that week 40 of one season is compared with week 40 of another.
    """
    parts = [int(part) for part in str(value).strip().split("-")]
    if len(parts) == 1:
        return parts[0], 0
    if len(parts) == 2:
        return parts[0], parts[1]
    iso = date(*parts[:3]).isocalendar()
    return iso[0], iso[1]


def load_skill_series(folder: str = "skill", section: str = "skill",
                      periods: bool = False) -> list[dict]:
    """Read trends/<folder>/: realised forecast-error series, one JSON per CSV.

    `folder` is "skill" for the annual series behind forecast-skill.html and
    "skill-hf" for the monthly, quarterly and weekly ones behind
    forecast-2026.html; `section` names their part of trends/curation.json.
    With `periods`, each point also carries its year, its period within the
    year and the sample size the row's note declares.

    Deliberately not routed through lib.bending.Series. Those are records, and
    Series asserts monotonicity and carries a fit grid this page does not use;
    these are levels that move both ways, and the only fit the page wants is one
    line through all of them, which it draws in the browser. What this does
    instead is validate the fields the page reads, apply the same curation
    overrides the other two pages get, and refuse a series whose direction it
    cannot honestly turn into an error.
    """
    import csv

    directory = TRENDS / folder
    if not directory.is_dir():
        return []
    # lib.bending.load_curation returns only the "series" section, which is all
    # it needs; the skill section is read here, the same way the forecast
    # topics read theirs.
    path = TRENDS / "curation.json"
    curation = (json.loads(path.read_text(encoding="utf-8")).get(section, {})
                if path.exists() else {})
    out: list[dict] = []
    for meta_path in sorted(directory.glob("*.json")):
        if meta_path.name.startswith("_"):
            continue
        meta = json.loads(meta_path.read_text())
        slug = meta.get("slug") or meta_path.stem
        meta.update(curation.get(slug, {}))
        if meta.get("skip"):
            print(f"  skipping {slug}: {meta.get('skip')}")
            continue
        direction = meta.get("direction", "lower_better")
        if direction != "lower_better":
            # The page's whole vocabulary — "error fell", "halves every N
            # years", the indexed chart — assumes lower is better. Rather than
            # guess at a conversion (one over? one minus? one minus what?), stop
            # and make the conversion an explicit curated decision.
            raise ValueError(
                f"{slug}: direction={direction!r}. Convert it to an error in "
                "the series itself, or add a trends/curation.json skill entry "
                "that says how, or skip it with a reason."
            )
        rows = list(csv.DictReader(
            (directory / f"{slug}.csv").read_text().splitlines()))
        fit_from = meta.get("fit_from")
        valid_through = meta.get("valid_through")
        points = []
        for row in rows:
            t = year_fraction(row["date"])
            value = float(row["value"])
            fitted = True
            if fit_from and t < year_fraction(str(fit_from)):
                fitted = False
            if valid_through and t > year_fraction(str(valid_through)) + 0.999:
                fitted = False
            point = {
                "t": _round(t, 8), "y": _round(value, 8),
                "label": row.get("label", ""),
                "credit": row.get("credit", "unknown"),
                "url": row.get("source_url", ""),
                "fitted": fitted,
            }
            if periods:
                point["yr"], point["per"] = _period(row["date"])
                declared = re.match(r"\s*n=(\d+)\s*;", row.get("note", ""))
                point["n"] = int(declared.group(1)) if declared else None
            points.append(point)
        points.sort(key=lambda row: row["t"])
        if len(points) < MIN_POINTS:
            print(f"  skipping {slug}: only {len(points)} rows")
            continue
        out.append({
            "slug": slug,
            "title": meta.get("title", slug),
            "subtitle": meta.get("subtitle", ""),
            "unit": meta.get("unit", ""),
            "scale": meta.get("scale", "linear"),
            "domain": meta.get("domain", "other"),
            "group": meta.get("group", ""),
            "lead": meta.get("lead", ""),
            "trendQuality": meta.get("trend_quality", "regular"),
            # "fixed" marks one unchanging formula replayed over history (an
            # Elo rating, a persistence baseline). Its error over time says
            # how predictable the target was, not whether forecasting got
            # better, so the page treats it as a control.
            "forecaster": meta.get("forecaster", "evolving"),
            "forecasterNote": meta.get("forecaster_note", ""),
            "short": (meta.get("short") or SKILL_SHORT.get(slug)
                      or _short_from_slug(slug)),
            "frequency": meta.get("frequency", "annual"),
            "seasonal": bool(meta.get("seasonal", False)),
            "lastPeriod": meta.get("last_period", ""),
            "change2026": meta.get("change_2026", ""),
            "preTrend": meta.get("pre_trend", ""),
            "bend": meta.get("bend", ""),
            "aiExposure": meta.get("ai_exposure", ""),
            "caveats": _as_list(meta.get("caveats")),
            "upstream": _as_list(meta.get("upstream")),
            "points": points,
        })
    return out


def render(path: Path, *, title: str, body: str, script: str, data: dict,
           siblings: list[tuple[str, str]], footer: str) -> None:
    page = (PAGE
            .replace("__TITLE__", html.escape(title))
            .replace("__VEGA__", VEGA_CDN)
            .replace("__STYLE__", STYLE)
            .replace("__SIBLINGS__", "\n".join(
                f'<a href="{href}" target="_self">{html.escape(text)}</a>'
                for href, text in siblings))
            .replace("__BODY__", body)
            .replace("__FOOTER__", footer)
            .replace("__DATA__", json.dumps(data, separators=(",", ":"),
                                            sort_keys=True))
            .replace("__SCRIPT__", script))
    path.write_text(page, encoding="utf-8")
    size = len(page.encode()) / 1024
    print(f"wrote docs/{path.name} ({size:.0f} KB)")


def main() -> int:
    global _CURATION
    from lib.bending import load_curation
    _CURATION = load_curation()
    series = load_all()
    if not series:
        print("trends/series/ is empty; nothing to build")
        return 1
    print(f"loading {len(series)} reference trends")
    payload = [series_payload(item) for item in series]
    topics = load_forecast_topics()
    print(f"loading {len(topics)} forecast topics")
    skill = load_skill_series()
    print(f"loading {len(skill)} realised-error series")

    shared = {
        "asOf": AS_OF.isoformat(),
        "horizons": HORIZONS,
        "windows": [name for name, _ in WINDOWS],
        "domainColours": DOMAIN_COLOURS,
        "minPoints": MIN_POINTS,
        "thinPoints": THIN_POINTS,
        "minSpan": MIN_SPAN_YEARS,
        "blobBase": BLOB_BASE,
    }

    DOCS.mkdir(exist_ok=True)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import dashboard_bending
    import dashboard_forecast
    import dashboard_skill
    BENDING_BODY, BENDING_SCRIPT = dashboard_bending.BODY, dashboard_bending.SCRIPT
    FORECAST_BODY = dashboard_forecast.BODY
    FORECAST_SCRIPT = dashboard_forecast.SCRIPT

    # Each page carries only what it draws. The fit grid is half the bending
    # payload and the forecast page never reads it; the backtest is most of the
    # forecast payload and the bending page never reads it.
    bending_series = [{k: v for k, v in item.items()
                       if k not in ("backtest", "vintages", "annual")}
                      for item in payload]
    forecast_series = [{k: v for k, v in item.items()
                        if k not in ("fits", "breaks", "chow", "annual")}
                       for item in payload]

    render(
        DOCS / "bending.html",
        title="Curve bending",
        body=BENDING_BODY,
        script=BENDING_SCRIPT,
        data={**shared, "series": bending_series},
        siblings=[("forecast-skill.html", "has forecast error fallen? →"),
                  ("forecast-error.html", "how wrong were the forecasts? →")],
        footer=(
            'Built by <code>tools/build_dashboards.py</code> from '
            f'<a href="{BLOB_BASE}/trends/series/">trends/series/</a>; the fits '
            f'are <a href="{BLOB_BASE}/lib/bending.py">lib/bending.py</a>, '
            "evaluated once here rather than in the browser. The repository is "
            "the archival record."
        ),
    )
    render(
        DOCS / "forecast-error.html",
        title="Forecast error",
        body=FORECAST_BODY,
        script=FORECAST_SCRIPT,
        data={**shared, "series": forecast_series, "topics": topics},
        siblings=[("bending.html", "← curve bending"),
                  ("forecast-skill.html", "← has forecast error fallen?")],
        footer=(
            'Built by <code>tools/build_dashboards.py</code> from '
            f'<a href="{BLOB_BASE}/trends/">trends/</a>. Backtests refit '
            f'<a href="{BLOB_BASE}/lib/bending.py">lib/bending.py</a> at every '
            "vintage; published forecasts are transcribed with a source URL per "
            "row. The repository is the archival record."
        ),
    )
    # The two forecast-accuracy pages share an opening that states how many
    # series each rests on, so both sets are loaded before either is written.
    recent = load_skill_series("skill-hf", "skill_hf", periods=True)

    def counted(body: str) -> str:
        return (body.replace("__N_ANNUAL__", str(len(skill)))
                    .replace("__N_HF__", str(len(recent))))

    if skill:
        render(
            DOCS / "forecast-skill.html",
            title="Has forecast error fallen?",
            body=counted(dashboard_skill.BODY),
            script=dashboard_skill.SCRIPT,
            data={**shared, "series": skill},
            siblings=[("forecast-2026.html", "part 2: did it change in 2026? →"),
                      ("bending.html", "curve bending"),
                      ("forecast-error.html", "how wrong were the forecasts?")],
            footer=(
                'Built by <code>tools/build_dashboards.py</code> from '
                f'<a href="{BLOB_BASE}/trends/skill/">trends/skill/</a>. Every '
                "row is a published verification statistic with its own source "
                "URL; the fits are ordinary least squares, computed in the page "
                "because there is one per series rather than a grid. The "
                "repository is the archival record."
            ),
        )
    else:
        print("trends/skill/ is empty; forecast-skill.html not written")

    if recent:
        import dashboard_2026
        print(f"loading {len(recent)} sub-annual error series")
        render(
            DOCS / "forecast-2026.html",
            title="Did forecast error change in 2026?",
            body=counted(dashboard_2026.BODY),
            script=dashboard_2026.SCRIPT,
            # Hundreds of points a series: the per-point source URL and fit
            # flag are not drawn on this page, and the CSV link carries the
            # provenance. Nor is anything before 2011: the earliest baseline
            # the page offers starts in 2012 and the panels draw one year of
            # run-in before it. The CSVs keep the full history.
            data={**shared, "series": [
                {**item, "points": [
                    {k: v for k, v in point.items()
                     if k not in ("url", "fitted", "credit")}
                    for point in item["points"] if point["t"] >= 2011]}
                for item in recent]},
            siblings=[("forecast-skill.html", "← part 1: has forecast error fallen?"),
                      ("bending.html", "curve bending"),
                      ("forecast-error.html", "how wrong were the forecasts?")],
            footer=(
                'Built by <code>tools/build_dashboards.py</code> from '
                f'<a href="{BLOB_BASE}/trends/skill-hf/">trends/skill-hf/</a>. '
                "Every row is a published or reproducibly computed "
                "verification statistic with its own source URL. The "
                "repository is the archival record."
            ),
        )
    else:
        print("trends/skill-hf/ is empty; forecast-2026.html not written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
