"""The body and the script of docs/forecast-skill.html.

One question: in domains that forecast the same thing over and over and score
themselves afterwards, has the error actually fallen, and how fast? The series
are realised verification statistics — a hurricane track error, a polling error,
a survey of forecasters' GDP miss — one number per year at a fixed lead time.
The same fitting machinery as the other two pages is applied to them, because
"has forecast skill bent?" is the same shape of question as "has this record
bent?".
"""

from __future__ import annotations

from dashboard_question import kicker, opening, prediction

BODY = r"""
__KICKER__
<h1>Has forecast error fallen?</h1>
<p class="lede">Realised forecast error, year by year and decade by decade, in
the domains that forecast the same thing repeatedly and publish their own
scores.</p>
<p class="toc"><a href="#question">Question</a> · <a href="#measured">How it
is measured</a> · <a href="#findings">Main findings</a> ·
<a href="#prediction">The prediction</a> ·
<a href="#detail">Findings by domain</a> · <a href="#charts">Charts</a> ·
<a href="#numbers">Numbers</a> · <a href="#method">Method</a> ·
<a href="#limits">Limits</a> · <a href="#missing">Missing domains</a></p>

__OPENING__
<div id="by-domain"></div>

__PREDICTION__

<h2 id="detail">Findings by domain</h2>
<p>The answer is not the same everywhere, and the spread is the finding:
<strong>one domain has improved steadily and most of the others have
not.</strong></p>
<ul>
<li><strong>Weather is the one.</strong> The National Hurricane Center's
official Atlantic track error has fallen about <strong>3.4% a year for
fifty-six years</strong> at the 48-hour lead, R² 0.89 on a log axis — from 186
nautical miles in 1970 to 53 in 2025, which makes it one of the straightest
long trends in this whole collection, records included. ECMWF's 500 hPa
anomaly correlation improves at 3.4% a year at day three over the window where
numbers rather than pictures are published.</li>
<li><strong>Weather's own improvement has slowed, and effort does not explain
its success.</strong> ECMWF's day-three error fell 4.6% a year over 2012–19
and 1.5% a year over 2019–25, and the break is before the machine-learned
models arrived, not after. Inside the hurricane series, track error fell 4–5%
a year through the 1990s and 2000s while <em>intensity</em> error over the
same years did not move at all, and only began to fall after 2010. Two
forecasts, one agency, one set of observations, opposite histories.</li>
<li><strong>Polls, economies, sport and populations: almost nothing
moves.</strong> Polling error across 61 national elections since 1942 declines
at 0.3% a year, which is indistinguishable from flat. The Survey of
Professional Forecasters' one-year-ahead real GDP error declines at 0.3% a
year over fifty-three years; its unemployment and CPI errors have got
<em>worse</em>. Bookmakers' closing odds on European football, the sharpest
public forecast of a match there is, score no better than they did a decade
ago. UK population projections at a twenty-year lead are worse by 4% a year,
and the Social Security Trustees' four-year cost projection worse by 9%. These
are not obscure backwaters: they are domains with enormous data, enormous
computing and strong incentives, and their published error looks much as it
did decades ago.</li>
<li><strong>Most of a crisis-year miss is the shock, not the
forecaster.</strong> The IMF's one-year-ahead forecast of <em>world</em>
growth is a single number a year, and in 2020 it missed by 15 times its
2011–19 average. Scored instead across about 190 countries, the median country
error in 2020 is 8 times its usual size; scored on each country's growth
<em>relative to the others</em>, which removes the shock they shared, 3 times;
and scored on whether the IMF ranked the countries correctly, less than twice.
The same four statistics are flat over 2009–2024, so the IMF has not got
better at telling countries apart either — but that is a finding about the
forecaster, where the world series is mostly a record of 2009 and 2020.</li>
<li><strong>Mortality projection improved where a fixed rule can be divided
out.</strong> A national life-expectancy projection is one noisy number, so
the actuarial panels also score projections group by group and beside a fixed
rule that simply extends each group's own ten-year trend. The United Nations'
projection of life expectancy ten years ahead, across 154 to 200 countries,
went from an error 91% of the trend rule's in the 1992 revision to 60–69% in
the 2004–2012 revisions, a decline of about 1.5% a year that survives dropping
the pandemic years; at five years the ratio is flat. The UK's projection of
death rates by age and sex shows nothing of the kind: across six vintages its
error is 90% to 117% of the trend rule's, because the official projection and
the rule made the same mistake, extending the fast improvement of the 2000s.
One caution on the UN result — the outcome it is scored against is the UN's
own later estimate, which for countries with poor registration shares a model
with the projections being scored.</li>
<li><strong>Clinical risk prediction: one step, then a plateau.</strong> This
is the other domain where an algorithm, not a person, makes the forecast. On a
fixed test set of 3,236 intensive-care stays, the severity scores published
between 1984 and 2013 rank who will die with an error (one minus the area
under the ROC curve) of 0.22 to 0.28; the first models trained on the
benchmark's own data, in 2017, cut that to about 0.14, and three more years of
published methods stayed between 0.127 and 0.156. Where successive generations
of a bedside score are compared on one cohort, the newer one is often no
better: the 2023 American heart-risk equations discriminate exactly as well as
the 2013 ones they replaced (0.259 both, on 559,241 Californian adults), the
1991 APACHE III out-ranks its 2006 successor on one American hospital's
patients (0.132 against 0.139), and the 2016 quick sepsis criterion is far
worse than the 1996 one it was meant to simplify (0.393 against 0.247 in
Australian and New Zealand intensive care). Where calibration is reported it
improves more than ranking does. Language models have not changed this so far:
on the EHRSHOT benchmark's operational outcomes the best language-model
encoder published by August 2026 scores 0.203, against 0.176 for boosted trees
on counts.</li>
</ul>

<div class="controls" id="controls"></div>
<p class="note" id="controls-note"></p>

<h2 id="charts">Rate of improvement</h2>
<p>The fitted trend in each error series, as a percentage change per year.
Negative is improvement. The bar is the point estimate; the whisker is one
standard error of the slope, so a bar whose whisker crosses zero is a series
with no trend worth claiming.</p>
<div id="rates" class="wide"></div>

<h2>Error over time, series by series</h2>
<p>One panel per series. Each is drawn as a multiple of its own median on the
same log axis in every panel, so a constant percentage improvement is a straight
line and the same slope means the same rate wherever it appears. The dark line
is the fitted trend: solid where its rate is more than two standard errors from
zero, dashed where it is not. The second line of each heading is that rate.</p>
<div class="control"><label><input type="checkbox" id="fullhistory"> show each
domain's full history</label><span class="note">By default every panel runs
from 1970 so that slopes compare across domains as well as within them; with
this on, each domain uses its own span.</span></div>
<div id="indexed" class="wide"></div>
<p class="note" id="indexed-note"></p>

<h2>Is the improvement itself speeding up or slowing down?</h2>
<p>Each series split at its midpoint and fitted twice. A domain improving at a
constant percentage rate sits on the diagonal; above it the rate has slowed,
below it the rate has picked up. This is the curve-bending question applied to
forecasting itself.</p>
<div id="eras" class="wide"></div>
<p class="note">Only series with at least twelve observations and enough span on
both sides of the midpoint appear here.</p>

<h2>Each series in full</h2>
<div class="grid" id="cards"></div>

<h2 id="numbers">The numbers</h2>
<div id="table"></div>

<h2 id="method">Method</h2>
<p>This is a different question from the one the <a href="bending.html"
target="_self">curve-bending page</a> asks of discovery records, and from the
one on the <a href="forecast-error.html" target="_self">extrapolation
page</a>, which asks how wrong particular forecasts turned out. This asks
whether a whole forecasting enterprise has got better at its job. The same
fitting is applied to all of them, so the rates are comparable.</p>

<p>Each series is one published verification statistic, at one fixed lead time,
over one fixed population, one row per year or season. Lead time is held fixed
within a series because it dominates everything else: a 24-hour hurricane track
error and a 120-hour one are different series, not different rows, and they are
given the same <code>group</code> so they can be read together.</p>

<p>Lower is better everywhere on this page. Where a source publishes a skill
score that rises with skill — an anomaly correlation, a Brier skill score — the
series records either the complement or the score itself with its direction
declared, never a mixture, and the conversion is stated in the series' own
subtitle.</p>

<p>Rates are fitted by least squares on base-10 logarithms where the series is
log-scaled, so the slope converts to a constant percentage per year; on the
values themselves otherwise. The standard error on the slope is the usual one
and assumes independent residuals, which these are not — a bad forecasting year
is bad for everyone in the domain at once, and errors within a season are
correlated. Treat the whiskers as indicative.</p>

<p>Several series have an entry that is machine-learned. Since 2023 several
weather models trained on reanalysis have matched or beaten the physics-based
models on headline scores, and where a source publishes a dated like-for-like
comparison the relevant rows carry an AI credit with the crediting sentence
quoted. Where no such series exists, that is recorded in the series' caveats
rather than approximated — and so is every domain where a usable series could
not be assembled at all.</p>

<h2 id="limits">What this cannot tell you</h2>
<ul>
<li><strong>Realised error measures how predictable the world was as much as
how good the forecaster is.</strong> The single most important caveat, and it
cuts both ways: an improving series may be facing an easier world, and a flat
one may be holding its own against a harder one. A macroeconomic forecast
error that doubles in 2008 and again in 2020 is telling you about 2008 and
2020. Only the series that divide by a fixed rule or score a cross-section
separate the two, and the places where that matters most are called out on
each panel.</li>
<li>A fixed formula cannot improve. A single rule scored over a century — an
Elo rating replayed over every NFL season since 1920 — records only how
predictable the league was, so series like that are marked as controls and are
off by default. They are kept for the opposite purpose: where a fixed formula
and a real forecaster are scored on the same events, the gap between them is
the forecaster's contribution with the target's predictability taken
out.</li>
<li>Verification populations change. Forecast evaluations get restated when the
target, the basin, the question set or the scoring rule changes; where that
happened the series either stops or splits, and the caveats say which.</li>
<li>These are the domains that score themselves. A field that publishes
verification statistics is already unusual, and probably unusually good. Nothing
here represents forecasting in general.</li>
<li>An election or a season is one observation, not many. Errors are correlated
within a cycle, so a series with twenty elections in it has rather less
information than twenty independent draws.</li>
</ul>

<h2 id="missing">Domains where no usable annual series could be built</h2>
<p>A domain is missing from this page either because nobody scores it publicly
or because what is published cannot be joined into one comparable series. Both
are findings, and leaving them out silently would make the page's selection look
like the world's.</p>
<ul>
<li><strong>Epidemic forecasting</strong> has no series spanning more than three
seasons on one definition. CDC's FluSight changed its target in 2021-22 (weighted
ILI to hospital admissions) and its horizon convention again in 2023-24; the
pre-2021 era scored an exponentiated multibin log score that is on no common
scale with the weighted interval score used since. Worse, the relative skill
published per season is <em>pairwise</em>, measured against whichever other
models submitted that season and a baseline re-estimated each year, so an
apparent fall from 0.71 to 0.62 may be a change in the competitor pool rather
than in anybody's forecast. The COVID-19 hub series shown here is quarterly over
three years within a single pandemic, and tracks the epidemic's phase rather
than the calendar. A real epidemiology series would require rescoring the hub's
own model outputs with one fixed horizon set and one fixed definition, and would
still not bridge 2021-22. The weekly hub scores since 2023, each
against the hub's own naive baseline on the same weeks, are on the
<a href="forecast-2026.html" target="_self">2026 page</a>, where three seasons
is enough to compare one year with the last.</li>
<li><strong>Machine-learned weather models, as a series.</strong> This is the
one most relevant to why this collection exists, and as an annual series it
does not exist. Every
published comparison of an ML model against the physics-based models is a
<em>one-off fixed test period</em> — GraphCast on 2018, Pangu-Weather on 2018,
GenCast on 2019, WeatherBench 2 on 2020 and 2022, ECMWF's own AIFS on 2023 —
so there is no dated, like-for-like, year-by-year series to put beside the
operational ones above. ECMWF's live AI-versus-IFS chart plots score against
forecast day for one rolling season and keeps no archive. The nearest thing is
monthly, short, and computed here rather than published: ECMWF's
machine-learned model scored against its physics model on identical targets
since March 2024, from the centre's open forecast files, on the
<a href="forecast-2026.html" target="_self">2026 page</a>. What can be said from
operational verification is that through 2025 the ML models have not bent
ECMWF's own curve; the measurable change in that window is a slowdown that
predates them. The clearest dated AI credit in this domain is not ECMWF's but
the National Hurricane Center's 2025 verification report, which records that
one model, Google DeepMind's ensemble mean, slightly outperformed the official
forecast at 12 to 72 hours, and beat it and every consensus aid at 48 to 120
hours in the east Pacific. 2025 is the first season NHC used AI guidance
operationally; the 2025 row of all eight hurricane series carries that quote,
credited <code>unknown</code> rather than <code>ai</code>, because the official
forecast remains a human product.</li>
<li><strong>Published forecast-tournament calibration.</strong> FiveThirtyEight's
"Checking Our Work" was the only cross-cycle scoring series computed the same way
over many years. ABC shut the site down in March 2025 and every path under it now
returns an HTML page; the GitHub repository retains one cycle. Nothing else
published scores the same race universe with the same rule across cycles, so
splicing sources would answer the question falsely.</li>
<li><strong>Long-horizon actuarial projection.</strong> The US Social Security
Trustees publish a verification table at a four-year lead and nothing longer, so
the 10-, 25- and 75-year projections that matter most to the programme have no
published accuracy series at all.</li>
</ul>

<details>
<summary>Per-series caveats, as delivered with each series</summary>
<div id="caveats"></div>
</details>
"""

