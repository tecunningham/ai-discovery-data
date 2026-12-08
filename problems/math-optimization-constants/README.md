# Optimization constants in mathematics

- **Domain:** mathematics
- **Role:** discovery series
- **Metric:** record steps per year: listed upper or lower bounds that improve on the bound above them, across 115 constant pages, dated by the year in each row's citation and split by AI credit
- **Coverage:** 1873–2026, annual by citation year, monthly within 2026 by upstream merge date; upstream read at its last commit on or before 2026-09-28
- **Data:** [`optimization-constants-bounds.csv`](optimization-constants-bounds.csv) (every listed bound), [`optimization-constants-by-year.csv`](optimization-constants-by-year.csv) (annual rollup), [`optimization-constants-ai-review.csv`](optimization-constants-ai-review.csv) (hand review of rows that name an AI system)
- **Upstream:** <https://github.com/teorth/optimizationproblems> (rendered pages at <https://teorth.github.io/optimizationproblems/>)
- **Verdict:** accelerating — 88 record steps cited 2026 through 2026-09-28 against 33 in 2025 and a 11.4/year mean over 2000–2024

![Record steps per citation year across the optimization-constants repository, AI-credited steps in red.](discovery-math-optimization-constants.png)

## Definition

The optimization-constants repository, created on 2026-01-22 and maintained
by Damek Davis, Paata Ivanisvili and Terence Tao, keeps one page per constant
$C$ arising from a variational problem or the best constant in an
inequality, each with a "Known upper bounds" and a "Known lower bounds"
table listing successive bounds with their references
[@tao2026optimization; @tao2026crowdsourced]. Pages carry letter suffixes
within a family (1a, 1b, …).

A record step is a row of one of those tables, other than the first, that
improves on the rows above it. Rows are classified against the best numeric
value above them in the same table, where smaller is better for an upper
bound and larger for a lower bound:

- `initial`: the first row of a table, the starting bound; not a step.
- `yes`: a strict numeric improvement, or a strict inequality ("$> 1$")
  following an equal value.
- `assumed`: either this row or every row above it is symbolic (an
  asymptotic rate, a closed form with no decimal); the upstream's own table
  order is taken as the order of improvement.
- `no`: a parsed value that does not improve on the best above it.

Record steps are the `yes` and `assumed` rows. Each is dated by the
four-digit year in its citation key or reference cell, else in the page's
reference entry, else a two-digit key suffix (Zha95 → 1995). The day a row
first appeared on the upstream's main branch is kept as `added_date`.

An AI-credited step is a record step whose row comment or reference entry
names an AI system or AI assistance and whose hand review in
`optimization-constants-ai-review.csv` sets `ai_credit` to yes.

## Facts

- **rows:** 788 listed bounds on 115 constant pages: 230 initial, 465
  numerically checked record steps, 65 record steps taken on table order, 28
  listed bounds that do not improve on the one above
- **steps:** 530 record steps, 521 with a citation year, the earliest cited
  1873
- **recent years:** 2020: 12 · 2021: 11 · 2022: 21 · 2023: 21 · 2024: 28 ·
  2025: 33 · 2026: 88 (to 2026-09-28)
- **constants moved:** 2024: 24 · 2025: 21 · 2026: 40
- **2026 by merge month:** Jan: 1 · Feb: 7 · Mar: 6 · Apr: 9 · May: 18 ·
  Jun: 10 · Jul: 11 · Aug: 8 · Sep: 18
- **ai-credited:** 29 record steps: 1 in 2023, 9 in 2025, 19 in 2026
- **step size:** median relative improvement 0.0388 over 2000–2024 (233
  steps), 0.0056 in 2025 (27), 0.00436 in 2026 (79); below $10^{-4}$: 5%,
  19%, 20%
- **seeding:** 103 of 115 pages first appeared in January or February 2026
- **unverified:** 8 of the 88 record steps cited 2026 carry the upstream
  asterisk

![Relative improvement of each numerically checked record step, by citation year, on a log scale.](gains-math-optimization-constants.png)

The collection-wide [cumulative index](../../CUMULATIVE.md) redraws this
series as cumulative record steps to date:

![Cumulative record steps to date.](cumulative-math-optimization-constants.png)

## Method

[`fetch.py`](fetch.py) keeps a bare clone of the upstream under `.cache/`,
selects the last first-parent commit on `main` on or before `AS_OF_DATE`,
and reads every `constants/*.md` page at that commit. It splits each table
row on unescaped pipes and parses the bound cell to a number: the figure
after `\approx` or `=` where present, scientific notation, plain fractions
and decimals; anything else is symbolic. `added_date` comes from the
first-parent history with merge diffs taken against the first parent, so a
pull request is dated by its merge; rows are matched across history by bound
and reference only, because the upstream renamed pages early on
(`constants/1.md` became `1a.md`).

The AI text match uses the list `AI_TERMS` in `fetch.py`. Every matching row
needs a line in `optimization-constants-ai-review.csv`, keyed by constant,
side, reference and bound, whose `basis` phrase must occur in that row's
text at fetch time; an unreviewed match or a vanished basis phrase makes the
fetch exit with the repository's needs-a-person status.
`optimization-constants-by-year.csv` is the rollup of record steps by
citation year, with the count of distinct constants moved.
[`check.py`](check.py) recomputes every fact line, checks the rollup against
the ledger, and checks the review file against the rows that name AI.

