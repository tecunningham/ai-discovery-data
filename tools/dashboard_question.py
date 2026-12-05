"""The opening the two forecast-accuracy pages share.

docs/forecast-skill.html and docs/forecast-2026.html are two halves of one
research question, so both open with the same three sections in the same
order: the question, how it is measured, and the main findings. The text lives
here once so the two pages cannot drift apart. Each page then adds its own
findings in detail, its charts, and its method.

The headline figures in FINDINGS are what the two pages computed, in their
default view, on the date in READ_ON. Each page prints a by-domain table under
them that is recomputed from the data in the browser; if the two ever
disagree, the table is right and this text is stale.
"""

from __future__ import annotations

READ_ON = "5 December 2026"

PAGES = {
    "long-run": ("forecast-skill.html", "The long run"),
    "2026": ("forecast-2026.html", "2026"),
}


def _link(page: str, current: str) -> str:
    href, text = PAGES[page]
    if page == current:
        return f"<strong>{text}</strong> (this page)"
    return f'<a href="{href}" target="_self"><strong>{text}</strong></a>'


def kicker(current: str) -> str:
    part = {"long-run": "Part 1 of 2 · the long run",
            "2026": "Part 2 of 2 · the bend in 2026"}[current]
    return f'<p class="kicker">Forecast accuracy · {part}</p>'


def opening(current: str) -> str:
    """The question, the operationalisation and the headline findings."""
    return f"""
<h2 id="question">The question</h2>
<p class="question">How has forecast accuracy improved over time, across every
domain that publishes scores for its own forecasts — and is there a bend in
that curve in 2026?</p>
<p>The two halves are answered on two pages built the same way.
{_link("long-run", current)} takes one number a year per series, as far back
as each source goes, and asks how fast error has fallen.
{_link("2026", current)} takes the series published every month, quarter or
week, and asks whether this year is off the path the earlier years set.</p>
<p><strong>The prediction being tested.</strong> As AI systems are put to
work on forecasting, the next twelve months will bring a decade's progress:
forecast error will fall ten times as fast as it has historically, for weather,
health risk calculators (heart attack, cancer), economic forecasts (GDP,
inflation), corporate earnings, sport and voting. Asset prices are left off
the list as a harder case. Made in December 2026; what it commits to is set
out <a href="#prediction">domain by domain</a> below the findings.</p>

<h2 id="measured">How it is measured</h2>
<ul>
<li><strong>The unit is a series:</strong> one forecaster's published error,
at one fixed lead time, on one fixed kind of event, scored after the outcome
is known — the National Hurricane Center's 48-hour track error, professional
forecasters' miss on next year's GDP growth, bookmakers' closing odds scored
against football results. Lower is better throughout. There are __N_ANNUAL__
annual series and __N_HF__ sub-annual ones, covering weather, energy,
macroeconomics, finance, elections, sport, epidemics, mortality and
population, clinical risk prediction, and judgmental forecasting by people,
markets and language models.</li>
<li><strong>Improvement over time</strong> is the slope of a straight line
through the logarithm of each annual series: a percentage change in error per
year, with a standard error.</li>
<li><strong>A bend in 2026</strong> is the gap between a series' average error
in 2026 and what the same months, quarters or weeks of earlier years lead you
to expect — their average, or their trend extended one more year — counted in
standard errors built from how much those earlier years differ from one
another.</li>
<li><strong>The forecaster, not the world.</strong> Error is skill times how
predictable the world happened to be. Wherever a source allows, the series is
the forecaster's error divided by a fixed naive rule's on the same events, or
is scored across a cross-section — countries, age groups — so that a shock
everyone shared cancels. A fixed formula scored on its own (an Elo rating,
persistence) cannot improve, so those are kept as controls and are off by
default.</li>
</ul>
<p class="note">The full procedure is under <a href="#method">Method</a>, and
its limits under <a href="#limits">What this cannot tell you</a>.</p>

<h2 id="findings">Main findings</h2>
<ol>
<li><strong>Over decades, steady improvement is the exception, and the
exception is weather.</strong> All twelve long weather series improve, at a
median of 2% a year; the hurricane centre's 48-hour track error has fallen
3.4% a year for fifty-six years. Polls, macroeconomic forecasts, bookmakers'
odds and population projections are about as wrong as they were decades ago.
Across all 80 series long enough to fit, the median improves by 0.8% a year;
28 improve by more than two standard errors and 5 get worse.</li>
<li><strong>There is no general bend in 2026.</strong> Of 121 sub-annual
series with enough history to say, the median is 4% below the average of its
earlier years and 0.2% above its own earlier trend — a year like the ones
before it. Seventeen series sit more than two standard errors from their
earlier average, where chance alone would put about six, but they are few
things counted many times: nine are two weather centres (one is the step
below; the other is ECMWF continuing a trend it was already on) and six are
electricity-demand series that moved in both directions.</li>
<li><strong>Two things did move in 2026, and both are where a machine-learned
system arrived.</strong> The five-day error of Canada's global weather model
stepped down by about a quarter the month after a hybrid of its physics model
and a machine-learned one went into operations, taking it from 30–40% behind
ECMWF to level. And on the benchmark that scores both on the same questions,
the best language model went from an error about 1.2 times expert human
forecasters' in early 2026 to about 0.93 by the end of it — with cautions
about how that benchmark is built that matter as much as the number.</li>
</ol>
<p class="note">Read on {READ_ON}, in each page's default view. The table
below is recomputed from the data and follows the settings in the control
bar.</p>
"""


