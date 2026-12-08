"""The body and the script of docs/forecast-2026.html.

One question: did realised forecast error change during 2026? The series are
monthly, quarterly or weekly verification statistics that run to late 2026 and
have years of history at the same frequency and on the same definition, so 2026
can be compared with its own recent past period for period. The annual series
behind forecast-skill.html cannot answer this: one number a year says nothing
about what happened inside the year.
"""

from __future__ import annotations

from dashboard_question import kicker, opening, prediction

BODY = r"""
__KICKER__
<h1>Did forecast error change in 2026?</h1>
<p class="lede">Forecast error measured every month, quarter or week, up to the
latest period each source has published, and set against the same periods of
the years before.</p>
<p class="toc"><a href="#question">Question</a> · <a href="#measured">How it
is measured</a> · <a href="#findings">Main findings</a> ·
<a href="#prediction">The prediction</a> ·
<a href="#detail">Findings by domain</a> · <a href="#charts">Charts</a> ·
<a href="#numbers">Numbers</a> · <a href="#method">Method</a> ·
<a href="#limits">Limits</a> · <a href="#sources">Sources</a></p>

__OPENING__
<div id="by-domain"></div>

__PREDICTION__

<h2 id="detail">Findings by domain</h2>
<p>What the charts below and the sources behind them add up to, domain by
domain.</p>
<ul>
<li><strong>Canada's global weather model.</strong> Its five-day error (one
minus the anomaly correlation of the 500&nbsp;hPa height forecast) was 0.082
over June to October 2026, against 0.104 to 0.115 in the same months of
2021–25; through April it had been in line with earlier years. Environment and
Climate Change Canada announced on 27 May 2026 that a hybrid system — its
physics model nudged towards a machine-learned one — was operational. Canada
went from an error 30–40% above ECMWF's at five days to roughly level with it,
and the step shows against weather-balloon observations as well as against
analyses. The verification source does not label model versions, so the
attribution rests on the date.</li>
<li><strong>The other weather centres.</strong> ECMWF's physics model is on the
trend it was already on. The US global model, which has had no upgrade since
November 2022, is flat, which makes it a useful control for how predictable
the atmosphere was. ECMWF's machine-learned model has been scored against its
physics model on identical targets every month since March 2024: its error is
88% of the physics model's at five days, the same as in 2025, and at ten days
its lead closed (0.92 to 0.99) after its own May 2026 upgrade.</li>
<li><strong>Hurricanes.</strong> The Atlantic was too quiet to read: the
National Hurricane Center issued about a third of its usual number of
forecasts and no storm lasted five days, so the Atlantic panels carry no 2026
reading. The East Pacific had a record-active season, and there the official
48-hour track error relative to a fixed statistical baseline was the lowest of
2016–2026, with intensity unchanged. Google DeepMind's model beat the official
track forecast by 2–7% on the same forecasts, a narrower margin than in 2025;
it is now one of the inputs forecasters work from.</li>
<li><strong>Electricity demand.</strong> No common direction. Texas's grid
operator is 30% below expectation and New England's 26% above, each as a step
in one month early in the year. The source does not record what was filed
when, and steps like these have turned out to be changes in filing practice at
three other operators, so neither is evidence about forecasting.</li>
<li><strong>Economies, earnings and markets.</strong> Professional
forecasters' errors for US output, unemployment and inflation are inside their
usual range on three quarters of data; an inflation shock raised year-ahead
inflation errors for forecasters and naive rules alike. Analysts missed
S&amp;P&nbsp;500 earnings by 17% and 27% in the first two quarters, against a
2022–25 median of 6.5%, and by 3.5% in the third — but earnings growth was
unusually large, and relative to a same-as-last-year rule the misses were
ordinary. Market-implied forecasts of interest rates and volatility show
nothing.</li>
<li><strong>Sport, polls and epidemics.</strong> Bookmakers' closing odds on
European football score 0.972 of a frozen Elo rating's error in 2026, against
0.967 before. The final polls understated the Democrats in the November
midterms: the House generic-ballot average missed by about 5 points against a
long-run 3, and Senate and governor averages by 4.4 against 4.2, in the same
direction in 26 of 27 races. The COVID-19 forecast hub's ensemble improved on
its naive baseline (error 0.69 of the baseline's over 39 matched weeks, from
0.81 in 2025); for influenza the comparison depends on which phase of the
epidemic the weeks fall in.</li>
<li><strong>Language models as forecasters.</strong> ForecastBench scores
language models and a panel of superforecasters on the same questions. The best
model's error was 1.19 to 1.21 times the superforecasters' from January to
April 2026 and 0.91 to 0.97 from September on — below parity for the first
time. Three cautions come with the benchmark's construction: the
superforecasters forecast once, in July 2024, and their score is re-estimated
in every snapshot; "the best model" is the best of a field that grew from 184
entries to about 500; and the systems that crossed use tools and scaffolding —
the best model without them is still at about 1.4. On Metaculus, professional
forecasters led the best team of bots by 9 to 20 points in four tournaments
through mid-2025 and by 1.25 in spring 2026, with a published interval that
includes zero. The human crowds and markets show no such change: Metaculus's
community prediction scores as it did, Kalshi's markets on economic releases
are not distinguishable from 2025, and Polymarket's one-off markets score
slightly worse than in 2025 on what their own prices say were harder
questions.</li>
</ul>

<div class="controls" id="controls"></div>
<p class="note" id="controls-note"></p>

<h2 id="charts">2026 against its own recent past</h2>
<p>For each series: the average of 2026's periods, as a percentage above or
below what the same periods of the baseline years lead you to expect. Negative
is better. The whisker is one standard error of that expectation, built from
how much the baseline years differ from one another, so a bar whose whisker
crosses zero is a year like any other.</p>
<p class="note" id="verdict"></p>
<div id="summary" class="wide"></div>

<h2 id="short-head">Too new for a baseline</h2>
<p>Some of the most interesting series began in 2023 or later — the epidemic
forecast hubs in their current form, the machine-learned entrants in them, the
benchmarks that score language models against human forecasters. They have
2026 data but fewer than three earlier years, so there is no expectation to
hold 2026 against and nothing to build a standard error from. The one
comparison they do contain is 2026 against 2025 over the periods both years
have, drawn here without a whisker; a series needs at least three such months
or weeks, or two such quarters, and where they cover only part of 2026 the
label says how many. One year against one year is a description, not a
test.</p>
<div id="short" class="wide"></div>

<h2>Series by series</h2>
<p>One panel per series, each as a multiple of its own baseline median on the
same log axis. Faint points are the individual months, quarters or weeks; the
dark line is the average over the trailing twelve months, which takes the
seasons out; it is drawn wherever that window holds most of a typical year's
periods for the series, so a hurricane basin with four active months a year
gets a line from four points. 2026 is shaded. The second line of each heading is the 2026 reading from the
charts above.</p>
<div class="control"><label><input type="checkbox" id="unread"> also draw
series with no 2026 reading</label></div>
<div id="panels" class="wide"></div>
<p class="note" id="panels-note"></p>

<h2 id="numbers">The numbers</h2>
<div id="table"></div>

<h2 id="method">Method</h2>
<p>Three things make a one-year change hard to read, and the page is built
around them.</p>
<ul>
<li><strong>Seasons.</strong> A January weather forecast is harder than a July
one and a January grid forecast harder than an April one. So 2026 is only ever
compared with the <em>same</em> months, quarters or weeks of earlier years, and
only over the periods 2026 has data for.</li>
<li><strong>How predictable the world was.</strong> A calm year flatters every
forecaster. Wherever a source allows, the series here is the forecaster's error
<em>divided by</em> the error of a fixed naive rule on the same events — a
seven-day persistence forecast of electricity demand, a no-change forecast of
GDP growth, a fixed Elo rating for football. That ratio moves when the
forecaster changes and stays put when only the weather does. The fixed rules
themselves are kept as controls, off by default.</li>
<li><strong>Many series.</strong> With dozens of series a few will sit two
standard errors from expectation by chance. The count that would happen by
chance is printed next to the count that did.</li>
</ul>

<p>Take the periods of 2026 a series has (say January to November). For each
baseline year, average the logarithm of the error over those same periods; a
baseline year missing more than a fifth of them is left out. That gives one
number per year. Under <em>prior average</em> the expectation for 2026 is the
mean of those numbers and its standard error is their standard deviation,
widened for the number of years. Under <em>prior trend</em> a straight line is
fitted through them and extrapolated one step, with the usual prediction
standard error; this is the right comparison for a series that was already
improving, and it needs at least four baseline years. Either way the reading is
the gap between 2026 and the expectation, turned back into a percentage.</p>

<p>Where every period of a series says how many forecasts it averages, the
average over periods is weighted by that count, so that a June with five
hurricane forecasts does not count the same as a September with two hundred.
The table marks those series. For the same series, 2026 gets no reading at
all if it rests on fewer than a third as many forecasts as a typical baseline
year did over the same periods: the standard error comes from how the baseline
years differ, and that says nothing about a year measured far less precisely
than they were.</p>

<p>A few series record an error of exactly zero — an unemployment forecast
that matched the published rate to its one decimal place. Its logarithm does
not exist, so it is counted as half the smallest positive error the series
records. The table marks those series too.</p>

<p>The standard error treats years as independent draws, which is generous: a
forecasting system changes slowly and so does the world it forecasts. With five
to eight baseline years it is also simply imprecise. Read a bar two standard
errors from zero as "worth a look", not as a finding, and look at the panel
before believing it — one bad month can carry a year.</p>

<p>A series needs at least three baseline years to appear in the comparison at
all. Series that end before 2026 are listed in the table with no reading rather
than dropped, because "the source stopped" is worth knowing.</p>

<h2 id="limits">What this cannot tell you</h2>
<ul>
<li><strong>One year is one observation.</strong> Each series contributes a
single 2026 number, judged against five to eight earlier years treated as
independent draws. That is enough to notice a large step and not enough to
confirm a small one.</li>
<li><strong>The series are not independent of each other.</strong> Four lead
times of one weather model are one event, and every grid operator on a
continent shares its weather. The count of series beyond two standard errors
overstates how many separate things happened.</li>
<li><strong>A step in a series is not always a step in forecasting.</strong>
Sources change what they file, how they score and which questions they ask.
Where a step has been traced to a reporting change the series is left out with
the reason recorded; where it has not, the findings above say so.</li>
<li><strong>Attribution rests on dates.</strong> No source here labels which
model version produced a forecast. Where a change lines up with an announced
system upgrade, that coincidence is the evidence.</li>
<li><strong>2026 is not finished.</strong> Sources publish with lags of weeks
to quarters, so each reading covers the periods published so far, compared
with the same periods of earlier years.</li>
<li><strong>These are the domains that score themselves.</strong> A field
that publishes verification statistics is already unusual. Nothing here
represents forecasting in general.</li>
</ul>

<h2 id="sources">Sources and caveats</h2>
<div id="caveats"></div>
"""

