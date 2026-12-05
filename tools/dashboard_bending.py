"""The body and the script of docs/bending.html.

Kept beside tools/build_dashboards.py rather than inside it so the page's prose
and its behaviour can be read as a page, not as a string inside a generator.
The builder supplies `DATA`; nothing here fetches or fits.
"""

from __future__ import annotations

BODY = r"""
<h1>Curve bending</h1>
<p class="lede"><span id="n-series">Nineteen</span> scientific and technical
records with a long stretch that is close to straight. Each one is fitted up to a
break, extrapolated past it, and scored against what actually happened — in its
own units, and in years ahead of or behind the schedule its own history
implied.</p>

<p>On 3 December 2026 the record for the nearest known black hole to Earth fell
for the second time that week, to 129 parsecs, and the astronomer who found it
posted a chart of the record against time with a straight line through it. The
joke was the extrapolation: fit the three points before Gaia DR4 and black holes
reach your back garden in AD 3440; fit the two points after it and they arrive on
Friday at 6:18 pm. The joke only works because the underlying question is a real
one. A record with a regular history is the only kind where "faster than before"
can be given a number rather than asserted, and whether some curves have recently
bent is the question the rest of
<a href="index.html" target="_self">this collection</a> exists to answer.</p>

<p>So: <span id="n-series-2">nineteen</span> series, each selected for a long
regular stretch rather than for being interesting. Four are athletics world records, which no amount of machine
learning touches and which are here to show what an unbent — and a decelerating —
trend looks like. Several are the textbook bends: sequencing cost in 2008,
asteroid discovery in 1998, the TOP500 in 2013. One is the record that prompted
the chart. One, the size of the largest hard semiprime factored, moved twice in
September 2026 after six and a half years of standing still, and both new records
are credited to coding agents.</p>

<div class="controls" id="controls"></div>
<p class="note" id="controls-note"></p>

<h2>Where each series stands against its own pre-trend</h2>
<p>Each series' residual from its extrapolated pre-trend, divided by that
trend's slope. The result is in years: positive means the series reached a level
its own earlier history did not predict until later, negative means it fell
behind. It is the one axis on which a marathon record, an atomic clock and a
black hole can be compared, and it is only meaningful to the extent the pre-trend
was real — the standard-error column in the table below says how much of each
gap would surprise the fit.</p>
<div id="standings" class="wide"></div>
<p class="note">Bars are the most recent observation in each series. Hover for the
record itself; the colour is the domain.</p>

<h2>How the gap opened</h2>
<p>The same quantity for every observation after the break, not just the last.
A series that bent once and stayed bent is a step; a series drifting away from
its trend is a ramp; a series that recovered comes back toward zero.</p>
<div id="overlay" class="wide"></div>

<h2>Series by series</h2>
<p>Observations in native units, the fitted pre-trend as a solid line, its
extrapolation dashed, and a 95% prediction band for a single new observation.
A point outside the band is one the pre-trend would not have expected; a wide
band usually means the fit rested on few points, which is as much a finding as a
narrow one.</p>
<div class="grid" id="cards"></div>

<h2>The numbers</h2>
<div id="table"></div>

<h2>Method</h2>
<p>Every series is transformed first: a log scale means the fit is ordinary
least squares on base-10 logarithms, a linear scale means it is on the values
themselves. Which one a series uses is recorded in its own header and was chosen
to make its regular stretch straight, not to make its ending dramatic. Count
series — exoplanets, asteroids, gravitational waves — are cumulated before
fitting, because the running total is the thing with a trend; the annual counts
are what the CSV holds.</p>

<p>The fit window starts where each series' source says its straight stretch
starts. That matters more than it sounds: fit the largest known prime from its
first row in 1588 and four centuries of hand computation flatten the slope until
the 2024 record reads as a century ahead of schedule. The window control lets you
replace that judgment with the whole series, or with the last twenty, thirty or
fifty years, and watch the answer move.</p>

<p>The break is where the fit stops and the extrapolation starts. By default it
is the one the source itself names — the instrument, the release, the rule change
— with the reason on each card. <em>Best split</em> replaces it with the year
that minimises the residual sum of squares across two independently fitted
segments, reported with the Chow F statistic against a single line, so a series
with no real break shows a small F wherever its best split lands. <em>Common
year</em> puts every series on the same cut, which is the right setting for
asking whether anything happened to all of them at once and the wrong one for any
individual series.</p>

<p>A fit on fewer than five points is badged <span class="badge"
style="background:#fdf0e6;color:#9a4b00">thin</span> and left out of the summary
statistics unless you ask for it. The band around a three-point fit is enormous,
which is the honest answer to a three-point extrapolation and the reason the two
Gaia DR4 records are not, in a statistical sense, surprising at all.</p>

<p>Two series are marked <em>irregular</em> and are never fitted. Gravitational-wave
detections are a step function on observing runs, with structural zeros in the
years the interferometers were switched off; Goldbach verification is eighteen
progress reports from a single project's compute budget. Both are drawn, because
a dashboard that silently dropped the series it could not model would overstate
how often extrapolation is available.</p>

<p>Several series stop being usable before they stop having rows. Numbered minor
planets need a secure multi-opposition orbit, so recent years hold only the
fraction already numbered and the last fifteen bins are a backlog, not a
slowdown. Where that happens the series carries a <code>valid_through</code> date
and later points are drawn hollow and never scored. Every such judgment, and the
reason for it, is in
<a href="https://github.com/tecunningham/ai-discovery-data/blob/main/trends/curation.json">trends/curation.json</a>.</p>

<h3>What this cannot tell you</h3>
<ul>
<li>A bend is not a cause. Every bend identified here has a named instrument,
release or rule change beside it, and in no case does the fit establish that
cause — it only measures the size of the step the cause is credited with.</li>
<li>Selection runs toward bends. These series were chosen for having a regular
stretch, and a regular stretch is easiest to see in hindsight on a series that
later did something. The athletics records are the partial corrective: they were
chosen before anyone looked at whether they had bent.</li>
<li>Bounded quantities cannot keep a constant rate. Solar cell efficiency has a
thermodynamic ceiling and a marathon has a physiological one, so a decelerating
fit there is physics, not a finding about effort.</li>
<li>Records are not rates of progress. One team's funded push moves a record;
a field's productivity does not follow. The
<a href="cumulative.html" target="_self">cumulative index</a> and the problem
pages carry the series where the unit is an event rather than a frontier.</li>
</ul>

<details>
<summary>Per-series caveats, as delivered with each series</summary>
<div id="caveats"></div>
</details>
"""