def prediction() -> str:
    """What the prediction commits to in each domain it names.

    A dated reading like the findings: the two "decade" columns are computed
    from the long-run page's series in their default view on READ_ON (the
    fitted rate compounded over ten years, and a line fitted to 2015-25
    alone), and the last column is the 2026 page's reading on the same date.
    """
    return f"""
<h2 id="prediction">The prediction, domain by domain</h2>
<p>The prediction is a decade's progress in the twelve months from December
2026. Nothing on these pages tests it yet; this is what it commits to in each
domain it names, and where each stood going in. A decade's progress is ten
years at the series' long-run rate, or, where the last decade is smooth enough
to read, the fall over 2015–25 itself. <strong>It has already happened once:
in 2026 Canada's global weather model gained more than the typical weather
forecast gains in a decade.</strong></p>
<table class="compact scoreboard">
<thead><tr><th>Predicted to plunge</th>
<th>A decade at the long-run rate</th>
<th>The last decade itself, 2015–25</th>
<th>So by December 2027</th>
<th>Going in: what 2026 showed</th></tr></thead>
<tbody>
<tr><td><strong>Weather</strong></td><td class="num">−19%</td>
<td>−15%. Smooth at ECMWF, whose error fell 18% at five days and 24% at
three.</td>
<td>Error down 15–25%</td>
<td>The median of 42 series is on its earlier trend (−0.4%). Canada's global
model fell about a quarter in one step, the month after a machine-learned
hybrid went into operations.</td></tr>
<tr><td><strong>Health risk calculators</strong></td><td class="num">−6%</td>
<td>Not smooth: three series run through it, with a median fall of 21% on a
fit that explains almost nothing.</td>
<td>Error down about 6%</td>
<td>No calculator has a dated 2026 score against its predecessor. England's
monthly hospital-mortality models rank deaths as well as in 2025, to within
0.002. The best language-model encoder on a shared benchmark of health records
is behind boosted trees (0.203 against 0.176).</td></tr>
<tr><td><strong>Economic forecasts</strong></td><td class="num">−5%</td>
<td>Not smooth: a line through it ends 42% <em>higher</em> than it starts,
because of 2020–22.</td>
<td>Error down about 5%</td>
<td>Professional forecasters' errors for US output, unemployment and inflation
are inside their usual range on three quarters of data.</td></tr>
<tr><td><strong>Earnings</strong></td><td class="num">no long series</td>
<td>The series here begins in 2022.</td>
<td>Not yet a number</td>
<td>Analysts' error on S&amp;P&nbsp;500 earnings, as a share of a
same-as-last-year rule's: 0.48, 0.45 and 0.09 in the first three quarters,
against a 2022–25 median of 0.40.</td></tr>
<tr><td><strong>Sport</strong></td><td class="num">+1%</td>
<td>+2%. Bookmakers' odds made no progress in the decade.</td>
<td>Nothing to multiply</td>
<td>Closing odds on European football score 0.972 of a frozen Elo rating's
error, against 0.967 before.</td></tr>
<tr><td><strong>Voting</strong></td><td class="num">−12%</td>
<td>Not smooth: two series run through it, both worse at the end.</td>
<td>Error down about 12%</td>
<td>In the November midterms the House generic-ballot polling average missed
by about 5 points, against a long-run 3.</td></tr>
<tr><td>Not on the list: general forecasting questions</td>
<td class="num">no long series</td><td>—</td><td>—</td>
<td>The best language model went from 1.2 times expert human forecasters'
error to about 0.93 within the year.</td></tr>
</tbody></table>
<p class="note">Each figure is the median over the long-run page's series in
that domain; negative is improvement. Read on {READ_ON}. Two things to hold in
mind when the year is up. Ten times a rate near zero is still small: outside
weather a decade's progress is a fall of 5–12%, and in sport there has been
none to multiply. And one year is one observation a series, so a fall that
size will be inside the noise of most single series and has to be read across
a domain; only a step as large as Canada's shows on its own.</p>
"""