BODY = (BODY.replace("__KICKER__", kicker("long-run"))
            .replace("__OPENING__", opening("long-run"))
            .replace("__PREDICTION__", prediction()))

SCRIPT = r"""
const S = DATA.series;
const C = DATA.domainColours;
const THIN = DATA.thinPoints;

const state = {
  domains: new Set(S.map(s => s.domain)),
  // A series whose whole span is a few years can post a huge percentage rate
  // and sit at the top of the ranking while saying nothing about decades. Those
  // are curated "short" in trends/curation.json and are off by default rather
  // than dropped, because "no trend inside this window" is still a finding.
  short: false,
  // One fixed formula replayed over history (an Elo rating) cannot get better,
  // so its error over time says how predictable the target was and nothing
  // about forecasting. Curated "forecaster": "fixed"; kept as controls, off by
  // default, because the page asks whether forecasting improves.
  fixed: false,
  fullHistory: false,
};

const fmt = (x, d = 2) => (x === null || x === undefined || !isFinite(x))
  ? "—" : x.toLocaleString(undefined, {maximumFractionDigits: d});
const yr = x => (x === null || x === undefined || !isFinite(x))
  ? "—" : String(Math.round(x));
const signed = (x, d = 1) => (x === null || !isFinite(x)) ? "—"
  : (x > 0 ? "+" : "") + fmt(x, d);
const esc = t => String(t == null ? "" : t).replace(/[&<>"]/g,
  c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]));

const EMBED = {actions: {export: true, source: false, compiled: false,
                         editor: false}, renderer: "svg"};

function toZ(s, y) { return s.scale === "log" ? Math.log10(y) : y; }
function fromZ(s, z) { return s.scale === "log" ? Math.pow(10, z) : z; }

/* Least squares, in the browser this time: unlike the other two pages there is
   no grid of control settings to precompute, only one fit per series and one
   per half, and doing it here keeps the payload to the observations. */
function ols(pts) {
  const n = pts.length;
  if (n < 3) return null;
  const tm = pts.reduce((a, p) => a + p.t, 0) / n;
  const zm = pts.reduce((a, p) => a + p.z, 0) / n;
  let sxx = 0, sxy = 0;
  for (const p of pts) { sxx += (p.t - tm) ** 2; sxy += (p.t - tm) * (p.z - zm); }
  if (sxx <= 0) return null;
  const slope = sxy / sxx;
  const intercept = zm - slope * tm;
  let ssr = 0, szz = 0;
  for (const p of pts) {
    ssr += (p.z - intercept - slope * p.t) ** 2;
    szz += (p.z - zm) ** 2;
  }
  const sigma = Math.sqrt(ssr / (n - 2));
  return {slope, intercept, n, sigma, tMean: tm, sxx,
          se: sigma / Math.sqrt(sxx),
          r2: szz > 0 ? 1 - ssr / szz : 1, tFirst: pts[0].t,
          tLast: pts[n - 1].t};
}

function obs(s) {
  return s.points
    .filter(p => p.fitted && (s.scale !== "log" || p.y > 0))
    .map(p => ({t: p.t, y: p.y, z: toZ(s, p.y), label: p.label,
                credit: p.credit, url: p.url}));
}

/* A slope in log10 units per year becomes a percentage per year. For a linear
   series the same question has no single answer, so the percentage is taken
   against the series' own mean level and labelled as such. */
function seriesMean(s) {
  const pts = obs(s);
  return pts.reduce((a, p) => a + p.y, 0) / Math.max(1, pts.length);
}

function percentPerYear(s, fit) {
  if (!fit) return null;
  if (s.scale === "log") return (Math.pow(10, fit.slope) - 1) * 100;
  const mean = seriesMean(s);
  return mean ? 100 * fit.slope / mean : null;
}

/* The same transform applied to one standard error of the slope, so that every
   bar in the ranking gets a whisker. It has to be the same transform and the
   same denominator as the rate, or the whisker is not on the rate's scale.
   Without this the linear-scale series - 29 of the 41 here - drew a bare point,
   and the ranking put a slope indistinguishable from zero at the top of the
   chart with nothing on screen to say so. */
function percentSe(s, fit) {
  if (!fit || !isFinite(fit.se)) return null;
  if (s.scale === "log") {
    return (Math.pow(10, fit.slope + fit.se) - Math.pow(10, fit.slope - fit.se)) * 50;
  }
  const mean = seriesMean(s);
  return mean ? 100 * fit.se / Math.abs(mean) : null;
}

function visible() {
  return S.filter(s => state.domains.has(s.domain)
    && (state.short || s.trendQuality !== "short")
    && (state.fixed || s.forecaster !== "fixed"));
}

function fitted() {
  const out = [];
  for (const s of visible()) {
    const pts = obs(s);
    const fit = ols(pts);
    if (!fit) continue;
    out.push({s, pts, fit, rate: percentPerYear(s, fit)});
  }
  return out;
}

/* ---- controls ---------------------------------------------------------- */

function controls() {
  const domains = Array.from(new Set(S.map(s => s.domain))).sort();
  const el = document.getElementById("controls");
  const nShort = S.filter(s => s.trendQuality === "short").length;
  const fixedSeries = S.filter(s => s.forecaster === "fixed");
  const nFixed = fixedSeries.length;
  el.innerHTML = `<div class="control"><label>Domains</label>
      <div class="chips">${domains.map(d =>
        `<button class="chip" data-domain="${esc(d)}" aria-pressed="true"
          style="border-color:${C[d] || "#777"}">${esc(d)}</button>`).join("")}
      </div></div>
    <div class="control"${nShort ? "" : " hidden"}>
      <label><input type="checkbox" id="short"> include short series</label>
      <span class="note">${nShort} series span only a few years; a percentage
        rate from one of those can top the ranking without meaning anything
        about decades.</span>
    </div>
    <div class="control"${nFixed ? "" : " hidden"}>
      <label><input type="checkbox" id="fixed"> include fixed-formula controls</label>
      <span class="note">${nFixed} series score one unchanging formula over
        history — an Elo rating, or a rule that extends each group's own past
        trend. Their error tracks how predictable the target was, not whether
        forecasting improved.</span>
    </div>`;
  el.addEventListener("click", ev => {
    const chip = ev.target.closest(".chip");
    if (!chip) return;
    const d = chip.dataset.domain;
    const on = chip.getAttribute("aria-pressed") === "true";
    chip.setAttribute("aria-pressed", String(!on));
    if (on) state.domains.delete(d); else state.domains.add(d);
    render();
  });
  const box = document.getElementById("short");
  if (box) box.addEventListener("change", () => {
    state.short = box.checked;
    render();
  });
  const fixedBox = document.getElementById("fixed");
  if (fixedBox) fixedBox.addEventListener("change", () => {
    state.fixed = fixedBox.checked;
    render();
  });
  const full = document.getElementById("fullhistory");
  if (full) full.addEventListener("change", () => {
    state.fullHistory = full.checked;
    indexed();
  });
  // The grid sizes its cells from the container, so it has to be redrawn when
  // the container changes width.
  let resizeTimer = null;
  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(indexed, 200);
  });
}

/* ---- panels ------------------------------------------------------------ */

function rates() {
  const values = fitted().map(({s, fit, rate}) => {
    const seRate = percentSe(s, fit);
    return {
      series: s.title, slug: s.slug, domain: s.domain, group: s.group || "",
      lead: s.lead || "", rate, se: seRate,
      lo: seRate === null ? rate : rate - seRate,
      hi: seRate === null ? rate : rate + seRate,
      n: fit.n, r2: fit.r2,
      span: `${yr(fit.tFirst)}–${yr(fit.tLast)}`,
    };
  }).filter(v => v.rate !== null && isFinite(v.rate));
  values.sort((a, b) => a.rate - b.rate);
  const node = document.getElementById("rates");
  if (!values.length) { node.innerHTML = '<p class="empty">Nothing selected.</p>'; return; }
  const ds = Array.from(new Set(values.map(v => v.domain)));
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    data: {values},
    width: "container",
    height: Math.max(200, 23 * values.length),
    layer: [
      {mark: {type: "bar", height: 12, cornerRadiusEnd: 2},
       encoding: {
         x: {field: "rate", type: "quantitative",
             title: "Change in forecast error, per cent a year (negative is improvement)"},
         y: {field: "series", type: "nominal", sort: values.map(v => v.series),
             title: null, axis: {labelLimit: 300}},
         color: {field: "domain", type: "nominal",
                 scale: {domain: ds, range: ds.map(d => C[d] || "#777")},
                 legend: {orient: "bottom", title: null}},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "lead", type: "nominal", title: "lead time"},
           {field: "span", type: "nominal", title: "span"},
           {field: "n", type: "quantitative", title: "observations"},
           {field: "rate", type: "quantitative", format: ".2f",
            title: "per cent a year"},
           {field: "se", type: "quantitative", format: ".2f",
            title: "± one standard error"},
           {field: "r2", type: "quantitative", format: ".3f", title: "R²"},
         ],
       }},
      {mark: {type: "rule", color: "#1f2328", strokeWidth: 1.2,
              opacity: 0.55},
       encoding: {
         x: {field: "lo", type: "quantitative"},
         x2: {field: "hi"},
         y: {field: "series", type: "nominal", sort: values.map(v => v.series)},
       }},
      {mark: {type: "rule", color: "#1f2328", strokeWidth: 1},
       encoding: {x: {datum: 0}}},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

/* One panel per series. This replaced a single chart with every series on it,
   which was unreadable: forty lines, the noisiest of them swinging fiftyfold
   from one year to the next across the rest. Splitting the series up costs
   nothing as long as every panel keeps the same axes, because the point of the
   chart is to compare slopes and a slope survives being moved to its own
   panel.

   Each series is divided by its own median rather than by its first
   observation: a series whose first year happened to be a good or a bad one
   was drawn wholly above or below the others for no reason to do with its
   trend. */
const DOMAIN_ORDER = ["weather", "energy", "judgmental", "elections",
                      "macroeconomics", "finance", "actuarial", "sport",
                      "epidemiology", "other"];
const Y_LO = 0.1, Y_HI = 10;

function median(xs) {
  const v = xs.slice().sort((a, b) => a - b);
  const m = Math.floor(v.length / 2);
  return v.length % 2 ? v[m] : (v[m - 1] + v[m]) / 2;
}

function indexed() {
  const host = document.getElementById("indexed");
  const note = document.getElementById("indexed-note");
  host.innerHTML = "";
  const list = fitted();
  if (!list.length) {
    host.innerHTML = '<p class="empty">Nothing selected.</p>';
    if (note) note.textContent = "";
    return;
  }
  const cw = host.clientWidth || 1000;
  const cols = Math.max(2, Math.min(6, Math.floor(cw / 190)));
  const cellW = Math.max(110, Math.floor((cw - 86) / cols) - 12);
  const omitted = [], clamped = [];
  let held = 0;

  const domains = Array.from(new Set(list.map(x => x.s.domain))).sort((a, b) => {
    const ia = DOMAIN_ORDER.indexOf(a), ib = DOMAIN_ORDER.indexOf(b);
    return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
  });

  for (const d of domains) {
    const members = list.filter(x => x.s.domain === d).sort((a, b) =>
      (a.s.group || "").localeCompare(b.s.group || "")
      || a.s.slug.localeCompare(b.s.slug, undefined, {numeric: true}));
    const values = [];
    let tMin = Infinity, tMax = -Infinity;
    members.forEach(({s, pts, fit, rate}, ord) => {
      const drawable = pts.filter(p => p.y > 0);
      for (const p of pts) {
        if (!(p.y > 0)) omitted.push(`${s.short || s.title} (${yr(p.t)})`);
      }
      if (!drawable.length) return;
      const base = median(drawable.map(p => p.y));
      const se = percentSe(s, fit);
      const sure = se !== null && Math.abs(rate) > 2 * se;
      const panel = `${s.short || s.title}`
        + `${s.forecaster === "fixed" ? " (fixed formula)" : ""}`
        + `|${rate > 0 ? "+" : rate < 0 ? "−" : ""}${Math.abs(rate).toFixed(1)}% a year`
        + `${se === null ? "" : ` ± ${se.toFixed(1)}`}`;
      let out = 0;
      // Several results on one date (every published method on a benchmark)
      // are a scatter, not a path: joining them would draw a zigzag.
      const scatter = new Set(drawable.map(p => p.t)).size < drawable.length;
      for (const p of drawable) {
        const rel = p.y / base;
        if (rel < Y_LO || rel > Y_HI) out++;
        values.push({panel, ord, kind: "obs", join: scatter ? "no" : "yes",
                     t: p.t, rel, y: p.y,
                     label: p.label, unit: s.unit, series: s.title});
        tMin = Math.min(tMin, p.t); tMax = Math.max(tMax, p.t);
      }
      if (out) clamped.push(`${s.short || s.title} (${out})`);
      // Points the curation keeps out of the fit (a spliced or provisional
      // row) are still drawn, hollow, so the reader sees what was left out.
      for (const p of s.points) {
        if (p.fitted || !(p.y > 0)) continue;
        values.push({panel, ord, kind: "held", t: p.t, rel: p.y / base, y: p.y,
                     label: p.label + " (not in the fit)", unit: s.unit,
                     series: s.title});
        tMin = Math.min(tMin, p.t); tMax = Math.max(tMax, p.t);
        held++;
      }
      for (let i = 0; i <= 40; i++) {
        const t = fit.tFirst + (fit.tLast - fit.tFirst) * i / 40;
        const y = fromZ(s, fit.intercept + fit.slope * t);
        if (y > 0) values.push({panel, ord, kind: "fit", t, rel: y / base,
                                sure: sure ? "yes" : "no"});
      }
    });
    if (!values.length) continue;

    const x0 = state.fullHistory ? Math.floor(tMin) - 1 : 1969;
    const x1 = state.fullHistory ? Math.ceil(tMax) + 1 : 2027;
    const block = document.createElement("div");
    block.innerHTML = `<h3 style="margin:1.1em 0 0.2em;font-size:1em">
      <span style="display:inline-block;width:0.7em;height:0.7em;border-radius:50%;
        background:${C[d] || "#777"};margin-right:0.4em"></span>${esc(d)}</h3>
      <div class="facets"></div>`;
    host.appendChild(block);
    const x = {field: "t", type: "quantitative",
               scale: {domain: [x0, x1], nice: false, zero: false},
               axis: {format: "d", title: null, tickCount: 4, labelFontSize: 9,
                      grid: false}};
    const y = {field: "rel", type: "quantitative",
               scale: {type: "log", domain: [Y_LO, Y_HI], clamp: true},
               axis: {values: [0.1, 0.3, 1, 3, 10], format: "~g", title: null,
                      labelFontSize: 9, gridColor: "#eceff2"}};
    vegaEmbed(block.querySelector(".facets"), {
      $schema: "https://vega.github.io/schema/vega-lite/v5.json",
      data: {values},
      facet: {field: "panel", type: "nominal", title: null,
              sort: {field: "ord", op: "min"},
              header: {labelExpr: "split(datum.value, '|')", labelFontSize: 11,
                       labelAnchor: "start", labelPadding: 4,
                       labelLimit: cellW + 6}},
      columns: cols,
      spacing: {row: 16, column: 12},
      spec: {
        width: cellW, height: 92,
        layer: [
          {mark: {type: "rule", color: "#b9bfc7", strokeDash: [3, 3]},
           encoding: {y: {datum: 1, type: "quantitative",
                          scale: {type: "log", domain: [Y_LO, Y_HI]}}}},
          {transform: [{filter: "datum.kind === 'obs' && datum.join === 'yes'"}],
           mark: {type: "line", strokeWidth: 1, opacity: 0.8, clip: true,
                  color: C[d] || "#777"},
           encoding: {x, y}},
          {transform: [{filter: "datum.kind === 'obs'"}],
           mark: {type: "point", size: 10, filled: true, opacity: 0.9,
                  clip: true, color: C[d] || "#777"},
           encoding: {
             x, y,
             tooltip: [
               {field: "series", type: "nominal", title: "series"},
               {field: "label", type: "nominal", title: "period"},
               {field: "y", type: "quantitative", format: ".4~g", title: "error"},
               {field: "unit", type: "nominal", title: "unit"},
               {field: "rel", type: "quantitative", format: ".2f",
                title: "× its own median"},
             ]}},
          {transform: [{filter: "datum.kind === 'held'"}],
           mark: {type: "point", size: 26, filled: false, strokeWidth: 1.4,
                  clip: true, color: C[d] || "#777"},
           encoding: {
             x, y,
             tooltip: [
               {field: "series", type: "nominal", title: "series"},
               {field: "label", type: "nominal", title: "period"},
               {field: "y", type: "quantitative", format: ".4~g", title: "error"},
               {field: "unit", type: "nominal", title: "unit"},
             ]}},
          {transform: [{filter: "datum.kind === 'fit'"}],
           mark: {type: "line", strokeWidth: 2, color: "#1f2328", clip: true},
           encoding: {
             x, y,
             strokeDash: {field: "sure", type: "nominal",
                          scale: {domain: ["yes", "no"], range: [[1, 0], [4, 3]]},
                          legend: null}}},
        ],
      },
      config: {view: {stroke: "#d8dde3"},
               axis: {domain: false, tickSize: 3}},
    }, EMBED);
  }

  if (note) {
    const parts = [];
    if (clamped.length) {
      parts.push("The axis runs from a tenth of the median to ten times it; "
        + "observations beyond that are drawn at the edge: "
        + `${clamped.join("; ")}.`);
    }
    if (omitted.length) {
      parts.push("Not drawn, because a log axis has no zero: "
        + `${omitted.join("; ")} - an error of zero at the precision the source `
        + "publishes, shown in the series' own card and in the table below.");
    }
    if (held) {
      parts.push(`Hollow points (${held}) are observations kept out of the `
        + "fitted line - a provisional or spliced row, with the reason in "
        + "trends/curation.json.");
    }
    note.textContent = parts.join(" ");
  }
}

function eras() {
  const values = [];
  for (const {s, pts} of fitted()) {
    if (pts.length < 12) continue;
    const mid = (pts[0].t + pts[pts.length - 1].t) / 2;
    const early = pts.filter(p => p.t <= mid);
    const late = pts.filter(p => p.t > mid);
    if (early.length < 5 || late.length < 5) continue;
    const a = ols(early), b = ols(late);
    if (!a || !b) continue;
    values.push({
      series: s.title, slug: s.slug, domain: s.domain,
      early: percentPerYear(s, a), late: percentPerYear(s, b),
      mid: Math.round(mid), nEarly: a.n, nLate: b.n,
    });
  }
  const node = document.getElementById("eras");
  if (!values.length) { node.innerHTML = '<p class="empty">No series is long enough under these settings.</p>'; return; }
  const all = values.flatMap(v => [v.early, v.late]).filter(isFinite);
  const lo = Math.min.apply(null, all), hi = Math.max.apply(null, all);
  const pad = Math.max(0.5, (hi - lo) * 0.1);
  const ds = Array.from(new Set(values.map(v => v.domain)));
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    width: "container",
    height: 380,
    layer: [
      {data: {values: [{a: lo - pad, b: lo - pad}, {a: hi + pad, b: hi + pad}]},
       mark: {type: "line", color: "#999", strokeDash: [4, 4]},
       encoding: {x: {field: "a", type: "quantitative"},
                  y: {field: "b", type: "quantitative"}}},
      {data: {values},
       mark: {type: "point", filled: true, size: 110, opacity: 0.85},
       encoding: {
         x: {field: "early", type: "quantitative",
             title: "Per cent a year, first half of the series",
             scale: {domain: [lo - pad, hi + pad], nice: false}},
         y: {field: "late", type: "quantitative",
             title: "Per cent a year, second half",
             scale: {domain: [lo - pad, hi + pad], nice: false}},
         color: {field: "domain", type: "nominal",
                 scale: {domain: ds, range: ds.map(d => C[d] || "#777")},
                 legend: {orient: "bottom", title: null}},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "mid", type: "quantitative", format: "d", title: "split at"},
           {field: "early", type: "quantitative", format: ".2f",
            title: "early rate (%/yr)"},
           {field: "late", type: "quantitative", format: ".2f",
            title: "late rate (%/yr)"},
         ],
       }},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

function cardSpec(s, pts, fit) {
  const tMin = pts[0].t, tMax = pts[pts.length - 1].t;
  const pad = Math.max(0.5, (tMax - tMin) * 0.04);
  const line = [];
  for (let i = 0; i <= 60; i++) {
    const t = tMin + (tMax - tMin) * i / 60;
    line.push({t, y: fromZ(s, fit.intercept + fit.slope * t)});
  }
  const xScale = {nice: false, zero: false, domain: [tMin - pad, tMax + pad]};
  const yScale = {type: s.scale === "log" ? "log" : "linear", nice: true,
                  zero: false};
  return {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    width: "container", height: 190,
    layer: [
      {data: {values: line},
       mark: {type: "line", color: "#2f6cc1", strokeWidth: 1.5},
       encoding: {x: {field: "t", type: "quantitative", scale: xScale,
                      title: null, axis: {format: "d"}},
                  y: {field: "y", type: "quantitative", scale: yScale,
                      title: s.unit}}},
      {data: {values: pts},
       mark: {type: "point", filled: true, size: 40},
       encoding: {
         x: {field: "t", type: "quantitative", scale: xScale, title: null,
             axis: {format: "d"}},
         y: {field: "y", type: "quantitative", scale: yScale, title: s.unit},
         color: {field: "credit", type: "nominal",
                 scale: {domain: ["human", "ai", "unknown"],
                         range: ["#2f6cc1", "#c1442f", "#777777"]},
                 legend: null},
         href: {field: "url", type: "nominal"},
         tooltip: [
           {field: "label", type: "nominal", title: "period"},
           {field: "y", type: "quantitative", format: ".4~g", title: s.unit},
           {field: "t", type: "quantitative", format: "d", title: "year"},
           {field: "credit", type: "nominal", title: "credited"},
         ],
       }},
    ],
    config: {view: {stroke: null},
             axis: {labelFontSize: 10, titleFontSize: 10, grid: true,
                    gridColor: "#e7eaee"}},
  };
}

function cards() {
  const host = document.getElementById("cards");
  host.innerHTML = "";
  const list = fitted().slice().sort((a, b) => {
    const g = (a.s.group || "").localeCompare(b.s.group || "");
    return g || a.rate - b.rate;
  });
  for (const {s, pts, fit, rate} of list) {
    const card = document.createElement("div");
    card.className = "card";
    const halving = rate < 0 ? Math.log(0.5) / Math.log(1 + rate / 100) : null;
    const ai = (s.points || []).some(p => p.credit === "ai");
    const badges =
      (s.trendQuality === "short"
        ? '<span class="badge" style="background:#fff3cd;color:#7a5600">short span</span>' : "")
      + (ai
        ? '<span class="badge" style="background:#fbe9e7;color:#9c2a18">has an AI-credited row</span>' : "");
    card.innerHTML = `<h4>${esc(s.title)}${badges}</h4>
      <p class="meta">${esc(s.subtitle)}</p>
      <div class="chartbox"></div>
      <p class="stat"><strong>${signed(rate, 2)}% a year</strong>
        over ${yr(fit.tFirst)}–${yr(fit.tLast)} on ${fit.n} observations,
        R² ${fmt(fit.r2, 2)}${halving && isFinite(halving)
          ? `; error halves every ${fmt(halving, 1)} years` : ""}.</p>
      <p class="stat">${esc(s.preTrend || "")}</p>`;
    host.appendChild(card);
    vegaEmbed(card.querySelector(".chartbox"), cardSpec(s, pts, fit), EMBED);
  }
}

function table() {
  const rows = fitted().map(({s, pts, fit, rate}) => ({
    title: s.title, slug: s.slug, domain: s.domain, group: s.group || "",
    lead: s.lead || "", unit: s.unit,
    span: `${yr(fit.tFirst)}–${yr(fit.tLast)}`,
    n: fit.n, rate, r2: fit.r2,
    first: pts[0].y, last: pts[pts.length - 1].y,
    ratio: pts[0].y ? pts[pts.length - 1].y / pts[0].y : null,
  }));
  rows.sort((a, b) => a.rate - b.rate);
  const cell = (v, d) => `<td class="num">${v === null ? "—" : fmt(v, d)}</td>`;
  document.getElementById("table").innerHTML = `<table><thead><tr>
    <th>Series</th><th>Domain</th><th>Lead</th><th>Span</th><th>Obs</th>
    <th>% a year</th><th>R²</th><th>First</th><th>Latest</th>
    <th>Latest ÷ first</th></tr></thead><tbody>`
    + rows.map(r => `<tr>
      <td><a href="${DATA.blobBase}/trends/skill/${esc(r.slug)}.csv">${esc(r.title)}</a></td>
      <td class="num">${esc(r.domain)}</td><td class="num">${esc(r.lead)}</td>
      <td class="num">${esc(r.span)}</td>${cell(r.n, 0)}
      <td class="num ${r.rate < 0 ? "pos" : "neg"}">${signed(r.rate, 2)}</td>
      ${cell(r.r2, 3)}${cell(r.first, 4)}${cell(r.last, 4)}${cell(r.ratio, 3)}
    </tr>`).join("") + "</tbody></table>";
}

function caveats() {
  document.getElementById("caveats").innerHTML = S.map(s => {
    const items = (s.caveats || []).map(c => `<li>${esc(c)}</li>`).join("");
    const links = (s.upstream || []).map(u =>
      `<a href="${esc(u)}">${esc(u.replace(/^https?:\/\//, "").slice(0, 80))}</a>`)
      .join("<br>");
    return `<h3>${esc(s.title)}</h3>
      <p class="note">${esc(s.preTrend)}</p>
      <p class="note"><strong>Bend as described by the source:</strong> ${esc(s.bend)}</p>
      <p class="note"><strong>AI exposure:</strong> ${esc(s.aiExposure)}</p>
      <ul class="note">${items}</ul>
      <p class="note">${links}</p>`;
  }).join("") || '<p class="note">No skill series are vendored yet.</p>';
}

/* The headline table under "Main findings": each domain's fitted rates in one
   row, so the answer across domains can be read before any chart. */
function byDomain(f) {
  const node = document.getElementById("by-domain");
  if (!f.length) { node.innerHTML = ""; return; }
  const rows = f.filter(x => x.rate !== null && isFinite(x.rate)
                             && x.fit.se > 0)
    .map(x => ({d: x.s.domain, rate: x.rate, z: x.fit.slope / x.fit.se,
                span: x.fit.tLast - x.fit.tFirst}));
  const domains = Array.from(new Set(rows.map(r => r.d))).sort((a, b) => {
    const ia = DOMAIN_ORDER.indexOf(a), ib = DOMAIN_ORDER.indexOf(b);
    return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
  });
  const row = (label, rs, strong) => {
    const text = strong ? `<strong>${esc(label)}</strong>` : esc(label);
    return `<tr><td>${text}</td><td class="num">${rs.length}</td>
      <td class="num">${signed(median(rs.map(r => r.rate)), 1)}%</td>
      <td class="num">${rs.filter(r => r.z < -2).length}</td>
      <td class="num">${rs.filter(r => r.z > 2).length}</td>
      <td class="num">${Math.round(median(rs.map(r => r.span)))}</td></tr>`;
  };
  node.innerHTML = `<table class="compact">
    <thead><tr><th>Domain</th><th>Series fitted</th>
      <th>Median change in error per year</th>
      <th>Improving by &gt;2 se</th><th>Worsening by &gt;2 se</th>
      <th>Median span, years</th></tr></thead>
    <tbody>${domains.map(d => row(d, rows.filter(r => r.d === d), false)).join("")}
      ${row("All domains", rows, true)}</tbody></table>
    <p class="note">Negative is improvement. "actuarial" is mortality and
    population projection; "medicine" is clinical risk prediction. Series too
    short to fit and fixed-formula controls are left out unless switched on
    below.</p>`;
}

function render() {
  const f = fitted();
  const nd = new Set(f.map(x => x.s.domain)).size;
  const ng = new Set(f.map(x => x.s.group).filter(Boolean)).size;
  const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;
  document.getElementById("controls-note").textContent =
    `${plural(f.length, "error series", "error series")} across `
    + `${plural(nd, "domain", "domains")} and `
    + `${plural(ng, "verification programme", "verification programmes")}.`;
  byDomain(f);
  rates();
  indexed();
  eras();
  cards();
  table();
}

controls();
caveats();
render();
"""