BODY = (BODY.replace("__KICKER__", kicker("2026"))
            .replace("__OPENING__", opening("2026"))
            .replace("__PREDICTION__", prediction()))

SCRIPT = r"""
const S = DATA.series;
const C = DATA.domainColours;
const YEAR = 2026;

const state = {
  domains: new Set(S.map(s => s.domain)),
  fixed: false,       // fixed-formula controls
  relOnly: false,     // only series that are a ratio to a fixed baseline
  mode: "mean",       // "mean" or "trend"
  from: 2019,         // first baseline year
  skipCovid: false,   // leave 2020-21 out of the baseline
  unread: false,      // also draw series that have no 2026 reading
};

const fmt = (x, d = 2) => (x === null || x === undefined || !isFinite(x))
  ? "—" : x.toLocaleString(undefined, {maximumFractionDigits: d});
const pct = (x, d = 1) => (x === null || x === undefined || !isFinite(x)) ? "—"
  : (x > 0 ? "+" : x < 0 ? "−" : "") + Math.abs(x).toFixed(d) + "%";
const esc = t => String(t == null ? "" : t).replace(/[&<>"]/g,
  c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]));
const EMBED = {actions: {export: true, source: false, compiled: false,
                         editor: false}, renderer: "svg"};
const DOMAIN_ORDER = ["weather", "energy", "judgmental", "elections",
                      "macroeconomics", "finance", "medicine", "actuarial",
                      "sport", "epidemiology", "other"];

const isRatio = s => /^ratio/i.test(s.unit || "");
const name = s => s.short || s.title.replace(/\s*\((monthly|quarterly|weekly)\)\s*$/i, "");
const mean = xs => xs.reduce((a, b) => a + b, 0) / xs.length;
/* Mean of the logs of a set of points. Where every point of the series says
   how many forecasts it averages (n), a period counts in proportion to that:
   a June with five hurricane forecasts should not weigh the same as a
   September with two hundred. */
function logMean(pts, weighted) {
  let sw = 0, sx = 0;
  for (const p of pts) { const w = weighted ? p.n : 1; sw += w; sx += w * Math.log(p.y); }
  return sx / sw;
}
const hasN = s => s.points.length > 0 && s.points.every(p => p.n > 0);

/* An error of exactly zero is a forecast that matched the outcome at the
   precision the source publishes (an unemployment rate to one decimal). It is
   a real and good observation, and its logarithm does not exist. Such a point
   is counted as half the smallest positive error the series ever records,
   which is what "less than the rounding step" means; dropping it instead
   would throw away exactly the best periods. */
for (const s of S) {
  const zeros = s.points.filter(p => p.y === 0);
  s.floored = zeros.length;
  if (!zeros.length) continue;
  const positive = s.points.filter(p => p.y > 0).map(p => p.y);
  if (!positive.length) continue;
  const floor = Math.min(...positive) / 2;
  for (const p of zeros) { p.y = floor; p.zero = true; }
}
function median(xs) {
  const v = xs.slice().sort((a, b) => a - b);
  const m = Math.floor(v.length / 2);
  return v.length % 2 ? v[m] : (v[m - 1] + v[m]) / 2;
}

function visible() {
  return S.filter(s => state.domains.has(s.domain)
    && (state.fixed || s.forecaster !== "fixed")
    && (!state.relOnly || isRatio(s)));
}

/* The comparison. Everything is done on logarithms, because these are errors
   and ratios of errors: a month at half the usual error and a month at double
   should cancel, and on the raw scale they do not. */
function reading(s) {
  const pts = s.points.filter(p => p.y > 0);
  const now = pts.filter(p => p.yr === YEAR);
  const out = {s, nNow: now.length, years: [], pct: null, se: null, z: null,
               prevPct: null,
               why: ""};
  if (!now.length) { out.why = "no 2026 data"; return out; }
  const periods = new Set(now.map(p => p.per));
  const wt = hasN(s);
  out.weighted = wt;
  const mNow = logMean(now, wt);
  const years = [];
  for (let y = state.from; y < YEAR; y++) {
    if (state.skipCovid && (y === 2020 || y === 2021)) continue;
    const same = pts.filter(p => p.yr === y && periods.has(p.per));
    if (same.length < Math.max(1, 0.8 * periods.size)) continue;
    years.push({y, m: logMean(same, wt), n: wt ? same.reduce((a, q) => a + q.n, 0) : same.length});
  }
  out.years = years;
  const k = years.length;
  if (k < 3) {
    out.why = "fewer than three baseline years";
    // A series too new for a baseline still has one comparison in it: 2026
    // against 2025, over the periods both years have (a flu season that
    // opened three weeks earlier this year is compared on the weeks in
    // common). No expectation, no standard error.
    const prevAll = pts.filter(p => p.yr === YEAR - 1);
    const common = new Set(prevAll.map(p => p.per).filter(q => periods.has(q)));
    const a = now.filter(p => common.has(p.per));
    const b = prevAll.filter(p => common.has(p.per));
    const size = set => wt ? set.reduce((s, q) => s + q.n, 0) : set.length;
    const floor = s.frequency === "quarterly" ? 2 : 3;
    if (common.size >= floor && size(a) >= size(b) / 3) {
      out.prevLevel = Math.exp(logMean(b, wt));
      out.level = Math.exp(logMean(a, wt));
      out.prevPct = (out.level / out.prevLevel - 1) * 100;
      out.matched = common.size;
    }
    return out;
  }
  // The standard error below comes from how the baseline years differ from
  // one another, which only describes 2026 if 2026 is measured about as
  // precisely as they were. One September with seven hurricane forecasts is
  // not, when the Septembers it is compared with had a hundred each.
  const nNow = wt ? now.reduce((a, q) => a + q.n, 0) : now.length;
  const nBase = median(years.map(v => v.n));
  if (nNow < nBase / 3) {
    out.why = `2026 rests on ${nNow} forecast${nNow === 1 ? "" : "s"}, `
      + `against ${Math.round(nBase)} in a typical baseline year`;
    return out;
  }
  const mu = mean(years.map(v => v.m));
  let expect, se;
  if (state.mode === "trend") {
    if (k < 4) { out.why = "trend needs four baseline years"; return out; }
    const yb = mean(years.map(v => v.y));
    let sxx = 0, sxy = 0;
    for (const v of years) { sxx += (v.y - yb) ** 2; sxy += (v.y - yb) * (v.m - mu); }
    const slope = sxy / sxx;
    let sse = 0;
    for (const v of years) sse += (v.m - (mu + slope * (v.y - yb))) ** 2;
    const sigma = Math.sqrt(sse / (k - 2));
    expect = mu + slope * (YEAR - yb);
    se = sigma * Math.sqrt(1 + 1 / k + (YEAR - yb) ** 2 / sxx);
  } else {
    let ss = 0;
    for (const v of years) ss += (v.m - mu) ** 2;
    expect = mu;
    se = Math.sqrt(ss / (k - 1)) * Math.sqrt(1 + 1 / k);
  }
  const diff = mNow - expect;
  out.level = Math.exp(mNow);
  out.expected = Math.exp(expect);
  out.pct = (Math.exp(diff) - 1) * 100;
  out.lo = (Math.exp(diff - se) - 1) * 100;
  out.hi = (Math.exp(diff + se) - 1) * 100;
  out.se = se;
  out.z = se > 0 ? diff / se : null;
  return out;
}

/* ---- controls ---------------------------------------------------------- */

function controls() {
  const domains = Array.from(new Set(S.map(s => s.domain))).sort();
  const nFixed = S.filter(s => s.forecaster === "fixed").length;
  const nRatio = S.filter(isRatio).length;
  const el = document.getElementById("controls");
  el.innerHTML = `<div class="control"><label>Domains</label>
      <div class="chips">${domains.map(d =>
        `<button class="chip" data-domain="${esc(d)}" aria-pressed="true"
          style="border-color:${C[d] || "#777"}">${esc(d)}</button>`).join("")}
      </div></div>
    <div class="control"><label for="mode">Expect 2026 to match</label>
      <select id="mode"><option value="mean">the prior years' average</option>
        <option value="trend">the prior years' trend</option></select>
      <label for="from">baseline from</label>
      <select id="from">${[2012, 2015, 2017, 2019, 2021, 2022].map(y =>
        `<option value="${y}"${y === state.from ? " selected" : ""}>${y}</option>`).join("")}
      </select>
      <label><input type="checkbox" id="covid"> leave 2020–21 out of the baseline</label>
    </div>
    <div class="control"${nRatio ? "" : " hidden"}>
      <label><input type="checkbox" id="rel"> only series measured against a fixed baseline</label>
      <span class="note">${nRatio} series are a forecaster's error divided by a
        naive rule's on the same events, which takes out how predictable the
        period was.</span>
    </div>
    <div class="control"${nFixed ? "" : " hidden"}>
      <label><input type="checkbox" id="fixed"> include fixed-formula controls</label>
      <span class="note">${nFixed} series are the naive rules themselves. Their
        2026 reading says whether 2026 was an easy or a hard year to forecast.</span>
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
  const bind = (id, fn) => {
    const node = document.getElementById(id);
    if (node) node.addEventListener("change", () => { fn(node); render(); });
  };
  bind("mode", n => { state.mode = n.value; });
  bind("from", n => { state.from = +n.value; });
  bind("covid", n => { state.skipCovid = n.checked; });
  bind("rel", n => { state.relOnly = n.checked; });
  bind("fixed", n => { state.fixed = n.checked; });
  bind("unread", n => { state.unread = n.checked; });
  let timer = null;
  window.addEventListener("resize", () => {
    clearTimeout(timer);
    timer = setTimeout(() => panels(visible().map(reading)), 200);
  });
}

/* ---- panels ------------------------------------------------------------ */

// The summary's axis is a ratio on a log scale, so half the expected error and
// double it sit the same distance either side of the line. A handful of
// quarterly series have whiskers many times wider than that; they are clamped
// to the frame rather than allowed to flatten every other bar.
const X_LO = 0.4, X_HI = 2.5;

function summary(rs) {
  const node = document.getElementById("summary");
  const values = rs.filter(r => r.pct !== null).map(r => ({
    series: name(r.s), domain: r.s.domain, pct: r.pct,
    ratio: 1 + r.pct / 100, lo: 1 + r.lo / 100, hi: 1 + r.hi / 100,
    z: r.z, k: r.years.length, n: r.nNow, last: r.s.lastPeriod,
    fixed: r.s.forecaster === "fixed" ? "fixed formula" : "forecaster",
  }));
  values.sort((a, b) => a.pct - b.pct);
  const verdict = document.getElementById("verdict");
  if (!values.length) {
    node.innerHTML = '<p class="empty">No series has both 2026 data and enough baseline years under these settings.</p>';
    verdict.textContent = "";
    return;
  }
  const better = values.filter(v => v.z < -2).length;
  const worse = values.filter(v => v.z > 2).length;
  const med = median(values.map(v => v.pct));
  verdict.innerHTML = `<strong>${values.length} series have a 2026 reading.</strong>
    ${better} ${better === 1 ? "is" : "are"} more than two standard errors
    better than expected and ${worse} more than two worse; chance alone would
    put about ${fmt(0.046 * values.length, 1)} beyond two in either direction
    if the series were independent, which they are not. The median series is
    ${pct(med)} against expectation.`;
  // The same count under the other expectation, because the two answer
  // different questions and the gap between them is itself the finding: a
  // series that has been improving for years beats its own average every
  // year, and only a break from its trend is news.
  const was = state.mode;
  state.mode = was === "mean" ? "trend" : "mean";
  const other = rs.map(r => reading(r.s)).filter(r => r.pct !== null);
  state.mode = was;
  if (other.length) {
    const ob = other.filter(r => r.z < -2).length, ow = other.filter(r => r.z > 2).length;
    verdict.innerHTML += ` Measured against ${was === "mean"
      ? "each series' prior trend instead" : "the prior years' average instead"}:
      ${ob} better, ${ow} worse, median ${pct(median(other.map(r => r.pct)))},
      over ${other.length} series.`;
  }
  const ds = Array.from(new Set(values.map(v => v.domain)));
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    data: {values},
    width: "container",
    height: Math.max(160, 19 * values.length),
    layer: [
      {mark: {type: "bar", height: 10, cornerRadiusEnd: 2},
       encoding: {
         x: {field: "ratio", type: "quantitative",
             title: "2026 error against expectation (left of the line is better)",
             scale: {type: "log", domain: [X_LO, X_HI], clamp: true},
             axis: {values: [0.5, 0.67, 0.8, 1, 1.25, 1.5, 2],
                    labelExpr: "datum.value == 1 ? 'as expected' : (datum.value > 1 ? '+' : '−') + format(abs(datum.value - 1), '.0%')"}},
         x2: {datum: 1},
         y: {field: "series", type: "nominal", sort: values.map(v => v.series),
             title: null, axis: {labelLimit: 320}},
         color: {field: "domain", type: "nominal",
                 scale: {domain: ds, range: ds.map(d => C[d] || "#777")},
                 legend: {orient: "bottom", title: null}},
         opacity: {field: "fixed", type: "nominal",
                   scale: {domain: ["forecaster", "fixed formula"], range: [1, 0.45]},
                   legend: null},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "pct", type: "quantitative", format: "+.1f", title: "per cent vs expected"},
           {field: "z", type: "quantitative", format: "+.2f", title: "standard errors"},
           {field: "n", type: "quantitative", title: "2026 periods"},
           {field: "k", type: "quantitative", title: "baseline years"},
           {field: "last", type: "nominal", title: "last period"},
           {field: "fixed", type: "nominal", title: "kind"},
         ]}},
      {mark: {type: "rule", color: "#1f2328", strokeWidth: 1.2, opacity: 0.6},
       encoding: {x: {field: "lo", type: "quantitative",
                      scale: {type: "log", domain: [X_LO, X_HI], clamp: true}},
                  x2: {field: "hi"},
                  y: {field: "series", type: "nominal",
                      sort: values.map(v => v.series)}}},
      {mark: {type: "rule", color: "#1f2328", strokeWidth: 1},
       encoding: {x: {datum: 1}}},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

const Y_LO = 1 / 3, Y_HI = 3;

function shortSeries(rs) {
  const node = document.getElementById("short");
  const values = rs.filter(r => r.pct === null && r.prevPct !== null).map(r => ({
    series: name(r.s) + (r.s.forecaster === "fixed" ? " (fixed)" : "")
      + (r.matched < 0.8 * r.nNow ? ` — ${r.matched} of ${r.nNow} periods` : ""),
    domain: r.s.domain, pct: r.prevPct, ratio: 1 + r.prevPct / 100,
    level: r.level, prev: r.prevLevel, n: r.matched, last: r.s.lastPeriod,
    unit: r.s.unit,
  }));
  values.sort((a, b) => a.pct - b.pct);
  if (!values.length) {
    node.innerHTML = '<p class="empty">No series of this kind under these settings.</p>';
    return;
  }
  const ds = Array.from(new Set(values.map(v => v.domain)));
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    data: {values},
    width: "container",
    height: Math.max(80, 19 * values.length),
    layer: [
      {mark: {type: "bar", height: 10, cornerRadiusEnd: 2, opacity: 0.75},
       encoding: {
         x: {field: "ratio", type: "quantitative",
             title: `${YEAR} error against the same periods of ${YEAR - 1} (left of the line is better)`,
             scale: {type: "log", domain: [X_LO, X_HI], clamp: true},
             axis: {values: [0.5, 0.67, 0.8, 1, 1.25, 1.5, 2],
                    labelExpr: "datum.value == 1 ? 'same' : (datum.value > 1 ? '+' : '−') + format(abs(datum.value - 1), '.0%')"}},
         x2: {datum: 1},
         y: {field: "series", type: "nominal", sort: values.map(v => v.series),
             title: null, axis: {labelLimit: 320}},
         color: {field: "domain", type: "nominal",
                 scale: {domain: ds, range: ds.map(d => C[d] || "#777")},
                 legend: {orient: "bottom", title: null}},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "pct", type: "quantitative", format: "+.1f", title: `per cent vs ${YEAR - 1}`},
           {field: "level", type: "quantitative", format: ".4~g", title: `${YEAR}`},
           {field: "prev", type: "quantitative", format: ".4~g", title: `${YEAR - 1}, same periods`},
           {field: "unit", type: "nominal", title: "unit"},
           {field: "n", type: "quantitative", title: "periods in both years"},
           {field: "last", type: "nominal", title: "last period"},
         ]}},
      {mark: {type: "rule", color: "#1f2328", strokeWidth: 1},
       encoding: {x: {datum: 1}}},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

function panels(rs) {
  const host = document.getElementById("panels");
  const note = document.getElementById("panels-note");
  host.innerHTML = "";
  const drawn = r => r.pct !== null || r.prevPct !== null;
  const hidden = rs.filter(r => !drawn(r)).length;
  if (!state.unread) rs = rs.filter(drawn);
  if (!rs.length) { host.innerHTML = '<p class="empty">Nothing selected.</p>'; return; }
  const cw = host.clientWidth || 1000;
  const cols = Math.max(2, Math.min(6, Math.floor(cw / 190)));
  const cellW = Math.max(110, Math.floor((cw - 86) / cols) - 12);
  const x0 = state.from, x1 = YEAR + 1;
  let clampedPoints = 0;
  const domains = Array.from(new Set(rs.map(r => r.s.domain))).sort((a, b) => {
    const ia = DOMAIN_ORDER.indexOf(a), ib = DOMAIN_ORDER.indexOf(b);
    return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
  });
  for (const d of domains) {
    const members = rs.filter(r => r.s.domain === d).sort((a, b) =>
      (a.s.group || "").localeCompare(b.s.group || "")
      || a.s.slug.localeCompare(b.s.slug, undefined, {numeric: true}));
    const values = [];
    members.forEach((r, ord) => {
      const s = r.s;
      const pts = s.points.filter(p => p.y > 0 && p.t >= x0 - 1);
      if (!pts.length) return;
      const basePts = pts.filter(p => p.yr >= state.from && p.yr < YEAR);
      const base = median((basePts.length ? basePts : pts).map(p => p.y));
      const head = `${name(s)}${s.forecaster === "fixed" ? " (fixed)" : ""}|`
        + (r.pct === null
           ? (r.prevPct === null ? r.why : `against ${YEAR - 1} only: ${pct(r.prevPct)}`)
           : `2026: ${pct(r.pct)} (${r.z > 0 ? "+" : "−"}${Math.abs(r.z).toFixed(1)} se)`);
      for (const p of pts) {
        const rel = p.y / base;
        if (p.t >= x0 && (rel < Y_LO || rel > Y_HI)) clampedPoints++;
        values.push({panel: head, ord, kind: "obs", t: p.t, rel, y: p.y,
                     label: p.label, unit: s.unit, series: s.title});
      }
      // Trailing one-year mean of the logs. The window must hold most of a
      // typical year's periods for this series, so the line is not drawn
      // through a gap; "typical" is the median number of periods in a
      // calendar year, which is twelve for a year-round monthly series and
      // three to six for a hurricane basin that only has storms in season.
      const perYear = {};
      for (const p of pts) if (p.yr < YEAR) perYear[p.yr] = (perYear[p.yr] || 0) + 1;
      const counts = Object.values(perYear);
      const typical = counts.length ? median(counts) : pts.length;
      const need = Math.max(2, Math.ceil(0.6 * typical));
      const wt = hasN(s);
      for (const p of pts) {
        const win = pts.filter(q => q.t > p.t - 1 + 1e-6 && q.t <= p.t + 1e-6);
        if (win.length < need) continue;
        values.push({panel: head, ord, kind: "avg", t: p.t,
                     rel: Math.exp(logMean(win, wt)) / base});
      }
      values.push({panel: head, ord, kind: "shade", t: YEAR, t2: x1});
    });
    if (!values.length) continue;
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
               axis: {values: [0.5, 1, 2], format: "~g", title: null,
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
        width: cellW, height: 96,
        layer: [
          {transform: [{filter: "datum.kind === 'shade'"}],
           mark: {type: "rect", color: "#f1e9c9", opacity: 0.7},
           encoding: {x: {field: "t", type: "quantitative",
                          scale: {domain: [x0, x1]}},
                      x2: {field: "t2"}}},
          {mark: {type: "rule", color: "#b9bfc7", strokeDash: [3, 3]},
           encoding: {y: {datum: 1, type: "quantitative",
                          scale: {type: "log", domain: [Y_LO, Y_HI]}}}},
          {transform: [{filter: "datum.kind === 'obs'"}],
           mark: {type: "point", size: 7, filled: true, opacity: 0.45, clip: true,
                  color: C[d] || "#777"},
           encoding: {
             x, y,
             tooltip: [
               {field: "series", type: "nominal", title: "series"},
               {field: "label", type: "nominal", title: "period"},
               {field: "y", type: "quantitative", format: ".4~g", title: "error"},
               {field: "unit", type: "nominal", title: "unit"},
               {field: "rel", type: "quantitative", format: ".2f",
                title: "× baseline median"},
             ]}},
          {transform: [{filter: "datum.kind === 'avg'"}],
           mark: {type: "line", strokeWidth: 1.8, color: "#1f2328", clip: true},
           encoding: {x, y}},
        ],
      },
      config: {view: {stroke: "#d8dde3"}, axis: {domain: false, tickSize: 3}},
    }, EMBED);
  }
  note.textContent = (clampedPoints
    ? `The axis runs from a third of the baseline median to three times it; `
      + `${clampedPoints} individual ${clampedPoints === 1 ? "period" : "periods"} beyond that `
      + "are drawn at the edge. "
    : "")
    + (hidden && !state.unread
      ? `${hidden} series with nothing to compare 2026 with (no 2026 data yet, `
        + "or too thin a sample) are not drawn; the table lists them, and the box "
        + "above the panels shows them."
      : "");
}

function table(rs) {
  const rows = rs.slice().sort((a, b) =>
    (a.pct === null) - (b.pct === null) || a.pct - b.pct);
  const cell = (v, d) => `<td class="num">${v === null || v === undefined ? "—" : fmt(v, d)}</td>`;
  document.getElementById("table").innerHTML = `<table><thead><tr>
    <th>Series</th><th>Domain</th><th>Every</th><th>Last period</th>
    <th>2026 periods</th><th>Baseline years</th><th>2026 level</th>
    <th>Expected</th><th>Against expected</th><th>Std errors</th></tr></thead><tbody>`
    + rows.map(r => `<tr>
      <td><a href="${DATA.blobBase}/trends/skill-hf/${esc(r.s.slug)}.csv">${esc(name(r.s))}</a>${
        r.s.forecaster === "fixed" ? ' <span class="badge">fixed formula</span>' : ""}${
        r.weighted ? ' <span class="badge" title="periods weighted by the number of forecasts in each">weighted</span>' : ""}${
        r.s.floored ? ` <span class="badge" title="exact zeros counted as half the smallest positive error">${r.s.floored} zero${r.s.floored === 1 ? "" : "s"}</span>` : ""}</td>
      <td class="num">${esc(r.s.domain)}</td>
      <td class="num">${esc(r.s.frequency.replace(/ly$/, "").replace("month", "month").replace("quarter", "quarter"))}</td>
      <td class="num">${esc(r.s.lastPeriod)}</td>
      ${cell(r.nNow, 0)}${cell(r.years.length, 0)}
      ${cell(r.level, 4)}${cell(r.expected, 4)}
      <td class="num ${r.pct === null ? "" : r.pct < 0 ? "pos" : "neg"}">${
        r.pct === null ? esc(r.why) + (r.prevPct === null ? "" : `; ${pct(r.prevPct)} against ${YEAR - 1}`) : pct(r.pct)}</td>
      <td class="num">${r.z === null ? "—" : (r.z > 0 ? "+" : "−") + Math.abs(r.z).toFixed(2)}</td>
    </tr>`).join("") + "</tbody></table>";
}

function caveats() {
  document.getElementById("caveats").innerHTML = S.map(s => {
    const items = (s.caveats || []).map(c => `<li>${esc(c)}</li>`).join("");
    // An upstream entry is a bare URL, or a sentence with a URL in it.
    const links = (s.upstream || []).map(u => {
      const text = String(u);
      const url = text.match(/https?:\/\/[^\s)]+/);
      const shown = esc(text.replace(/^https?:\/\//, "").slice(0, 90));
      return url ? `<a href="${esc(url[0])}">${shown}</a>` : shown;
    }).join("<br>");
    return `<h3>${esc(s.title)}</h3>
      <p class="note">${esc(s.subtitle)}</p>
      ${s.change2026 ? `<p class="note"><strong>2026, as the series' compiler read it:</strong> ${esc(s.change2026)}</p>` : ""}
      ${s.forecasterNote ? `<p class="note"><strong>Forecaster:</strong> ${esc(s.forecaster)} — ${esc(s.forecasterNote)}</p>` : ""}
      <ul class="note">${items}</ul>
      <p class="note">${links}</p>`;
  }).join("");
}

/* ---- by domain ---------------------------------------------------------- */

/* The headline table under "Main findings": every domain's 2026 reading under
   both expectations at once, whatever the control bar's choice between them,
   because the gap between the two is part of the answer. A domain that was
   already improving beats its own average every year; only a break from its
   trend is a bend. */
function byDomain(list) {
  const node = document.getElementById("by-domain");
  const was = state.mode;
  const read = mode => {
    state.mode = mode;
    return list.map(reading).filter(r => r.pct !== null);
  };
  const avg = read("mean"), trend = read("trend");
  state.mode = was;
  if (!avg.length && !trend.length) { node.innerHTML = ""; return; }
  const domains = Array.from(new Set(list.map(s => s.domain))).sort((a, b) => {
    const ia = DOMAIN_ORDER.indexOf(a), ib = DOMAIN_ORDER.indexOf(b);
    return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
  });
  const cells = rs => rs.length
    ? `<td class="num">${rs.length}</td>
       <td class="num">${pct(median(rs.map(r => r.pct)))}</td>
       <td class="num">${rs.filter(r => r.z < -2).length}</td>
       <td class="num">${rs.filter(r => r.z > 2).length}</td>`
    : `<td class="num">0</td><td class="num">—</td><td class="num">—</td><td class="num">—</td>`;
  const row = (label, pick, strong) => {
    const total = list.filter(s => pick(s)).length;
    const text = strong ? `<strong>${esc(label)}</strong>` : esc(label);
    return `<tr><td>${text}</td><td class="num">${total}</td>
      ${cells(avg.filter(r => pick(r.s)))}${cells(trend.filter(r => pick(r.s)))}</tr>`;
  };
  node.innerHTML = `<table class="compact">
    <thead>
      <tr><th rowspan="2">Domain</th><th rowspan="2">Series</th>
        <th colspan="4">2026 against the earlier years' average</th>
        <th colspan="4">2026 against the earlier years' trend</th></tr>
      <tr><th>with a reading</th><th>median</th><th>better by &gt;2 se</th><th>worse by &gt;2 se</th>
        <th>with a reading</th><th>median</th><th>better by &gt;2 se</th><th>worse by &gt;2 se</th></tr>
    </thead>
    <tbody>${domains.map(d => row(d, s => s.domain === d, false)).join("")}
      ${row("All domains", () => true, true)}</tbody></table>
    <p class="note">Negative is a smaller error than expected. "Series" counts
    every series shown; one gets a reading only if it has 2026 data and enough
    earlier years, and the newer ones are under
    <a href="#short-head">Too new for a baseline</a>. "other" is space weather
    and transit.</p>`;
}

function render() {
  const list = visible();
  const rs = list.map(reading);
  const withNow = rs.filter(r => r.nNow > 0).length;
  document.getElementById("controls-note").textContent =
    `${list.length} series shown, ${withNow} with at least one 2026 period.`;
  byDomain(list);
  summary(rs);
  shortSeries(rs);
  panels(rs);
  table(rs);
}

controls();
caveats();
render();
"""
