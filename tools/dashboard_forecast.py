"""The body and the script of docs/forecast-error.html.

Two halves. The first refits each reference trend at every vintage in its own
history and scores the extrapolation against what happened, which gives the
error of the simplest possible forecast as a function of how far ahead it
reached. The second holds published institutional forecasts of the same shape —
the IEA's solar projections, the EIA's price cases, the IPCC's temperature paths
— so the two can be read against each other.
"""

from __future__ import annotations

BODY = r"""
<h1>Forecast error</h1>
<p class="lede">What a straight line through a scientific record is actually
worth, measured by refitting every series at every date in its own past and
scoring the result — and, beside it, how well institutions did when they
forecast the same kind of thing on purpose.</p>

<p>The <a href="bending.html" target="_self">companion page</a> fits a pre-trend
and asks whether later observations departed from it. That only means something
if the pre-trend was worth extrapolating in the first place. This page settles
that empirically. Take each series, stand at every date in its history, fit
everything known by then, and ask where the line says the record will be one,
five, ten, twenty years later. Then look it up.</p>

<p>The result is the honest version of the joke that prompted these pages. A
straight line through a record series is not useless — over one or two years it
is usually about right. Over ten it is routinely off by a factor, and its stated
uncertainty is far too narrow: the share of outcomes that land inside a
nominal 95% prediction band is in the table below, and it is not 95%.</p>

<div class="controls" id="controls"></div>
<p class="note" id="controls-note"></p>

<h2>How wrong is a straight line?</h2>
<div id="calibration"></div>
<p class="note">Every (series, vintage, horizon) triple in the selected series.
“Years off” is the residual divided by the fitted slope: how many years early or
late the realised level arrived, relative to what the line predicted. “Inside
95%” is the share of outcomes within 1.96 prediction standard errors of the
fitted line — the number the fit itself claims will be 95%.</p>

<h2>Error against horizon</h2>
<p>The spread of the error at each horizon, over every vintage of every selected
series. Boxes are the interquartile range, whiskers the 5th and 95th percentiles,
the black tick is the median, and the dots to the right of each box are
individual series' medians. The axis is symmetric-log, because one series — the
asteroid count, whose survey-era jump is worth seventy-five years of its own
earlier trend — is two orders of magnitude outside the rest and would otherwise
flatten every other box onto the zero line.</p>
<div id="byhorizon" class="wide"></div>

<h2>Error against the date the forecast was made</h2>
<p>The same errors arranged by vintage instead of horizon, on the same
symmetric-log axis. If extrapolation had got harder over time — if the world were
becoming less predictable — these would fan out toward the right.</p>
<div id="byorigin" class="wide"></div>

<h2>One series, every vintage</h2>
<p>Each thin line is a forecast made from everything known at its own starting
point, extended forward. The heavy line is what happened.</p>
<div class="control" style="margin:0.6em 0">
  <label for="fanpick">Series</label>
  <select id="fanpick"></select>
</div>
<div id="fan" class="wide"></div>
<p class="note" id="fan-note"></p>

<h2>Forecasts people actually published</h2>
<p>Naive extrapolation is a floor, not a benchmark — institutions forecasting
these quantities have models, judgment and scenarios. Four bodies of published
projections are transcribed here with a source URL on every row: the
International Energy Agency's World Energy Outlook on solar generation, the US
Energy Information Administration's Annual Energy Outlook on the oil price, the
gas price and renewable generation, and the IPCC assessment reports on global
mean surface temperature. Each edition is a vintage; each vintage's projection
path is a line; the realised series is in black.</p>
<p>They do not fail the same way. The IEA's solar projections are wrong in one
direction every single time. The EIA's oil price is wrong in both directions
and roughly unbiased on average while being enormous in absolute terms. The
IPCC's temperature projections are, over twenty-year horizons, close to
unbiased and small — which is worth stating plainly on a page about forecasts
going wrong.</p>
<div id="topics"></div>

<h2>Method</h2>
<p>A backtest vintage is one of the series' own observation dates. At that date
the fit uses every observation from the start of the series' regular stretch up
to and including it — the same window the companion page calls <em>start of the
regular stretch</em> — and the forecast is evaluated against the series' standing
level at the target date, which is the last observation at or before it. For a
record series that standing level is the record; for a cumulated count it is the
running total; for a level series it is the last reading. A vintage with fewer
than three points, or spanning under eight years, is skipped rather than fitted.</p>

<p>Errors are reported in three units. The residual is in the units the fit works
in, so logarithms for a log-scaled series. The ratio is that residual
exponentiated, which reads as “the record was 3.1× further along than the
forecast”. Years off is the residual divided by the slope, which is the only one
comparable across series, and the one the summary table uses. All three carry the
sign of improvement: positive means reality got there sooner than the line said.</p>

<p>For published forecasts the vintage is the publication date of the document
the number was read from, never a later restatement, and the scenario is the
publication's own name for it. Rebasing — between dollar years, between
temperature baselines — is the single easiest way to get this comparison wrong,
so where it was necessary it is recorded per row and described in the topic's
caveats. The IPCC paths in particular are aligned to the observational record
over a window that ends before publication, and the offset applied to each is in
every row's note.</p>

<h3>What this cannot tell you</h3>
<ul>
<li>The backtest grades extrapolation, not forecasters. Nobody published these
straight lines; they are the null model the published forecasts should beat.</li>
<li>Vintages overlap heavily. Successive fits share almost all their data, so the
errors are strongly serially correlated and the spread at a given horizon is not
a sample of independent draws. Read the boxes as description, not inference.</li>
<li>A series that stopped moving scores as a huge error at long horizons —
correctly, since the line kept going. The largest known prime and the men's high
jump both do this, and it is the same phenomenon as a bend, seen from the other
side.</li>
<li>Published forecasts are conditional. The IEA's and EIA's scenarios assume
stated policy; a projection that is wrong because policy changed is not the same
failure as one that is wrong about technology, and nothing here separates
them.</li>
</ul>

<details>
<summary>Per-topic caveats, as delivered with each body of forecasts</summary>
<div id="caveats"></div>
</details>
"""

