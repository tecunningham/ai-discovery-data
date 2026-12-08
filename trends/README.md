# trends/ — reference trends and forecast records

Four cross-series dashboards are built from this directory by
[`tools/build_dashboards.py`](../tools/build_dashboards.py). They come as two
pairs, each pair one question.

**Forecast accuracy** — *how has forecast accuracy improved over time, across
every domain that publishes scores for its own forecasts, and is there a bend
in that curve in 2026?*

| Page | Half of the question | Data | Page source |
| --- | --- | --- | --- |
| [`docs/forecast-skill.html`](../docs/forecast-skill.html) | The long run: has realised error fallen over decades, and how fast? | `skill/` (annual) | [`tools/dashboard_skill.py`](../tools/dashboard_skill.py) |
| [`docs/forecast-2026.html`](../docs/forecast-2026.html) | The bend: is error in 2026 different from the same months, quarters or weeks of earlier years? | `skill-hf/` (sub-annual) | [`tools/dashboard_2026.py`](../tools/dashboard_2026.py) |

Both pages open with the same three sections — the question, how it is
measured, the main findings — written once in
[`tools/dashboard_question.py`](../tools/dashboard_question.py). The headline
figures there are a dated reading of what the pages compute; each page prints
a by-domain table beneath them that is recomputed from the data, so after a
data change compare the two and restate the text if they have parted.

The same file states the prediction the pages test — a decade's progress in
forecast error in the twelve months from December 2026, in six named domains
— and prints, on both pages, what that commits to in each domain and where
each stood going in. Those figures are dated readings too.

**Discovery records** — *is a record off its own pre-trend, and what was
extrapolating that trend worth?*

| Page | Half of the question | Data | Page source |
| --- | --- | --- | --- |
| [`docs/bending.html`](../docs/bending.html) | Fit a pre-trend, extrapolate it, and ask whether anything recent is off it. | `series/` | [`tools/dashboard_bending.py`](../tools/dashboard_bending.py) |
| [`docs/forecast-error.html`](../docs/forecast-error.html) | How wrong were those extrapolations, and published institutional projections of the same shape? | `series/`, `forecasts/` | [`tools/dashboard_forecast.py`](../tools/dashboard_forecast.py) |

The two forecast pages are ordered the same way: the question, how it is
measured, the main findings, findings by domain, the charts, the numbers
behind them, the method, what the method cannot tell you, and the per-series
sources. `curation.json` holds every editorial override for all four pages,
each with its reason.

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
  skill-hf/<slug>.csv     the same, at monthly, quarterly or weekly frequency
  skill-hf/<slug>.json    its metadata, plus frequency, seasonal, last_period, change_2026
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

## skill-hf/: the sub-annual series

`skill/` holds one number a year, which is the right grain for asking whether a
forecasting enterprise has improved over decades and the wrong one for asking
whether anything changed *this* year. `skill-hf/` holds the same kind of series
at the frequency the source publishes — about three hundred of them — and
feeds only `docs/forecast-2026.html`.

Conventions, on top of the shared CSV schema:

- **`date`** is `YYYY-MM` for a month, the *middle* month of the quarter for a
  quarter (`2026-08` is 2026Q3), and a full `YYYY-MM-DD` for a week (the target
  week's end date). The loader turns these into a (year, period) pair so that
  March is compared with March and ISO week 40 with ISO week 40.
- **`note`** begins `n=<int>; ` — how many forecasts the row averages. Where
  every row of a series declares it, the page weights periods by it and refuses
  a 2026 reading that rests on fewer than a third as many forecasts as a
  typical baseline year.
- **slug suffix** `-m`, `-q` or `-w` for the frequency, so a sub-annual series
  never collides with its annual twin in `skill/`. Filenames are unique across
  the whole repository.
- **Triples.** Wherever the source allows, an operational forecaster comes with
  a fixed naive rule scored on the same events (`forecaster: "fixed"` — a
  seven-day persistence forecast of electricity demand, a no-change forecast of
  GDP growth, CLIPER5 for hurricane tracks, a frozen Elo for football) and with
  the ratio of the two, whose slug carries `-rel` or `-vs-`. The ratio is the
  series to read: it moves when the forecaster changes and stays put when only
  the predictability of the period does.
- **`change_2026`** in the JSON is what the series' compiler read off the data
  when it was built. The page recomputes its own reading from the rows and
  prints this alongside, in the caveats, as a second opinion.

Short panel titles for these come from the slug
(`_short_from_slug` in `tools/build_dashboards.py`); a `short` in the series'
own metadata overrides it.

Two provenance notes specific to this folder. The football series are built
from football-data.co.uk's per-season CSV files, whose `robots.txt` names AI
crawlers; the files were fetched once by a script for this dataset, not
crawled, and the repository owner decided on 2026-12-05 to keep the series.
The two NHS hospital-mortality series (`med-shmi-*`) were downloaded from NHS
England's own file host after digital.nhs.uk's landing page returned 403; the
file links were found through the OpenPrescribing mirror, which refused
Python's default client and served plain curl with no headers changed. The
data is openly published, and the repository owner decided on 2026-12-05 to
include the series. The Polymarket series were fetched the same way from
Polymarket's documented public price-history API (403 to Python's default
client, 200 to unmodified curl) and are kept on the same reasoning.
Sites that refused programmatic access outright (RealClearPolitics, the Cook
Political Report, tennis-data.co.uk) were not worked around: the series either
cites a third party that transcribed the figure, says so in the row, and is
marked `confidence: low`, or does not exist.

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

