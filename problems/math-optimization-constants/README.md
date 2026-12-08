# Optimization constants in mathematics

- **Domain:** mathematics
- **Role:** discovery series
- **Metric:** record steps per year: listed upper or lower bounds that improve on the bound above them, across 135 constant pages, dated by the year in each row's citation and split by AI credit
- **Coverage:** 1873–2026, annual by citation year, monthly within 2026 by upstream merge date; upstream read at its last commit on or before 2026-12-07
- **Data:** [`optimization-constants-bounds.csv`](optimization-constants-bounds.csv) (every listed bound), [`optimization-constants-by-year.csv`](optimization-constants-by-year.csv) (annual rollup), [`optimization-constants-ai-review.csv`](optimization-constants-ai-review.csv) (hand review of rows that name an AI system)
- **Upstream:** <https://github.com/teorth/optimizationproblems> (rendered pages at <https://teorth.github.io/optimizationproblems/>)
- **Verdict:** accelerating — 452 record steps cited 2026 through 2026-12-07 against 38 in 2025 and a 13.4/year mean over 2000–2024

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

- **rows:** 1319 listed bounds on 135 constant pages: 270 initial, 850 numerically checked record steps, 128 record steps taken on table order, 71 listed bounds that do not improve on the one above
- **steps:** 978 record steps, 966 with a citation year, the earliest cited 1873
- **recent years:** 2020: 13 · 2021: 13 · 2022: 26 · 2023: 24 · 2024: 41 · 2025: 38 · 2026: 452 (to 2026-12-07)
- **constants moved:** 2024: 30 · 2025: 25 · 2026: 108
- **2026 by merge month:** Jan: 1 · Feb: 6 · Mar: 4 · Apr: 8 · May: 17 · Jun: 10 · Jul: 11 · Aug: 8 · Sep: 16 · Oct: 67 · Nov: 200 · Dec: 104
- **ai-credited:** 116 record steps: 1 in 2023, 10 in 2025, 104 in 2026, 1 without a citation year
- **step size:** median relative improvement 0.041 over 2000–2024 (272 steps), 0.00825 in 2025 (32), 0.00149 in 2026 (395); below $10^{-4}$: 5%, 16%, 32%
- **seeding:** 105 of 135 pages first appeared in January or February 2026
- **unverified:** 267 of the 452 record steps cited 2026 carry the upstream asterisk

![Relative improvement of each numerically checked record step, by citation year, on a log scale.](gains-math-optimization-constants.png)

Each constant's own record, for the 30 with the most record steps: the
best upper and lower bound known by each date, with the gap between them
shaded. Some held one bound for decades before moving in 2026 (1a, 1d, 3a,
22b); others moved steadily for decades (15a, 19a, 46a).

![The best known upper and lower bound over time, gap shaded, for the 30 constants with the most record steps, one panel per constant, with 2026 widened to a quarter of each panel.](timelines-math-optimization-constants.png)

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
- **the frame is not fixed.** Pages are added over time (135 with bounds at this read);
  each new page brings its own history, and the constants chosen are those
  with an active literature at the time of the choice.
- **steps differ in size by orders of magnitude.** A step on the
  autocorrelation constant 1a can move the eleventh decimal; the step-size
  fact and the second figure report this, the count does not weight it.
- **citation year is not discovery year.** It is the year in the key or
  reference, which can be a preprint, a publication or a forum post. A
  survey cited for a run of older bounds dates them all to the survey: most
  of Linnik's constant 65a is cited to a 2011 survey, listed around a 2024
  bound, so citation order and table order disagree there. The timelines
  figure draws the best bound known by each date, so a listed bound that is
  weaker than one already dated earlier does not appear as a step.
- **table order is trusted for symbolic rows.** The 128 `assumed` steps rest
  on the upstream listing bounds in order of improvement.
- **AI credit is what the upstream text states.** A row whose comment and
  reference entry do not name AI is counted as human or uncredited even if
  AI was used; `AI_TERMS` is a fixed list.
- **the upstream asterisk is not applied.** Rows marked as minimally
  verified are counted; the unverified fact gives their number for 2026,
  most of them self-archived certificates awaiting an independent replay.
- **12 record steps have no citation year** and appear in no annual count.

## AI attribution

116 record steps are AI-credited in the review file as of the 2026-12-07
read, on 50 constant pages. The review credits a step when its row or reference
states that an AI system produced or helped produce the bound: authorship
lines such as "with Claude" or "with AI assistance", "found by AI agents",
OpenAI Math Release preprints, AlphaEvolve and its successors. The phrase each
credit rests on is the `basis` column of
[`optimization-constants-ai-review.csv`](optimization-constants-ai-review.csv).
18 rows that name AI are reviewed as not credited: AI appears there
only as a referee or replayer, as a repository name (the AlphaEvolve problem
repository, `open-math-agents`), as the formalizer alone, or in a human
improvement on an AlphaEvolve bound. Per constant:

- **1a:** 10 AI-credited record steps, 2025–2026 — An autocorrelation constant related to Sidon sets
- **1b:** 8 AI-credited record steps, 2025–2026 — Erdős minimum overlap constant
- **1c:** 3 AI-credited record steps, 2026 — Barnard–Steinerberger autocorrelation constant
- **1d:** 10 AI-credited record steps, 2026 — The signed third autocorrelation constant
- **3a:** 3 AI-credited record steps, 2025–2026 — The Gyarmati-Hennecart-Ruzsa sum-difference constant
- **3b:** 2 AI-credited record steps, 2025–2026 — Kakeya-type sum-difference constant
- **3d:** 1 AI-credited record step, 2026 — Single-set sum-difference exponent
- **3e:** 1 AI-credited record step, 2026 — Unnormalized single-set sum-difference exponent
- **4a:** 4 AI-credited record steps, 2023–2026 — The cap set constant
- **4b:** 6 AI-credited record steps, 2026 — Furstenberg–Sárközy exponent for square-difference-free sets
- **4c:** 1 AI-credited record step, 2026 — Behrend constant for three-term progression-free sets
- **5a:** 1 AI-credited record step, 2025 — A Sidon set constant
- **5b:** 1 AI-credited record step, 2026 — Sidon set density inside (4,5) sets
- **7a:** 1 AI-credited record step, 2026 — The irrationality measure of $\pi$
- **15a:** 3 AI-credited record steps, 2026 — Matrix multiplication exponent
- **15b:** 1 AI-credited record step, 2026 — Dual matrix multiplication exponent
- **16a:** 1 AI-credited record step, 2026 — Brezis–Gallouet–Wainger remainder constant on the 2D torus
- **21a:** 1 AI-credited record step, 2026 — de Bruijn–Newman constant
- **22a:** 1 AI-credited record step, 2026 — Tight knot constant
- **22b:** 4 AI-credited record steps, 2026 — Tight alternating knot constant
- **25a:** 1 AI-credited record step, 2026 — Mahler volume product constant
- **27a:** 1 AI-credited record step, 2026 — Chromatic number of the plane
- **30a:** 1 AI-credited record step, 2026 — Stanley–Wilf limit for the permutation pattern 1324
- **31a:** 1 AI-credited record step, 2026 — Chvátal–Sankoff constant for a binary alphabet
- **34a:** 1 AI-credited record step, 2026 — Falconer distance problem in $\mathbf{R}^2$
- **42a:** 2 AI-credited record steps, 2026 — Turan's pure power sum constant
- **44a:** 2 AI-credited record steps, 2026 — Maximal number of relevant variables in degree-$d$ Boolean functions
- **47a:** 2 AI-credited record steps, 2026 — Centered Hardy–Littlewood maximal constant in dimension $2$
- **49a:** 9 AI-credited record steps, 2026 — Erdős–Szemerédi $3$-sunflower-free capacity
- **54a:** 1 AI-credited record step, 2026 — Beurling–Ahlfors transform constant
- **55a:** 1 AI-credited record step, 2026 — The coefficient of the acyclic chromatic index
- **57c:** 1 AI-credited record step, 2026 — Univalent Bloch constant
- **67a:** 1 AI-credited record step, 2026 — Brennan's conjecture exponent
- **68a:** 1 AI-credited record step, 2026 — Korenblum's constant
- **70a:** 1 AI-credited record step, 2026 — Reverse Brunn-Minkowski constant
- **74a:** 1 AI-credited record step, 2026 — 10-point multi-point Seshadri constant on $\mathbb{P}^2$
- **75a:** 1 AI-credited record step, 2026 — Metric TSP subtour-LP integrality-gap constant
- **82a:** 1 AI-credited record step, 2026 — Essential minimum of the Zhang-Zagier height
- **84a:** 5 AI-credited record steps, 2026 — Erdős unit distance exponent
- **84b:** 1 AI-credited record step, 2026 — Sum-product exponent for the reals
- **85a:** 1 AI-credited record step, 2026 — Exponent for commutators close to the identity
- **86a:** 1 AI-credited record step, 2026 — Schur–Siegel–Smyth trace constant
- **88a:** 2 AI-credited record steps, 2026 — Bounded prime gap constant
- **89a:** 3 AI-credited record steps, 2026 — Ramsey multiplicity constant of $K\_4$
- **89b:** 3 AI-credited record steps, 2026 — Ramsey multiplicity constant of $K\_5$
- **89c:** 1 AI-credited record step, 2026 — Ramsey multiplicity constant of $K\_6$
- **91a:** 1 AI-credited record step, 2026 — Average edit distance between two random binary strings
- **95a:** 1 AI-credited record step, 2025 — Schrijver–Seymour–Winkler ring loading constant
- **97a:** 4 AI-credited record steps, 2026 — Reciprocal Fourier extremal constant at $A=4$
- **98a:** 1 AI-credited record step, 2026 — Asymptotic lower density in the no-three-in-line problem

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