SCRIPT = r"""
const S = DATA.series;
const T = DATA.topics || [];
const C = DATA.domainColours;

const state = {
  domains: new Set(S.map(s => s.domain)),
  includeIrregular: false,
  unit: "years",
};

const fmt = (x, d = 2) => (x === null || x === undefined || !isFinite(x))
  ? "—" : x.toLocaleString(undefined, {maximumFractionDigits: d});
const signed = (x, d = 1) => (x === null || !isFinite(x)) ? "—"
  : (x > 0 ? "+" : "") + fmt(x, d);
const esc = t => String(t == null ? "" : t).replace(/[&<>"]/g,
  c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]));

const EMBED = {actions: {export: true, source: false, compiled: false,
                         editor: false}, renderer: "svg"};

function visible() {
  return S.filter(s => state.domains.has(s.domain)
    && (state.includeIrregular || s.trendQuality !== "irregular")
    && s.backtest && s.backtest.length);
}

function rows() {
  const out = [];
  for (const s of visible()) {
    for (const b of s.backtest) {
      out.push({
        series: s.title, slug: s.slug, domain: s.domain, scale: s.scale,
        origin: b.o, horizon: b.h, target: b.o + b.h,
        years: b.y, sigmas: b.s,
        ratio: s.scale === "log" && b.p ? b.a / b.p : null,
        predicted: b.p, actual: b.a, n: b.n,
      });
    }
  }
  return out;
}

function quantile(sorted, q) {
  if (!sorted.length) return null;
  const pos = (sorted.length - 1) * q;
  const lo = Math.floor(pos), hi = Math.ceil(pos);
  return sorted[lo] + (sorted[hi] - sorted[lo]) * (pos - lo);
}

/* ---- controls ---------------------------------------------------------- */

function controls() {
  const domains = Array.from(new Set(S.map(s => s.domain))).sort();
  const el = document.getElementById("controls");
  el.innerHTML = `
    <div class="control">
      <label for="unit">Error in</label>
      <select id="unit">
        <option value="years">years early or late</option>
        <option value="sigmas">standard errors of the fit</option>
      </select>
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
  document.getElementById("unit").addEventListener("change", ev => {
    state.unit = ev.target.value; render();
  });
  document.getElementById("irregular").addEventListener("change", ev => {
    state.includeIrregular = ev.target.checked; render();
  });
}

/* ---- panels ------------------------------------------------------------ */

function calibration() {
  const all = rows();
  const html = ["<table><thead><tr><th>Horizon</th><th>Forecasts</th>" +
    "<th>Series</th><th>Median years off</th><th>Median |years off|</th>" +
    "<th>90% of errors within</th><th>Inside 95% band</th>" +
    "<th>Median ratio (log series)</th></tr></thead><tbody>"];
  for (const h of DATA.horizons) {
    const set = all.filter(r => r.horizon === h && r.years !== null
                                && isFinite(r.years));
    if (!set.length) continue;
    const years = set.map(r => r.years).sort((a, b) => a - b);
    const abs = set.map(r => Math.abs(r.years)).sort((a, b) => a - b);
    const inside = set.filter(r => r.sigmas !== null && Math.abs(r.sigmas) <= 1.96);
    const withSigma = set.filter(r => r.sigmas !== null && isFinite(r.sigmas));
    const ratios = set.filter(r => r.ratio !== null && isFinite(r.ratio))
      .map(r => r.ratio < 1 ? 1 / r.ratio : r.ratio).sort((a, b) => a - b);
    const share = withSigma.length
      ? 100 * inside.length / withSigma.length : null;
    html.push(`<tr>
      <td>${h} year${h === 1 ? "" : "s"} ahead</td>
      <td class="num">${set.length}</td>
      <td class="num">${new Set(set.map(r => r.slug)).size}</td>
      <td class="num ${quantile(years, 0.5) > 0 ? "pos" : "neg"}">${signed(quantile(years, 0.5))}</td>
      <td class="num">${fmt(quantile(abs, 0.5), 1)}</td>
      <td class="num">±${fmt(quantile(abs, 0.9), 1)} years</td>
      <td class="num">${share === null ? "—" : fmt(share, 0) + "%"}</td>
      <td class="num">${ratios.length ? fmt(quantile(ratios, 0.5), 2) + "×" : "—"}</td>
    </tr>`);
  }
  html.push("</tbody></table>");
  document.getElementById("calibration").innerHTML = html.join("");
}

function byHorizon() {
  const field = state.unit === "years" ? "years" : "sigmas";
  const all = rows().filter(r => r[field] !== null && isFinite(r[field]));
  const node = document.getElementById("byhorizon");
  if (!all.length) { node.innerHTML = '<p class="empty">Nothing selected.</p>'; return; }
  // The quantiles are computed here rather than by a Vega-Lite boxplot mark:
  // that mark needs runtime expression compilation, which some embeddings
  // refuse, and precomputing is in any case the only way to be sure the page
  // and the summary table above it are quoting the same numbers.
  const boxes = [];
  for (const h of DATA.horizons) {
    const set = all.filter(r => r.horizon === h).map(r => r[field])
      .sort((a, b) => a - b);
    if (set.length < 5) continue;
    boxes.push({
      horizon: h, n: set.length,
      p5: quantile(set, 0.05), q1: quantile(set, 0.25),
      median: quantile(set, 0.5), q3: quantile(set, 0.75),
      p95: quantile(set, 0.95),
    });
  }
  const perSeries = [];
  for (const s of visible()) {
    for (const h of DATA.horizons) {
      const set = all.filter(r => r.slug === s.slug && r.horizon === h)
        .map(r => r[field]).sort((a, b) => a - b);
      if (!set.length) continue;
      perSeries.push({horizon: h, series: s.title, slug: s.slug,
                      domain: s.domain, median: quantile(set, 0.5),
                      n: set.length});
    }
  }
  const ds = Array.from(new Set(perSeries.map(v => v.domain)));
  const yTitle = state.unit === "years"
    ? "Realised level arrived this many years early (+) or late (−)"
    : "Standard errors from the fitted line";
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    width: "container",
    height: 340,
    layer: [
      {data: {values: boxes},
       mark: {type: "rule", color: "#2f6cc1", strokeWidth: 1},
       encoding: {
         x: {field: "horizon", type: "ordinal",
             title: "Years ahead the forecast reached"},
         y: {field: "p5", type: "quantitative", title: yTitle,
             scale: {type: "symlog", constant: 5, nice: false}},
         y2: {field: "p95"},
       }},
      {data: {values: boxes},
       mark: {type: "bar", size: 30, fill: "#cfe0f3", stroke: "#2f6cc1",
              strokeWidth: 1},
       encoding: {
         x: {field: "horizon", type: "ordinal"},
         y: {field: "q1", type: "quantitative"},
         y2: {field: "q3"},
         tooltip: [
           {field: "horizon", type: "ordinal", title: "horizon (years)"},
           {field: "n", type: "quantitative", title: "forecasts"},
           {field: "p5", type: "quantitative", format: ".1f", title: "5th pct"},
           {field: "q1", type: "quantitative", format: ".1f", title: "25th pct"},
           {field: "median", type: "quantitative", format: ".1f", title: "median"},
           {field: "q3", type: "quantitative", format: ".1f", title: "75th pct"},
           {field: "p95", type: "quantitative", format: ".1f", title: "95th pct"},
         ],
       }},
      {data: {values: boxes},
       mark: {type: "tick", color: "#1f2328", size: 30, thickness: 2},
       encoding: {x: {field: "horizon", type: "ordinal"},
                  y: {field: "median", type: "quantitative"}}},
      {data: {values: perSeries},
       mark: {type: "point", filled: true, size: 26, opacity: 0.8,
              xOffset: 22},
       encoding: {
         x: {field: "horizon", type: "ordinal"},
         y: {field: "median", type: "quantitative"},
         color: {field: "domain", type: "nominal",
                 scale: {domain: ds, range: ds.map(d => C[d] || "#777")},
                 legend: {orient: "bottom", title: null}},
         tooltip: [
           {field: "series", type: "nominal", title: "series"},
           {field: "horizon", type: "ordinal", title: "horizon (years)"},
           {field: "median", type: "quantitative", format: ".1f",
            title: "median error"},
           {field: "n", type: "quantitative", title: "vintages"},
         ],
       }},
      {data: {values: [{zero: 0}]},
       mark: {type: "rule", color: "#999", strokeDash: [3, 3]},
       encoding: {y: {field: "zero", type: "quantitative"}}},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

function byOrigin() {
  const field = state.unit === "years" ? "years" : "sigmas";
  const values = rows().filter(r => (r.horizon === 5 || r.horizon === 10)
    && r[field] !== null && isFinite(r[field]));
  const node = document.getElementById("byorigin");
  if (!values.length) { node.innerHTML = '<p class="empty">Nothing selected.</p>'; return; }
  const ds = Array.from(new Set(values.map(v => v.domain)));
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    data: {values},
    width: "container",
    height: 230,
    facet: {row: {field: "horizon", type: "ordinal",
                  title: null,
                  header: {labelExpr: "datum.value + '-year horizon'",
                           labelAngle: 0, labelAlign: "left", labelFontWeight: "bold"}}},
    spec: {
      width: "container",
      height: 200,
      layer: [
        {mark: {type: "rule", color: "#999", strokeDash: [3, 3]},
         encoding: {y: {datum: 0}}},
        {mark: {type: "line", strokeWidth: 1.4, opacity: 0.85},
         encoding: {
           x: {field: "origin", type: "quantitative", title: "Year the forecast was made",
               scale: {nice: false, zero: false}, axis: {format: "d"}},
           y: {field: field, type: "quantitative", title: null,
               scale: {type: "symlog", constant: 5, nice: false}},
           color: {field: "domain", type: "nominal",
                   scale: {domain: ds, range: ds.map(d => C[d] || "#777")},
                   legend: {orient: "bottom", title: null}},
           detail: {field: "slug", type: "nominal"},
           tooltip: [
             {field: "series", type: "nominal", title: "series"},
             {field: "origin", type: "quantitative", format: ".1f", title: "made"},
             {field: "target", type: "quantitative", format: ".1f", title: "about"},
             {field: "predicted", type: "quantitative", format: ".4~g", title: "forecast"},
             {field: "actual", type: "quantitative", format: ".4~g", title: "actual"},
             {field: "years", type: "quantitative", format: ".1f", title: "years off"},
           ],
         }},
      ],
    },
    config: {view: {stroke: null}, axis: {labelFontSize: 10, titleFontSize: 11}},
  }, EMBED);
}

function fan() {
  const pick = document.getElementById("fanpick");
  const s = S.find(x => x.slug === pick.value) || visible()[0];
  const node = document.getElementById("fan");
  if (!s) { node.innerHTML = '<p class="empty">Nothing selected.</p>'; return; }
  const horizon = 12;
  const rays = [];
  for (const v of s.vintages || []) {
    const last = s.points[s.points.length - 1].t;
    const stop = Math.min(v.origin + horizon, last + 2);
    for (const t of [v.origin, stop]) {
      const z = v.intercept + v.slope * t;
      const y = s.scale === "log" ? Math.pow(10, z) : z;
      if (isFinite(y) && (s.scale !== "log" || y > 0)) {
        rays.push({origin: v.origin, t, y, n: v.n});
      }
    }
  }
  const actual = s.points.filter(p => p.fitted).map(p => ({t: p.t, y: p.y, label: p.label}));
  document.getElementById("fan-note").textContent =
    `${(s.vintages || []).length} vintages, each fitted on everything known at its `
    + `own date and drawn ${horizon} years forward. ${s.subtitle}`;
  vegaEmbed(node, {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    width: "container",
    height: 400,
    layer: [
      {data: {values: rays},
       mark: {type: "line", strokeWidth: 1, opacity: 0.5},
       encoding: {
         x: {field: "t", type: "quantitative", title: "Year",
             scale: {nice: false, zero: false}, axis: {format: "d"}},
         y: {field: "y", type: "quantitative", title: s.unit,
             scale: {type: s.scale === "log" ? "log" : "linear", zero: false}},
         color: {field: "origin", type: "quantitative",
                 scale: {scheme: "viridis"},
                 legend: {title: "forecast made", orient: "right"}},
         detail: {field: "origin", type: "nominal"},
         tooltip: [{field: "origin", type: "quantitative", format: ".1f",
                    title: "forecast made"},
                   {field: "n", type: "quantitative", title: "points in fit"}],
       }},
      {data: {values: actual},
       mark: {type: "line", color: "#1f2328", strokeWidth: 2.4,
              point: {size: 30, filled: true, color: "#1f2328"}},
       encoding: {
         x: {field: "t", type: "quantitative"},
         y: {field: "y", type: "quantitative"},
         tooltip: [{field: "label", type: "nominal", title: "record"},
                   {field: "y", type: "quantitative", format: ".6~g", title: s.unit},
                   {field: "t", type: "quantitative", format: ".1f", title: "year"}],
       }},
    ],
    resolve: {scale: {color: "independent"}},
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

/* ---- published forecasts ----------------------------------------------- */

function actualAt(topic, t) {
  let standing = null;
  for (const a of topic.actual) {
    if (a.t <= t + 0.001) standing = a; else break;
  }
  return standing;
}

function topicErrors(topic) {
  const out = [];
  for (const f of topic.forecasts) {
    const a = actualAt(topic, f.target);
    if (!a || Math.abs(a.t - f.target) > 0.75) continue;
    // Where only part of the actuals is independent of the forecaster, score
    // only that part. The fan chart below still draws every row; it is the
    // error panel that would otherwise report a number it has not earned.
    if (topic.scoreFrom && f.target < topic.scoreFrom) continue;
    const horizon = f.target - f.vintage;
    if (horizon < 0.5) continue;
    out.push({
      vintage: f.vintage, vintageLabel: f.vintageLabel, target: f.target,
      horizon: Math.round(horizon), scenario: f.scenario,
      forecast: f.value, actual: a.v,
      ratio: f.value ? a.v / f.value : null,
      difference: a.v - f.value,
    });
  }
  return out;
}

function scoreNote(topic) {
  return topic.scoreFrom && topic.scoreFromReason
    ? `<p class="note"><strong>Scored from ${Math.round(topic.scoreFrom)} only.</strong>
       ${esc(topic.scoreFromReason)}</p>` : "";
}

function topics() {
  const host = document.getElementById("topics");
  host.innerHTML = "";
  for (const topic of T) {
    const block = document.createElement("div");
    if (topic.chart === "revision") { revisionTopic(host, topic); continue; }
    if (topic.chart === "milestone") { milestoneTopic(host, topic); continue; }
    const errs = topicErrors(topic);
    const byH = {};
    for (const e of errs) {
      (byH[e.horizon] = byH[e.horizon] || []).push(
        topic.errorMetric === "ratio" ? e.ratio : e.difference);
    }
    const summary = [5, 10, 15, 20].map(h => {
      const set = (byH[h] || []).filter(v => v !== null && isFinite(v))
        .sort((a, b) => a - b);
      if (!set.length) return null;
      const med = quantile(set, 0.5);
      return topic.errorMetric === "ratio"
        ? `at ${h} years the realised value was a median ${fmt(med, 2)}× the projection`
        : `at ${h} years the realised value was a median ${signed(med, 2)} ${topic.unit}`;
    }).filter(Boolean);
    block.innerHTML = `<h3>${esc(topic.title)}</h3>
      <p class="meta note">${esc(topic.subtitle)}</p>
      <div class="fanbox"></div>
      <p class="note">${summary.length ? esc(summary.join("; ")) + "." : ""}
         ${esc(topic.bias || "")}</p>
      ${scoreNote(topic)}
      <div class="errbox"></div>`;
    host.appendChild(block);

    const lines = topic.forecasts.map(f => ({
      t: f.target, y: f.value, vintage: f.vintage,
      key: f.vintageLabel + " · " + f.scenario,
      vintageLabel: f.vintageLabel, scenario: f.scenario,
      url: topic.strings[f.u] || "",
    }));
    vegaEmbed(block.querySelector(".fanbox"), {
      $schema: "https://vega.github.io/schema/vega-lite/v5.json",
      width: "container", height: 330,
      layer: [
        {data: {values: lines},
         mark: {type: "line", strokeWidth: 1.2, opacity: 0.8,
                point: {size: 14, filled: true}},
         encoding: {
           x: {field: "t", type: "quantitative", title: "Year projected",
               scale: {nice: false, zero: false}, axis: {format: "d"}},
           y: {field: "y", type: "quantitative", title: topic.unit,
               scale: {type: topic.scale === "log" ? "log" : "linear", zero: false}},
           color: {field: "vintage", type: "quantitative",
                   scale: {scheme: "plasma"},
                   legend: {title: "edition", orient: "right", format: "d"}},
           detail: {field: "key", type: "nominal"},
           href: {field: "url", type: "nominal"},
           tooltip: [
             {field: "vintageLabel", type: "nominal", title: "edition"},
             {field: "scenario", type: "nominal", title: "scenario"},
             {field: "t", type: "quantitative", format: "d", title: "for"},
             {field: "y", type: "quantitative", format: ".4~g", title: topic.unit},
           ],
         }},
        {data: {values: topic.actual},
         mark: {type: "line", color: "#1f2328", strokeWidth: 2.6},
         encoding: {
           x: {field: "t", type: "quantitative"},
           y: {field: "v", type: "quantitative"},
           tooltip: [{field: "t", type: "quantitative", format: "d", title: "year"},
                     {field: "v", type: "quantitative", format: ".4~g",
                      title: "realised"}],
         }},
      ],
      resolve: {scale: {color: "independent"}},
      config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
    }, EMBED);

    if (errs.length) {
      const field = topic.errorMetric === "ratio" ? "ratio" : "difference";
      vegaEmbed(block.querySelector(".errbox"), {
        $schema: "https://vega.github.io/schema/vega-lite/v5.json",
        data: {values: errs.filter(e => e[field] !== null && isFinite(e[field])
                                        && (field !== "ratio" || e[field] > 0))},
        width: "container", height: 200,
        layer: [
          {mark: {type: "rule", color: "#999", strokeDash: [3, 3]},
           encoding: {y: {datum: topic.errorMetric === "ratio" ? 1 : 0}}},
          {mark: {type: "point", filled: true, size: 34, opacity: 0.75},
           encoding: {
             x: {field: "horizon", type: "quantitative",
                 title: "Years ahead the projection reached",
                 scale: {nice: false, zero: false}},
             y: {field: field, type: "quantitative",
                 title: topic.errorMetric === "ratio"
                   ? "realised ÷ projected" : "realised − projected (" + topic.unit + ")",
                 scale: topic.errorMetric === "ratio"
                   ? {type: "log", nice: false} : {zero: false}},
             color: {field: "vintage", type: "quantitative",
                     scale: {scheme: "plasma"}, legend: null},
             tooltip: [
               {field: "vintageLabel", type: "nominal", title: "edition"},
               {field: "target", type: "quantitative", format: "d", title: "for"},
               {field: "forecast", type: "quantitative", format: ".4~g", title: "projected"},
               {field: "actual", type: "quantitative", format: ".4~g", title: "realised"},
             ],
           }},
        ],
        config: {view: {stroke: null}, axis: {labelFontSize: 10, titleFontSize: 10}},
      }, EMBED);
    } else {
      block.querySelector(".errbox").innerHTML =
        '<p class="empty">No projection in this topic has a realised target yet.</p>';
    }
  }
}

/* A forecast whose answer is a date, revised again and again and never yet
   resolved, is not a projection path and is not drawn as one: it is read
   against the date it was made, with the diagonal marking the moment a
   forecast would be saying "now". */
function revisionTopic(host, topic) {
  const block = document.createElement("div");
  block.innerHTML = `<h3>${esc(topic.title)}</h3>
    <p class="meta note">${esc(topic.subtitle)}</p>
    <div class="revbox"></div>
    <p class="note">${esc(topic.bias || "")} ${esc(topic.chartReason || "")}</p>`;
  host.appendChild(block);
  const values = topic.forecasts.map(f => ({
    vintage: f.vintage, predicted: f.value, scenario: f.scenario,
    lead: f.value - f.vintage,
  }));
  const lo = Math.min.apply(null, values.map(v => v.vintage));
  const hi = Math.max.apply(null, values.map(v => v.vintage));
  vegaEmbed(block.querySelector(".revbox"), {
    $schema: "https://vega.github.io/schema/vega-lite/v5.json",
    width: "container", height: 340,
    layer: [
      {data: {values: [{a: lo, b: lo}, {a: hi, b: hi}]},
       mark: {type: "line", color: "#999", strokeDash: [4, 4]},
       encoding: {x: {field: "a", type: "quantitative"},
                  y: {field: "b", type: "quantitative"}}},
      {data: {values},
       mark: {type: "line", strokeWidth: 2, interpolate: "step-after"},
       encoding: {
         x: {field: "vintage", type: "quantitative",
             title: "Date the forecast was made",
             scale: {nice: false, zero: false}, axis: {format: "d"}},
         y: {field: "predicted", type: "quantitative",
             title: "Forecast arrival date", scale: {zero: false, nice: true}},
         color: {field: "scenario", type: "nominal",
                 legend: {orient: "bottom", title: null, labelLimit: 260}},
         tooltip: [
           {field: "scenario", type: "nominal", title: "question"},
           {field: "vintage", type: "quantitative", format: ".2f", title: "asked"},
           {field: "predicted", type: "quantitative", format: ".2f", title: "answer"},
           {field: "lead", type: "quantitative", format: ".1f",
            title: "years out"},
         ],
       }},
    ],
    config: {view: {stroke: null}, axis: {labelFontSize: 11, titleFontSize: 11}},
  }, EMBED);
}

/* Milestone surveys answer with a year and resolve with a year. Only three of
   the thirty-two have a dated public result that can be cited without a
   judgment call, so the topic is shown as the table it is. */
function milestoneTopic(host, topic) {
  const tag = text => {
    const m = /\[([^\]]+)\]/.exec(text || "");
    return m ? m[1] : null;
  };
  const resolved = {};
  for (const a of topic.actual) {
    const key = tag(topic.strings[a.n]);
    if (key) resolved[key] = a;
  }
  const rows = topic.forecasts.map(f => {
    const note = topic.strings[f.n] || "";
    const key = tag(note);
    const hit = key ? resolved[key] : null;
    const task = (/Task\s+"?\[?[^\]]*\]?"?:?\s*(.*)$/.exec(note) || [])[1] || note;
    return {
      key, task: task.slice(0, 120), forecaster: f.forecaster,
      predicted: f.value, actual: hit ? hit.v : null,
      error: hit ? hit.v - f.value : null,
      url: topic.strings[hit ? hit.u : f.u] || "",
    };
  });
  rows.sort((a, b) => (a.actual === null) - (b.actual === null)
                      || (a.error || 0) - (b.error || 0));
  const done = rows.filter(r => r.actual !== null);
  const block = document.createElement("div");
  block.innerHTML = `<h3>${esc(topic.title)}</h3>
    <p class="meta note">${esc(topic.subtitle)}</p>
    <p class="note">${esc(topic.bias || "")} ${esc(topic.chartReason || "")}</p>
    <table><thead><tr><th>Milestone</th><th>Asked</th><th>Median year</th>
      <th>Happened</th><th>Years early</th></tr></thead><tbody>${
      rows.map(r => `<tr>
        <td>${r.url ? `<a href="${esc(r.url)}">${esc(r.task)}</a>` : esc(r.task)}</td>
        <td class="num">${esc(r.forecaster.slice(0, 36))}</td>
        <td class="num">${fmt(r.predicted, 0)}</td>
        <td class="num">${r.actual === null ? "not yet resolved here" : fmt(r.actual, 1)}</td>
        <td class="num ${r.error < 0 ? "pos" : r.error > 0 ? "neg" : ""}">${
          r.error === null ? "—" : signed(-r.error, 1)}</td>
      </tr>`).join("")}</tbody></table>
    <p class="note">${done.length} of ${rows.length} rows carry a dated outcome.
      A positive "years early" means the capability arrived before the surveyed
      median year.</p>`;
  host.appendChild(block);
}

function caveats() {
  document.getElementById("caveats").innerHTML = T.map(topic => {
    const items = (topic.caveats || []).map(c => `<li>${esc(c)}</li>`).join("");
    const links = (topic.upstream || []).map(u =>
      `<a href="${esc(u)}">${esc(u.replace(/^https?:\/\//, "").slice(0, 80))}</a>`)
      .join("<br>");
    return `<h3>${esc(topic.title)}</h3>
      <p class="note">${esc(topic.bias)}</p>
      <ul class="note">${items}</ul>
      <p class="note">${links}</p>`;
  }).join("") || '<p class="note">No published-forecast topics are vendored yet.</p>';
}

function fanPicker() {
  const pick = document.getElementById("fanpick");
  const want = pick.value;
  const list = visible();
  pick.innerHTML = list.map(s =>
    `<option value="${esc(s.slug)}">${esc(s.title)}</option>`).join("");
  if (list.some(s => s.slug === want)) pick.value = want;
  else if (list.length) {
    const preferred = list.find(s => s.slug === "compute-genome-cost") || list[0];
    pick.value = preferred.slug;
  }
}

function render() {
  const all = rows();
  document.getElementById("controls-note").textContent =
    `${all.length} backtested forecasts across ${visible().length} series.`;
  calibration();
  byHorizon();
  byOrigin();
  fanPicker();
  fan();
}

controls();
document.getElementById("fanpick").addEventListener("change", fan);
caveats();
topics();
render();
"""