`curation.json` has one section per folder: `series`, `skill`, `skill_hf` and
`forecasts`. A `skip` in `skill_hf` is how a file stays in the repository
without being drawn — the tornado-warning lead time is higher-is-better and not
an error, so it is kept and skipped rather than inverted into an invented
statistic.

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
| Monthly consensus surprises (payrolls, CPI, unemployment) | The consensus histories are licensed (LSEG/Reuters, Bloomberg, Econoday) and no Fed or academic file redistributes one that reaches 2026. |
| GB day-ahead wind forecast (NESO) | The forecast has run 3–7% of capacity above metered output since mid-2023, and from May 2026 the file's forecast timestamps fall on the delivery day, so a day-ahead lead cannot be verified. |
| CAISO demand forecast after May 2022, SPP after April 2025 (EIA-930) | Filing practice changed: CAISO's forecast is stamped an hour early again from June 2022 and a midday gap of up to 27% opens between forecast and reported demand, consistent with storage charging being counted in demand; SPP's forecast sits 4.5–16% above demand in every hour from 7 May 2025. Both series stop at the break rather than record it as forecast error. |
| 2024 in the generic-ballot and Senate/governor polling series | FiveThirtyEight's `raw_polls.csv` stops at 2022 and no source on the same definition was reachable for 2024. Left as a gap; not filled from memory. |
| RealClearPolitics, Cook Political Report, Crystal Ball as primary sources for 2026 | All returned HTTP 403. Not worked around. The 2026 rows cite Wikipedia's transcription and Pew Research's race table and are `confidence: low`. |
| tennis-data.co.uk (per-match ATP/WTA odds since 2001) | HTTP 403 from its front end, including for `robots.txt`. `sport-tennis-closing-brier-m` is a weak substitute with under three years of big events only. |
| Pinnacle closing odds for football in 2026 | The column stops after 14 January 2026 in the source files; the monthly football series use the market-average closing line throughout instead. |
| Human crowd (Metaculus) entry in the COVID-19 Forecast Hub | Twenty-three weeks in 2024-25, national target only: too short and not comparable with the state-level pooling the other entrants are scored on. |
| US Social Security Administration death-probability projections by age and sex | `ssa.gov` returned 403 on every page tried, including the death-probability files and the Actuarial Studies. Not worked around, so the group-level mortality series are UN, ONS and Eurostat only. |
| Eurostat projections before EUROPOP2015; ONS age-specific rates before the 2008-based projections | The older Eurostat tables are retired from its API and only 2015 and 2018 survive on a mirror; no open spreadsheet of the earlier ONS rates was found. Hence three and six vintages. |
| A US daily-temperature forecast series (NWS National Blend of Models) | Started from the Iowa Environmental Mesonet archive and stopped part-way; nothing emitted. WPC's verification is charts only and frozen at March 2025; the NWS Performance Management site did not respond. |
| JTWC and JMA tropical-cyclone forecast verification for 2026 | Neither publishes a 2026 table; the public West Pacific forecast files do not contain JTWC's official forecast, and JMA publishes best tracks but not its forecasts. |
| AI weather models other than ECMWF's AIFS and DeepMind's GDMI as dated series | The WMO lead-centre record carries no AI model as a separate entry; ECMWF stopped running GraphCast, Pangu, FourCastNet and Aurora on 12 May 2026; the 2026 hurricane forecast files contain only GDMI among the AI models. NOAA's AIGFS has two published 90-day windows and no baseline (`wx-emc-*`, kept, too short to draw). |
| Per-company analyst earnings errors, pooled | Not public without a licence, so the cross-section could not be built; the S&P 500 aggregate is scored against a same-as-last-year rule instead. FactSet's public archive starts in December 2016. |
| USDA WASDE, Eurocontrol traffic forecasts, fed funds futures | WASDE's reliability table is one pooled figure with no per-year breakdown; Eurocontrol's monthly forecast-versus-actual PDFs exist but have no index; no public history file for fed funds futures (the T-bill forward and the Atlanta Fed tracker stand in). |
| Large-language-model forecasts against APACHE, SOFA or NEWS2 on the same patients | No usable study found; the one candidate has 70 patients and reports no AUROC. |
| ICNARC, STS/NSQIP, HSMR and other deployed-model audits; GRACE 2.0 versus 3.0 | Not reached, or (GRACE) the two published AUCs are on different cohorts and so are not a series. |
| Manifold, Good Judgment Open, INFER, PredictIt accuracy over time; Metaculus's model leaderboard | No public dated accuracy data obtained; Metaculus's leaderboard pages returned 403 and were not worked around, so its series use the published per-question scores and tournament write-ups. |