SCRIPT = r"""
const S = DATA.series;
const C = DATA.domainColours;
const THIN = DATA.thinPoints;

const state = {
  breakMode: "declared",
  commonBreak: 2022,
  window: "declared",
  domains: new Set(S.map(s => s.domain)),
  includeThin: false,
  includeIrregular: false,
  xMode: "calendar",
};

const fmt = (x, d = 2) => (x === null || x === undefined || !isFinite(x))
  ? "—" : x.toLocaleString(undefined, {maximumFractionDigits: d,
                                       minimumFractionDigits: 0});
const yr = x => (x === null || x === undefined || !isFinite(x))
  ? "—" : String(Math.round(x));
const signed = (x, d = 1) => (x === null || !isFinite(x)) ? "—"
  : (x > 0 ? "+" : "") + fmt(x, d);
const esc = t => String(t == null ? "" : t).replace(/[&<>"]/g,
  c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]));

function toZ(s, y) { return s.scale === "log" ? Math.log10(y) : y; }
function fromZ(s, z) { return s.scale === "log" ? Math.pow(10, z) : z; }
function lineAt(f, t) { return f.intercept + f.slope * t; }
function sePred(f, t) {
  if (!f.sxx || f.n < 3) return Infinity;
  return f.sigma * Math.sqrt(1 + 1 / f.n + Math.pow(t - f.tMean, 2) / f.sxx);
}

/* The break the controls currently ask for, as one of the integer years the
   builder actually produced a fit at. "declared" and "best" are per series, so
   they are snapped to the nearest offered year rather than used raw. */
function breakYear(s) {
  if (!s.breaks || !s.breaks.length) return null;
  let want;
  if (state.breakMode === "common") want = state.commonBreak;
  else if (state.breakMode === "best") want = s.chow ? s.chow["break"] : s.breakAt;
  else want = s.breakAt;
  if (want === null || want === undefined) return null;
  if (state.breakMode === "common") {
    // A common year the series cannot support is a blank panel, deliberately:
    // snapping it would quietly compare different cuts across series.
    const year = Math.floor(want);
    return s.breaks.includes(year) ? year : null;
  }
  let best = null, gap = Infinity;
  for (const year of s.breaks) {
    const d = Math.abs(year - want);
    if (d < gap) { gap = d; best = year; }
  }
  return best;
}

function fitFor(s) {
  if (s.trendQuality === "irregular") return null;
  const b = breakYear(s);
  if (b === null) return null;
  const f = s.fits[state.window + "|" + b];
  return f ? Object.assign({}, f, {breakYear: b}) : null;
}

function post(s, f) {
  if (!f) return [];
  const out = [];
  for (const p of s.points) {
    if (p.t <= f.breakYear || !p.fitted) continue;
    const r = toZ(s, p.y) - lineAt(f, p.t);
    const se = sePred(f, p.t);
    out.push({
      t: p.t, y: p.y, label: p.label, credit: p.credit, url: p.url,
      residual: r,
      factor: s.scale === "log" ? Math.pow(10, r) : null,
      sigmas: isFinite(se) && se > 0 ? r / se : null,
      yearsAhead: f.slope ? r / f.slope : null,
    });
  }
  return out;
}

function visible() {
  return S.filter(s => state.domains.has(s.domain)
    && (state.includeIrregular || s.trendQuality !== "irregular"));
}

function scored() {
  const out = [];
  for (const s of visible()) {
    const f = fitFor(s);
    if (!f) continue;
    if (!state.includeThin && f.n < THIN) continue;
    const ps = post(s, f);
    if (!ps.length) continue;
    out.push({s, f, ps, last: ps[ps.length - 1]});
  }
  return out;
}

/* ---- controls ---------------------------------------------------------- */

function controls() {
  const domains = Array.from(new Set(S.map(s => s.domain))).sort();
  const el = document.getElementById("controls");
  el.innerHTML = `
    <div class="control">
      <label for="mode">Break</label>
      <select id="mode">
        <option value="declared">as the source names it</option>
        <option value="best">best split (Chow)</option>
        <option value="common">common year</option>
      </select>
    </div>
    <div class="control" id="common-wrap" hidden>
      <label for="common">Year</label>
      <input type="range" id="common" min="1960" max="2025" step="1">
      <output id="common-out"></output>
    </div>
    <div class="control">
      <label for="window">Fit from</label>
      <select id="window">
        <option value="declared">start of the regular stretch</option>
        <option value="all">the first observation</option>
        <option value="50">50 years before the break</option>
        <option value="30">30 years before the break</option>
        <option value="20">20 years before the break</option>
      </select>
    </div>
    <div class="control">
      <label for="xmode">x axis</label>
      <select id="xmode">
        <option value="calendar">calendar year</option>
        <option value="relative">years since break</option>
      </select>
    </div>
    <div class="control">
      <label><input type="checkbox" id="thin"> include thin fits</label>
    </div>
    <div class="control">
      <label><input type="checkbox" id="irregular"> include irregular series</label>
    </div>`;
  const chips = document.createElement("div");
  chips.className = "chips";
  chips.innerHTML = domains.map(d =>
    `<button class="chip" data-domain="${esc(d)}" aria-pressed="true"
      style="border-color:${C[d] || "#777"}">${esc(d)}</button>`).join("");
  el.parentNode.insertBefore(chips, el.nextSibling.nextSibling);
  chips.addEventListener("click", ev => {
    const chip = ev.target.closest(".chip");
    if (!chip) return;
    const d = chip.dataset.domain;
    const on = chip.getAttribute("aria-pressed") === "true";
    chip.setAttribute("aria-pressed", String(!on));
    if (on) state.domains.delete(d); else state.domains.add(d);
    render();
  });

  const mode = document.getElementById("mode");
  const common = document.getElementById("common");
  const wrap = document.getElementById("common-wrap");
  common.value = state.commonBreak;
  document.getElementById("common-out").textContent = state.commonBreak;
  mode.addEventListener("change", () => {
    state.breakMode = mode.value;
    wrap.hidden = mode.value !== "common";
    render();
  });
  common.addEventListener("input", () => {
    state.commonBreak = +common.value;
    document.getElementById("common-out").textContent = common.value;
    render();
  });
  document.getElementById("window").addEventListener("change", ev => {
    state.window = ev.target.value; render();
  });
  document.getElementById("xmode").addEventListener("change", ev => {
    state.xMode = ev.target.value; render();
  });
  document.getElementById("thin").addEventListener("change", ev => {
    state.includeThin = ev.target.checked; render();
  });
  document.getElementById("irregular").addEventListener("change", ev => {
    state.includeIrregular = ev.target.checked; render();
  });
}

/* ---- charts ------------------------------------------------------------ */

const EMBED = {actions: {export: true, source: false, compiled: false,
                         editor: false}, renderer: "svg"};

function domainScale(slugs) {
  const ds = Array.from(new Set(slugs));
  return {domain: ds, range: ds.map(d => C[d] || "#777")};
}

function standings() {
  const rows = scored().map(({s, f, last}) => ({
    series: s.title,
    slug: s.slug,
    domain: s.domain,
    years: last.yearsAhead,
    sigmas: last.sigmas,
    record: last.label,
    at: Math.round(last.t * 10) / 10,
    breakYear: f.breakYear,
    n: f.n,
  })).filter(r => r.years !== null && isFinite(r.years));
  rows.sort((a, b) => b.years - a.years);
  const node = document.getElementById("standings");
  if (!rows.length) { node.innerHTML = '<p class="empty">No series has a fit under these settings.</p>'; return; }
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    data: {values: rows},
    width: "container",
    height: Math.max(180, 24 * rows.length),
    layer: [
      {mark: {type: "bar", height: 13, cornerRadiusEnd: 2},
       encoding: {
         x: {field: "years", type: "quantitative",
             title: "Years ahead (+) or behind (−) the extrapolated pre-trend"},
         y: {field: "series", type: "nominal", sort: rows.map(r => r.series),
             title: null, axis: {labelLimit: 260}},
         color: {field: "domain", type: "nominal",
                 scale: domainScale(rows.map(r => r.domain)),
                 legend: {orient: "bottom", title: null}},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "record", type: "nominal", title: "latest record"},
           {field: "at", type: "quantitative", title: "set"},
           {field: "years", type: "quantitative", format: ".1f",
            title: "years ahead of trend"},
           {field: "sigmas", type: "quantitative", format: ".2f",
            title: "standard errors from the fit"},
           {field: "breakYear", type: "quantitative", title: "break"},
           {field: "n", type: "quantitative", title: "points in fit"},
         ],
       }},
      {mark: {type: "rule", color: "#1f2328", strokeWidth: 1},
       encoding: {x: {datum: 0}}},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

function overlay() {
  const values = [];
  for (const {s, f, ps} of scored()) {
    values.push({series: s.title, slug: s.slug, domain: s.domain,
                 t: f.breakYear, rel: 0, years: 0, label: "break", sigmas: 0});
    for (const p of ps) {
      values.push({
        series: s.title, slug: s.slug, domain: s.domain,
        t: p.t, rel: p.t - f.breakYear, years: p.yearsAhead,
        label: p.label, sigmas: p.sigmas,
      });
    }
  }
  const node = document.getElementById("overlay");
  if (!values.length) { node.innerHTML = '<p class="empty">Nothing to draw under these settings.</p>'; return; }
  const xf = state.xMode === "calendar" ? "t" : "rel";
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    data: {values},
    width: "container",
    height: 380,
    layer: [
      {mark: {type: "rule", color: "#999", strokeDash: [3, 3]},
       encoding: {y: {datum: 0}}},
      {mark: {type: "line", point: {size: 36, filled: true}, strokeWidth: 2,
              interpolate: "monotone"},
       encoding: {
         x: {field: xf, type: "quantitative",
             title: state.xMode === "calendar" ? "Year" : "Years since the break",
             scale: {nice: false, zero: false}},
         y: {field: "years", type: "quantitative",
             title: "Years ahead (+) or behind (−) the pre-trend"},
         color: {field: "domain", type: "nominal",
                 scale: domainScale(values.map(v => v.domain)),
                 legend: {orient: "bottom", title: null}},
         detail: {field: "slug", type: "nominal"},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "label", type: "nominal", title: "record"},
           {field: "t", type: "quantitative", format: ".1f", title: "year"},
           {field: "years", type: "quantitative", format: ".1f",
            title: "years ahead"},
           {field: "sigmas", type: "quantitative", format: ".2f",
            title: "standard errors"},
         ],
       }},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11},
             legend: {labelFontSize: 11}},
  }, EMBED);
}

function cardSpec(s, f) {
  const pts = s.points.map(p => ({
    t: p.t, y: p.y, label: p.label, credit: p.credit, url: p.url,
    side: !f ? "none" : (p.t <= f.breakYear ? "fitted" : "after"),
    scored: p.fitted,
  }));
  const layers = [];
  const tMin = Math.min.apply(null, pts.map(p => p.t));
  const tMax = Math.max.apply(null, pts.map(p => p.t));
  if (f) {
    const from = Math.min(f.tFirst, f.breakYear);
    const span = Math.max(tMax, f.breakYear) - from;
    const band = [], fitted = [], extra = [];
    const steps = 90;
    for (let i = 0; i <= steps; i++) {
      const t = from + span * i / steps;
      const z = lineAt(f, t);
      const se = sePred(f, t);
      const lo = fromZ(s, z - 1.96 * se), hi = fromZ(s, z + 1.96 * se);
      if (isFinite(lo) && isFinite(hi) && (s.scale !== "log" || lo > 0)) {
        band.push({t, lo: Math.min(lo, hi), hi: Math.max(lo, hi)});
      }
      const row = {t, y: fromZ(s, z)};
      if (t <= f.breakYear) fitted.push(row); else extra.push(row);
    }
    if (extra.length && fitted.length) extra.unshift(fitted[fitted.length - 1]);
    layers.push({mark: {type: "area", opacity: 0.12, color: "#2f6cc1"},
                 data: {values: band},
                 encoding: {x: {field: "t", type: "quantitative"},
                            y: {field: "lo", type: "quantitative"},
                            y2: {field: "hi"}}});
    layers.push({mark: {type: "line", color: "#2f6cc1", strokeWidth: 1.6},
                 data: {values: fitted},
                 encoding: {x: {field: "t", type: "quantitative"},
                            y: {field: "y", type: "quantitative"}}});
    if (extra.length) {
      layers.push({mark: {type: "line", color: "#2f6cc1", strokeWidth: 1.4,
                          strokeDash: [5, 4]},
                   data: {values: extra},
                   encoding: {x: {field: "t", type: "quantitative"},
                              y: {field: "y", type: "quantitative"}}});
    }
    layers.push({mark: {type: "rule", color: "#c1442f", strokeWidth: 1,
                        strokeDash: [2, 3]},
                 data: {values: [{t: f.breakYear}]},
                 encoding: {x: {field: "t", type: "quantitative"},
                            tooltip: {value: "break: " + f.breakYear}}});
  }
  layers.push({
    mark: {type: "point", filled: true, size: 44},
    data: {values: pts},
    encoding: {
      x: {field: "t", type: "quantitative"},
      y: {field: "y", type: "quantitative"},
      color: {field: "credit", type: "nominal",
              scale: {domain: ["human", "ai", "unknown"],
                      range: ["#2f6cc1", "#c1442f", "#777777"]},
              legend: null},
      opacity: {condition: {test: "datum.scored === false", value: 0.25},
                value: 0.95},
      shape: {field: "side", type: "nominal",
              scale: {domain: ["fitted", "after", "none"],
                      range: ["circle", "triangle-up", "circle"]},
              legend: null},
      href: {field: "url", type: "nominal"},
      tooltip: [
        {field: "label", type: "nominal", title: "record"},
        {field: "y", type: "quantitative", title: s.unit, format: ".6~g"},
        {field: "t", type: "quantitative", title: "year", format: ".1f"},
        {field: "credit", type: "nominal", title: "credited"},
      ],
    },
  });
  const pad = Math.max(1, (tMax - tMin) * 0.04);
  // Vega-Lite merges a top-level encoding into every layer, which cannot work
  // here: the band layer's y is `lo` and the line layers' y is `y`. The shared
  // axis settings are therefore pushed into each layer instead, and the scale
  // domains are resolved across layers, which is the default.
  const xScale = {nice: false, zero: false,
                  domain: [tMin - pad,
                           Math.max(tMax, f ? f.breakYear : tMax) + pad]};
  const yScale = {type: s.scale === "log" ? "log" : "linear", nice: true,
                  zero: false};
  for (const layer of layers) {
    const enc = layer.encoding || {};
    if (enc.x) Object.assign(enc.x, {scale: xScale, title: null,
                                     axis: {format: "d"}});
    if (enc.y) Object.assign(enc.y, {scale: yScale, title: s.unit});
  }
  return {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    width: "container",
    height: 190,
    layer: layers,
    config: {view: {stroke: null},
             axis: {labelFontSize: 10, titleFontSize: 10, grid: true,
                    gridColor: "#e7eaee"}},
  };
}

function cards() {
  const host = document.getElementById("cards");
  host.innerHTML = "";
  const list = visible().slice().sort((a, b) => {
    const fa = fitFor(a), fb = fitFor(b);
    const va = fa ? Math.abs((post(a, fa).slice(-1)[0] || {}).yearsAhead || 0) : -1;
    const vb = fb ? Math.abs((post(b, fb).slice(-1)[0] || {}).yearsAhead || 0) : -1;
    return vb - va;
  });
  for (const s of list) {
    const f = fitFor(s);
    const ps = post(s, f);
    const last = ps[ps.length - 1];
    const card = document.createElement("div");
    card.className = "card";
    const badges = [];
    if (s.trendQuality === "irregular") {
      badges.push('<span class="badge" style="background:#eef0f2;color:#57606a">irregular — not fitted</span>');
    }
    if (f && f.n < THIN) {
      badges.push(`<span class="badge" style="background:#fdf0e6;color:#9a4b00">thin fit, n=${f.n}</span>`);
    }
    if ((s.aiExposure || "").startsWith("high")) {
      badges.push('<span class="badge" style="background:#fbe9e7;color:#9c2a18">AI-exposed</span>');
    }
    let stat;
    if (!f) {
      const why = s.trendQuality === "irregular"
        ? (s.curation.trendQualityReason || "declared irregular")
        : "no fit is possible at this break and window";
      stat = `<p class="stat">${esc(why)}</p>`;
    } else if (!last) {
      stat = `<p class="stat">Fitted on ${f.n} points to ${f.breakYear}; no observation after the break.</p>`;
    } else {
      const dir = last.yearsAhead >= 0 ? "ahead of" : "behind";
      const factor = last.factor
        ? ` (${fmt(last.factor > 1 ? last.factor : 1 / last.factor, 2)}× ${last.factor > 1 ? "above" : "below"} the line)`
        : "";
      stat = `<p class="stat"><strong>${signed(last.yearsAhead)} years</strong>
        ${dir} the pre-trend at ${esc(last.label)}${factor};
        ${signed(last.sigmas, 2)} standard errors. Fitted on ${f.n} points,
        ${yr(f.tFirst)}–${f.breakYear}.</p>`;
    }
    const reason = f && s.curation && state.breakMode === "declared"
      && s.curation.breakAtReason
      ? `<p class="stat">Break: ${esc(s.curation.breakAtReason)}</p>` : "";
    card.innerHTML = `<h4>${esc(s.title)}${badges.join("")}</h4>
      <p class="meta">${esc(s.subtitle)}</p>
      <div class="chartbox"></div>${stat}${reason}`;
    host.appendChild(card);
    vegaEmbed(card.querySelector(".chartbox"), cardSpec(s, f), EMBED);
  }
}

function table() {
  const rows = [];
  for (const s of visible()) {
    const f = fitFor(s);
    const ps = post(s, f);
    const last = ps[ps.length - 1];
    const perDecade = f
      ? (s.scale === "log" ? Math.pow(10, f.slope * 10) : f.slope * 10) : null;
    rows.push({
      title: s.title, slug: s.slug, domain: s.domain,
      span: `${yr(s.points[0].t)}–${yr(s.points[s.points.length - 1].t)}`,
      n: s.points.length,
      fitN: f ? f.n : null,
      thin: f ? f.n < THIN : false,
      breakYear: f ? f.breakYear : null,
      rate: perDecade,
      rateLabel: s.scale === "log" ? "× per decade" : `${s.unit}/decade`,
      r2: f ? f.r2 : null,
      years: last ? last.yearsAhead : null,
      sigmas: last ? last.sigmas : null,
      chowBreak: s.chow ? s.chow["break"] : null,
      chowF: s.chow ? s.chow.f : null,
      ratio: s.chow ? s.chow.slopeRatio : null,
      ai: s.aiExposure || "",
    });
  }
  rows.sort((a, b) => (b.years === null) - (a.years === null)
                      || (b.years || 0) - (a.years || 0));
  const cell = (v, d, cls) => `<td class="num ${cls || ""}">${v === null ? "—" : fmt(v, d)}</td>`;
  const html = `<table><thead><tr>
    <th>Series</th><th>Span</th><th>Obs</th><th>Fit n</th><th>Break</th>
    <th>Pre-trend rate</th><th>R²</th><th>Years off</th><th>s.e.</th>
    <th>Best split</th><th>Chow F</th><th>Slope ratio</th></tr></thead><tbody>`
    + rows.map(r => `<tr>
      <td><a href="${DATA.blobBase}/trends/series/${esc(r.slug)}.csv">${esc(r.title)}</a>${
        r.thin ? ' <span class="badge" style="background:#fdf0e6;color:#9a4b00">thin</span>' : ""}</td>
      <td class="num">${esc(r.span)}</td>
      ${cell(r.n, 0)}${cell(r.fitN, 0)}${cell(r.breakYear, 0)}
      <td class="num">${r.rate === null ? "—" : fmt(r.rate, 3) + " " + esc(r.rateLabel)}</td>
      ${cell(r.r2, 3)}
      <td class="num ${r.years > 0 ? "pos" : r.years < 0 ? "neg" : ""}">${signed(r.years)}</td>
      ${cell(r.sigmas, 2)}${cell(r.chowBreak, 0)}${cell(r.chowF, 1)}${cell(r.ratio, 2)}
    </tr>`).join("") + "</tbody></table>";
  document.getElementById("table").innerHTML = html;
}

function caveats() {
  document.getElementById("caveats").innerHTML = S.map(s => {
    const items = (s.caveats || []).map(c => `<li>${esc(c)}</li>`).join("");
    const links = (s.upstream || []).map(u =>
      `<a href="${esc(u)}">${esc(u.replace(/^https?:\/\//, "").slice(0, 70))}</a>`).join("<br>");
    return `<h3>${esc(s.title)}</h3>
      <p class="note">${esc(s.preTrend)}</p>
      <p class="note"><strong>Bend as described by the source:</strong> ${esc(s.bend)}</p>
      <p class="note"><strong>AI exposure:</strong> ${esc(s.aiExposure)}</p>
      <ul class="note">${items}</ul>
      <p class="note">${links}</p>`;
  }).join("");
}

const WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven",
  "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
  "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "twenty-one",
  "twenty-two", "twenty-three", "twenty-four", "twenty-five"];
const word = n => WORDS[n] || String(n);

function counts() {
  const total = S.length;
  const a = document.getElementById("n-series");
  const b = document.getElementById("n-series-2");
  if (a) a.textContent = word(total).replace(/^./, c => c.toUpperCase());
  if (b) b.textContent = word(total);
}

function render() {
  const n = scored().length;
  const total = visible().length;
  document.getElementById("controls-note").textContent =
    `${n} of ${total} shown series have a usable fit under these settings`
    + (state.breakMode === "common"
       ? "; a series with too few observations before the common year is left out rather than snapped to a different cut."
       : ".");
  standings();
  overlay();
  cards();
  table();
}

controls();
counts();
caveats();
render();
"""