[`figure.py`](figure.py) draws three figures. The first stacks record steps
per citation year from 1990, AI-credited on top, with the final bar
outlined as a part year. The second plots each `yes` step's relative
improvement over the bound above it, on a log scale, at its citation year.
The third is the running total of dated record steps.

## Limitations

- **the repository is a 2026 venue.** It accepts certificates and preprints
  through pull requests, so a 2026 bound can be listed without a journal
  paper; earlier bounds entered only if someone transcribed them from the
  literature in 2026.
- **the frame is not fixed.** Pages are added over time (115 at this read);
  each new page brings its own history, and the constants chosen are those
  with an active literature at the time of the choice.
- **steps differ in size by orders of magnitude.** A step on the
  autocorrelation constant 1a can move the eleventh decimal; the step-size
  fact and the second figure report this, the count does not weight it.
- **citation year is not discovery year.** It is the year in the key or
  reference, which can be a preprint, a publication or a forum post.
- **table order is trusted for symbolic rows.** The 65 `assumed` steps rest
  on the upstream listing bounds in order of improvement.
- **AI credit is what the upstream text states.** A row whose comment and
  reference entry do not name AI is counted as human or uncredited even if
  AI was used; `AI_TERMS` is a fixed list.
- **the upstream asterisk is not applied.** Rows marked as minimally
  verified are counted; the unverified fact gives their number for 2026.
- **9 record steps have no citation year** and appear in no annual count.

## AI attribution

29 record steps are AI-credited in the review file as of the 2026-09-28
read. Per constant, with the review's basis phrase from the upstream row or
reference:

- **15a:** 1 AI-credited record step, 2026 — matrix multiplication
  exponent; "Improving the matrix multiplication exponent with modern
  optimization and AlphaEvolve"
- **1a:** 5 AI-credited record steps, 2025–2026 — Sidon autocorrelation
  constant; AlphaEvolve, ThetaEvolve, TTT-Discover, TogetherAI
- **1b:** 4 AI-credited record steps, 2025–2026 — Erdős minimum overlap
  constant; AlphaEvolve, TTT-Discover, TogetherAI, SimpleTES
- **31a:** 1 AI-credited record step, 2026 — Chvátal–Sankoff constant; "AI
  and computer assisted (unverified)"
- **3a:** 2 AI-credited record steps, 2025 — Gyarmati–Hennecart–Ruzsa
  sum-difference constant; AlphaEvolve
- **3b:** 1 AI-credited record step, 2025 — Kakeya-type sum-difference
  constant; "Improved [L2015] in the eighth decimal place (AlphaEvolve)"
- **3d:** 1 AI-credited record step, 2026 — single-set sum-difference
  exponent; "developed with the assistance of Hyra, an AI research agent"
- **4a:** 2 AI-credited record steps, 2023–2025 — cap set constant;
  FunSearch and X-evolve
- **4b:** 3 AI-credited record steps, 2026 — Furstenberg–Sárközy exponent;
  "AI-generated with a human managing the workflow", "written by
  GPT-6-Astra under the author's supervision", "The repository discloses
  substantial AI assistance"
- **5a:** 1 AI-credited record step, 2025 — Sidon set constant; AlphaEvolve
- **84a:** 4 AI-credited record steps, 2026 — Erdős unit distance exponent;
  an OpenAI model's construction, then three refinements using ChatGPT 5.5
  Pro
- **84b:** 1 AI-credited record step, 2026 — sum-product exponent for the
  reals; "a ChatGPT 5.5 long-thinking optimization"
- **85a:** 1 AI-credited record step, 2026 — commutators close to the
  identity; "produced autonomously by GPT-5.6 Sol High"
- **88a:** 2 AI-credited record steps, 2026 — bounded prime gaps; "proof
  discovered with GPT-5.6 Sol" and an OpenAI preprint

Two rows that name AlphaEvolve are reviewed as not AI-credited: the 3a
lower bounds of Gerbicz and of Zheng, whose reference titles describe
human improvements on the AlphaEvolve bound.

> "An OpenAI internal reasoning model produced a (one-shot) construction
> giving $u(n) \gg n^{1+\varepsilon}$ for some $\varepsilon > 0$ and
> infinitely many $n$, disproving Erdős' conjecture."
> — constant page 84a, github.com/teorth/optimizationproblems, read 2026-12-07 [@tao2026optimization]

The upstream qualifies every listed bound:

> "while submissions to this site are reviewed to meet minimal standards of
> plausibility and replicability, they are not certified by this site for
> correctness"
> — repository README, github.com/teorth/optimizationproblems, read 2026-12-07 [@tao2026optimization]

## Sources

- [@tao2026optimization] — the repository: every listed bound, its
  reference, its comment, its asterisk status, the page titles, and the
  merge history behind `added_date`.
- [@tao2026crowdsourced] — the blog post of 2026-01-22 introducing the
  repository, the source of its creation date.
- [@georgiev2025mathexploration] — the AlphaEvolve problem paper, the
  reference behind several 2025 AI-credited steps (cited upstream as
  GGSWT2025).
- Sibling series: [the AlphaEvolve record sequences](../math-alphaevolve-records/README.md)
  and [sums and autoconvolution](../math-sums-autoconvolution/README.md)
  hand-transcribe record ladders for some of the same constants (1a, 1b,
  3a); [ANTEDB](../math-antedb/README.md) is the analytic-number-theory
  exponent database from the same lead maintainer.
