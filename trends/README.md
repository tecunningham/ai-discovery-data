# trends/ — reference trends and forecast records

Three cross-series dashboards are built from this directory by
[`tools/build_dashboards.py`](../tools/build_dashboards.py):

| Page | Question |
| --- | --- |
| [`docs/bending.html`](../docs/bending.html) | Fit a pre-trend, extrapolate it, and ask whether anything recent is off it. |
| [`docs/forecast-skill.html`](../docs/forecast-skill.html) | In domains that forecast repeatedly and score themselves, has the error actually fallen? |
| [`docs/forecast-error.html`](../docs/forecast-error.html) | How wrong were extrapolations and published institutional projections? |

This directory is **not** `problems/`. A problem folder answers *what happened
in this domain, and is it accelerating?*, and its inclusion rule is a consistent
definition plus rebuildable data. A series here is chosen on a different and
narrower rule, which is why it needs its own directory:

> **a long stretch of it is close to straight on a linear or a log axis, so that
> extrapolating it is a question with an answer.**

A domain can be well documented and still have no place here. Several do: the
candidates that were investigated and rejected for having no regular pre-trend
are listed at the bottom of this file, because a rejection is a finding and
re-investigating it later is wasted work.

## Why this exists

[A December 2026 post by Kareem El-Badry](https://x.com/kjb_astro/status/2128691693478416700)
drew the record for the nearest known black hole against year, fitted the three
points before 2026, extended the line, and marked the two 2026 discoveries far
below it — the visual language of "the trend has broken", applied to a trend
with three points in it. The joke lands because the method is one people use
seriously. These pages are that method, built properly and pointed at
twenty-odd series at once, so that the question "is this one off trend?" can be
asked with a standard error attached and with every other series in view for
comparison.

The `astro-nearest-bh` card on `bending.html` reproduces that chart and gives
the answer: against a three-point fit the 2026 records are about forty years
ahead of schedule and **−3.1 standard errors** below the line, which is not a
surprising number. The prediction band from three observations is wide enough
to swallow almost anything.

## Layout

```
trends/
  curation.json           every editorial override, each with its reason
  series/<slug>.csv       a record series: date,value,label,credit,confidence,source_url,note
  series/<slug>.json      its metadata (unit, scale, domain, fit_from, pre_trend, caveats)
  skill/<slug>.csv        a realised forecast-error series, same CSV schema
  skill/<slug>.json       its metadata (unit, lead, group, direction, caveats)
  forecasts/<slug>-forecasts.csv   published projections: vintage,target,forecast_value,…
  forecasts/<slug>-actual.csv      what actually happened
  forecasts/<slug>.json            its metadata
```

Every row in every CSV carries its own `source_url`. That is deliberate: these
series are assembled across sources far more often than the problem folders
are, so provenance is per row rather than per file.

Where a publisher refuses programmatic access, a row may cite a third-party
mirror rather than the publisher. The IMF WEO vintage series are the only case:
imf.org returns 403 on the archived database files, so the vintages come from
DBnomics' mirror of them, and the `source_url` on every row points at DBnomics
rather than at the IMF. That is recorded in the series' caveats and the
published headlines were spot-checked against it. A mirror is cited as a mirror;
it is never relabelled as the original.

`confidence` is `high`, `medium` or `low`. `low` means the number was read off a
published chart by eye because no table exists; the `note` says so, and the
pages do not distinguish it visually, so read the caveats before quoting a
single point.

`credit` is `human`, `ai` or `unknown`, and is `ai` only where the source itself
credits a machine-learned method, with the crediting sentence quoted in `note`.

## curation.json

The one place where editorial judgment lives. Each entry is keyed by slug and
every field carries a `reason`. It exists because the metadata JSONs are
refetchable — an upstream re-run overwrites them — and a judgment that can be
silently overwritten is a judgment that will be.

The overrides that change what a page says:

- **`fit_from`** — where the straight stretch starts. `math-largest-prime`
  starts at 1951, the first machine-found Mersenne prime; fitted from 1588 the
  four centuries of hand computation flatten the slope so much that the 2024
  record reads as a century ahead of schedule, which is an artefact of the fit,
  not a fact about 2024.
- **`valid_through`** — where the series stops being comparable.
  `astro-minor-planets` stops at 2010: the numbering backlog means 2005 has
  72,775 numbered objects against 45 for 2024, which measures the queue at the
  Minor Planet Center rather than the rate of discovery.
- **`kind`** — `record` (monotone), `count`, or `level`. `compute-genome-cost`
  is a level, not a record: NHGRI's cost per genome rose in the third quarter of
  2005. Only `record` series are checked for monotonicity.
- **`trend_quality: "irregular"`** — the series exists and is real but is not
  straight, so extrapolating it means little. `astro-gravitational-waves` is a
  step function on observing runs with structural zeros in 2016, 2018, 2021 and
  2022; `mat-solar-efficiency` is bounded above by the Shockley–Queisser limit,
  has moved at three different rates, and has been flat since October 2018.
  These are hidden by default and shown by a control on the page.
- **`break_at`** — a break the source itself declares, pinned so the page's
  break-year control offers it.
- **`forecaster: "fixed"`** — one unchanging formula scored over history.
  `sport-nfl-brier` and `sport-nba-brier` are FiveThirtyEight's Elo replayed
  over every season, so their error over time records how predictable the
  league was and cannot show forecasting improving. The skill page asks whether
  forecasting *methods* get better, so these are controls, off by default. A
  fixed formula earns its place when a real forecaster is scored on the same
  events: the gap between them is the forecaster with the target's
  predictability taken out.

## Method, and its limits

Fits are ordinary least squares on log10 or on the values, by series. The
prediction standard error is the textbook one,
`sigma * sqrt(1 + 1/n + (t - t̄)² / Sxx)`, which widens away from the centre of
the fitted window — the reason the `astro-nearest-bh` band is so wide so fast.

The one unit every series shares is **years ahead or behind trend**: the
residual divided by the fitted slope, which answers "how long would this trend
have taken to get here?" and is comparable between a marathon record and an
atomic clock. It is direction-correct without special handling, because a
lower-is-better series has a negative slope.

`forecast-error.html` backtests every series against itself: refit at each
vintage, forecast *h* years ahead, score against what the record actually was.
Over 20 series and 3,636 backtested forecasts, a nominal 95% prediction band
contains **86%** of outcomes at a 1-year horizon, **61%** at 10 years and
**47%** at 20. The median absolute error is 3.2 years at *h*=1 and 12.8 years at
*h*=20. So the bands on these pages are optimistic, and increasingly so with
horizon — which is itself the answer to "how much should you trust a fitted
line in a chart like this?"

Three limits worth stating plainly:

1. **A three-point fit is still a three-point fit.** `MIN_POINTS` is 3 on
   purpose, because that is exactly what the chart that prompted these pages
   drew, and the honest response is to draw it with its band rather than to
   refuse. The cards badge any fit with fewer than five points.
2. **Selection.** These are the series that have a straight stretch, chosen
   after the fact. Some are straight because a community decided they should be
   (Moore's law was a target as much as a description), and some are straight by
   survivorship.
3. **On `forecast-skill.html`, realised error measures how predictable the world
   was as much as how good the forecaster is.** A macro forecast error that
   doubles in 2008 and again in 2020 is telling you about 2008 and 2020.

## Rebuilding

```
python3 tools/build_dashboards.py
```

Pure Python and the standard library, no Docker and no network: the fits are
evaluated here and inlined into the pages, so moving a control on a page
evaluates a stored coefficient rather than running a second implementation of
the regression. The vendored CSVs are the archival record; the pages are
derived and can be thrown away.

`tools/check.py` does not police this directory. The problem folders have a
strict format because each is a self-contained write-up; these are inputs to
three pages, and the schema is enforced by the loaders in
[`lib/bending.py`](../lib/bending.py) and `tools/build_dashboards.py`, which
refuse a series rather than silently dropping a malformed row.

## Investigated and rejected

Kept so the same ground is not covered twice.

| Candidate | Why not |
| --- | --- |
| Peak laser intensity | The published compilations disagree by orders of magnitude on the same facilities and mix focused with unfocused intensity; no single defensible series. |
| IEA wind-capacity records | A capacity series, not a record series, and the installed base is driven by policy rather than by any technical frontier. |
| IPCC sea-level projections | Projections rather than realised error, and each assessment report restates the baseline, so the vintages are not comparable. |
| FiveThirtyEight forecast calibration | ABC shut the site down in March 2025 and the "Checking Our Work" data files now return an HTML page at every path; only one cycle survives in the GitHub repository. |
| Gravitational-wave detections | Retained but marked irregular: a step function on observing-run schedules, with structural zeros between runs. |
| FluSight / epidemic forecast skill | No statistic spans more than three seasons on one definition: the target changed in 2021-22 and the horizon convention again in 2023-24, and the published relative skill is pairwise against whichever models submitted that season. Both FluSight slugs are `skip`ped in `curation.json` with the reason. |
| SSA 10-, 25- and 75-year projections | SSA's verification table (Trustees Report III.A4) only ever shows the five most recent reports, so four years is the longest lead it verifies. |
| Recession calls: how many were forecast a year ahead | The finding is real and well known — Loungani (2001, *IJF* 17(3), 419–432) on Consensus Forecasts for 1989–1998, and An, Jalles & Loungani (IMF WP/18/39) on 63 countries 1992–2014 — but it exists as a summary statistic, not a dated year-by-year series of recessions-and-whether-they-were-called. The widely repeated "~150 recessions, almost none called a year ahead" count could not be verified against a reachable source, so no number is quoted and nothing was built. Cited in the `macro-imf-world-1y` caveats instead. |
| IMF country forecasts before 2009 | The IMF's Historical WEO Forecasts Database (country forecasts by vintage back to about 1990) is advertised on the April 2025 WEO database page, but the linked spreadsheet returns HTTP 404 `{"error":"Blob not found"}` — a broken link on the IMF's side. The DBnomics mirror of the vintages starts in April 2008, so the country cross-section starts at target year 2009. |
| OECD Economic Outlook country forecast errors | The public SDMX endpoint carries only editions 114–120 (November 2023 onward), at most two scoreable target years; the legacy service that held older editions is retired. |
| Advanced versus emerging split of the IMF country errors | No machine-readable IMF group membership was reachable and the mirror carries group aggregates but not membership. Skipped rather than classified by hand. |
| UN World Population Prospects error by vintage | No tabulated error-by-vintage source located; not fabricated. |
| ECMWF anomaly correlation before 2012 | The famous 1981-present chart is published only as a picture; the numeric WMO Lead Centre record starts in 2011-08. Digitising was rejected: at day three `1 - ACC` is about 0.02 and the best available image's gridlines are irregular by up to 0.4 percentage points, a ±20% error per point. |
| AI weather models as a time series | Every published ML-versus-physics comparison is a one-off fixed test period (GraphCast 2018, Pangu 2018, GenCast 2019, WeatherBench 2 2020 and 2022, AIFS 2023). No dated like-for-like series exists; recorded in the `wx-ecmwf-acc-*` caveats with the crediting quotes. |
