# Erdős problems catalogue

- **Domain:** mathematics
- **Role:** discovery series
- **Metric:** problems catalogued, statuses marked solved, and statements formalized in Lean, at monthly site snapshots; plus an imputed solution year per solved problem
- **Coverage:** seventeen monthly snapshots, 2025-08-31 to 2026-12-05; imputed solution years 1940–2026
- **Data:** [`erdos-database-history.csv`](erdos-database-history.csv), [`erdos-solution-years.csv`](erdos-solution-years.csv), [`erdos-solution-year-overrides.csv`](erdos-solution-year-overrides.csv)
- **Upstream:** <https://www.erdosproblems.com/>, with the snapshot statistics and Lean counts from <https://github.com/teorth/erdosproblems> and the AI-resolution count from <https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems>
- **Verdict:** inconclusive — 60 imputed resolutions in 2026 through 2026-12-05, against 33 in 2025 and a 5.9/year mean over 2000–2023

![Monthly Erdős catalogue snapshots: problems catalogued, statuses marked solved, and statements formalized in Lean.](discovery-math-erdos.png)

## Definition

The Erdős problems catalogue is a community register of the problems Erdős
posed, one page per problem, each carrying a status and increasingly a Lean
formalization of its statement [@erdosproblems2026catalogue]. The project
publishes a per-commit statistics history of three stocks — problems
catalogued, statuses marked solved, statements formalized in Lean — and a
separate wiki attributing contributions to AI systems, which stopped
updating on 2026-06-30 [@erdosproblems2026wiki]. The catalogue itself,
including problem statuses, is still edited past that date.

This folder holds two instruments over that corpus.

The snapshot series counts the three stocks at one snapshot per month. A
"discovery" at this level is a status edit from open to solved — a
bookkeeping event, and the site itself warns that the edit can follow the
underlying solution by weeks, months, or decades
[@erdosproblems2026catalogue]. The series shows how many problems carry a
solved status at each date, not how many were solved in a given month.

The imputed series assigns each solved problem a solution year. A solved
problem's page usually states what resolved it — "Solved by Maynard [Ma16]"
— and the page's bibliography dates that reference; the imputed year is the
publication year of the resolving reference, or, where the page cites no
dateable resolution, the date in the AI wiki's primary-contribution tables.
That turns the 587-row stock of solved problems into a per-year series
running back to 1940. Every date in it is the publication year of the
resolving work, not the day the mathematics happened, and the rules and
review ledger behind it are stated under Method.

## Facts

Snapshot series, from
[`erdos-database-history.csv`](erdos-database-history.csv):

- **snapshots:** seventeen, monthly, 2025-08-31 to 2026-12-05
- **catalogue:** 992 problems at the first snapshot to 1,221 at the last; the count is unchanged from the 2026-09-28 snapshot on
- **solved statuses:** 355 to 591
- **lean-formalized:** 148 to 1028; 1028 against 591 solved statuses at the last snapshot
- **fixed cohort:** solved statuses 579 on 28 September to 591 on 5 December, twelve rows in 68 days
- **cohort growth:** the catalogue grew by 229 rows inside the snapshot window
- **ai-standalone stock:** about 13 full AI-standalone resolutions in the wiki at its 2026-06-30 freeze, against 591 solved statuses
- **three counts:** 587 solved rows in the solution-years read, 591 in the 2026-12-05 statistics snapshot, 565 on the site's headline of 8 August

The project publishes its own running chart of the same statistics history
this folder's fetcher reads. Unlike the PNG above, the image below is
upstream's and live: it keeps moving after this document's snapshot date,
and its counts are the project's own.

[<img src="https://raw.githubusercontent.com/teorth/erdosproblems/main/data/statistics_history_light.svg" width="600" alt="Erdős problems progress, drawn by the teorth/erdosproblems repository from its statistics history.">](https://github.com/teorth/erdosproblems)

Imputed series, from
[`erdos-solution-years.csv`](erdos-solution-years.csv):

![Imputed solution years for the solved problems in the Erdős catalogue.](erdos-solution-years.png)

- **imputed rows:** of the 587 solved problems, 509 carry an imputed year and 78 state no dateable resolution
- **imputed span:** 1940 to 2026
- **imputed mean:** 5.9 dated resolutions per year over 2000–2023
- **imputed recent:** 35 in 2024, 33 in 2025, and 60 in 2026 through 2026-12-05
- **2024 anatomy:** the 35 rows of 2024 trace to 31 distinct works, with 26 dated by arXiv preprints and 9 by published papers
- **2025 anatomy:** 30 of the 33 rows are preprint-dated and 1 published
- **2026 anatomy:** 47 of the 60 rows are dated only by the AI wiki, against 13 preprints
- **2026 placement:** 45 of the 60 sat at numbers 1–992, catalogued by the 2025-08-31 snapshot
- **kind totals:** 102 of the 509 dated rows rest on arXiv preprints and 49 on wiki entries
- **basis against kind:** 41 problems rest on the wiki alone, 49 are wiki-dated

![Dated Erdős-problem solutions by reference kind and by position in the catalogue.](erdos-surge-anatomy.png)

Pre-2024 dated solutions sit at every problem number: problems entered the
catalogue with their resolutions already attached, so old solution years
record literature archaeology rather than events observed by the site. For
2024–2025 the first snapshot is too late to order cataloguing against
solution. For 2026, 45 of the 60 dated rows sat at numbers the 2025-08-31
snapshot had already catalogued.

The collection-wide [cumulative index](../../CUMULATIVE.md) redraws the
snapshot series as open problems remaining — a line that can rise, because
new problems are catalogued faster than problems fall:

![Open problems remaining at each snapshot.](cumulative-math-erdos.png)

## Method

Every point in the snapshot series comes from one source, the project's
GitHub statistics history, which is what [`fetch.py`](fetch.py) rebuilds the
whole file from: one row per calendar month, the last snapshot in that
month. The `catalogue_count_unchanged` column flags snapshots where the
catalogue count holds steady from the previous one; the catalogue count
has stood at 1,221 from the 2026-09-28 snapshot through 2026-12-05, and the
fixed-cohort fact measures the rise in solved statuses across that run,
which cannot be caused by adding an already-solved problem. An earlier version of this series set its last point by hand from
the live website's solved-status headline; the two sources disagree — on 8
August the headline read 565 where the statistics history recorded 559 — and
a hand-set endpoint the folder's own fetcher overwrites cannot be rebuilt,
so the fetcher's value stands and the disagreement is recorded in the
**three counts** fact line.

The imputed years come from [`fetch_solutions.py`](fetch_solutions.py),
which is run by hand rather than by `make fetch` because it downloads the
LaTeX source of every solved problem's page — about 560 throttled requests.
It enumerates the problems whose `problems.yaml` status read proved,
disproved or solved on the day it last ran, 2026-12-05 (587 rows, against 591 in the same
week's statistics snapshot), and imputes each a year by three rules, in
order. First, review overrides:
[`erdos-solution-year-overrides.csv`](erdos-solution-year-overrides.csv)
carries 182 hand-checkable rows, each with its reference and reason, for
pages where the mechanical rule misfires. Second, the solving citation: the
page's discussion usually attributes the resolution in a sentence like
"Solved by Maynard [Ma16]", and the imputed year is the publication year of
the newest reference cited in the first such sentence, taken from the page's
own bibliography. Third, the AI wiki: problems whose only recorded
resolution is an AI system's take the date in the wiki's
primary-contribution tables. Where a citation and a wiki date both exist the
earlier wins.

The overrides file is the review record. The sentence rule and the wiki
overlay together dated 428 of the 587 pages, and every page was then re-read
against that output — the 556 solved at the first read, in August 2026, in a
model-assisted review of each page's discussion text, spot-checked by hand,
and the 31 that the 2026-12-05 read added one by one — which
supplied a year for 95 pages the rule had missed, corrected 73, and withdrew
14, leaving 78 problems with no dateable resolution stated anywhere on their
page. The 556 earlier rows came back from the December read unchanged. Rerunning the fetcher
reapplies the overrides, so the review survives a refetch until the
underlying page text changes.

[`figure.py`](figure.py) draws the four charts. The first plots three step
series from `erdos-database-history.csv` against `date`: `total_problems` as
a dashed grey line, `total_solved` in blue with markers, and
`lean_formalized` as a purple dotted line; January 2026 onward is shaded, as
in every figure here. The AI-standalone stock is drawn as a boxed callout
rather than a fourth line: it comes from a different source, frozen on a
different date, under its own definition of standalone contribution, and at
about 13 against stocks of 591 and 1,221 it would not resolve on the linear
axis. The second chart bars the `solution_year` column of
`erdos-solution-years.csv` by year, blue where the year comes from a
reference on the problem's page and red where the only dated resolution is
the AI wiki's. The third chart reads the same file's `reference_kind` column
— `published` when a dating reference carries a venue in the page's
bibliography, `preprint` when every dating reference is arXiv-only,
`ai_wiki` when the date is a wiki entry — and plots each dated solution
against its problem number, with the catalogue's size at the first snapshot
marked. The two splits are not the same rule: the second chart keys on
`basis`, what dated the problem after review, while the third keys on
`reference_kind`, what kind of reference did the dating; 8 problems whose
dates rest on the wiki but were confirmed in review are blue in the second
chart and red in the third. The cumulative view is the shared
open-problems-remaining shape.

## Limitations

- **status-change dates are not solution dates.** The site says so itself,
  and the gap can run to decades; every date on the snapshot chart is an
  editing date [@erdosproblems2026catalogue].
- **an imputed year is the publication year of the resolving reference,**
  not the date of the mathematics, and the assignment of "the resolving
  reference" is an editorial reading of each page's discussion — reviewed,
  but not ground truth. 78 solved problems resisted any dating at all.
- **the undated rows are not spread evenly over time.** Of the 31 solved
  problems the 2026-12-05 read added, 24 carry no imputed year, most of
  them because the page credits an AI system or a formalised proof without
  a dated reference and the wiki that would have dated it froze on
  2026-06-30. Those resolutions are recent, so the 2026 bar undercounts.
- **recent rows are mostly unrefereed, and they cluster.** 102 of the 509
  dated rows rest on arXiv preprints and 49 on wiki entries; the surge years
  are almost entirely these two kinds. One paper can resolve several
  problems, so the recent bars count catalogue rows cleared rather than
  independent works, and the underlying preprints and wiki claims have not
  completed peer review.
- **the imputed flow inherits the catalogue's selection.** The corpus was
  assembled from 2023 onward, partly around solutions as they happened, and
  AI systems have been pointed at this list because it is a list. A
  2024–2026 surge in this series measures these problems, not mathematics
  at large.
- **the snapshot window is about a year.** No snapshots exist before
  2025-08-31.
- **the two stocks are not an AI-versus-human flow.** The roughly 13
  AI-standalone resolutions and the 591 solved statuses are counted on
  different dates under different definitions, so subtracting one from the
  other does not estimate human output.
- **the cohort grew by 229 rows inside the window,** and problems can enter
  the catalogue already solved, so a rise in solved statuses before
  2026-09-28 does not separate new resolutions from catalogue additions.
- **Lean formalization counts statements, not proofs,** and is driven by a
  separate volunteer effort.
- **the AI-attribution wiki is frozen and downstream — the catalogue is
  not.** The wiki's counts stop at 2026-06-30, and its largest single input
  is a vendor's own denominator rather than an independent recount. The
  catalogue's status tracking continues past that date, so AI resolutions
  after June 2026 can appear as status edits but never in the wiki's count.

## AI attribution

The catalogue's AI-contribution record is the project's wiki, which states
its own freeze:

> "The wiki is no longer updated. The latest data is as of Jun 30, 2026."
> — AI contributions to Erdős problems, teorth/erdosproblems wiki, read 2026-08-14 [@erdosproblems2026wiki]

At that freeze it records roughly 47 AI-standalone contributions — about 13
full resolutions, about 25 partial, and about 9 incorrect — under
disclaimers that include:

> "This page is not a benchmark […] Absence of past progress may reflect
> obscurity rather than difficulty"
> — AI contributions to Erdős problems, wiki disclaimers, read 2026-08-14 [@erdosproblems2026wiki]

The one AI result with a stated denominator on this corpus is AlphaProof
Nexus [@deepmind2026nexus]:

> "Our most capable agent autonomously resolved 9 of 353 open Erdős problems
> at the per-problem cost of a few hundred dollars, proved 44/492 OEIS
> conjectures […]"
> — AlphaProof Nexus paper abstract, arXiv 2605.22763, v2 of 2026-06-08, read 2026-08-14 [@deepmind2026nexus]

Dated single events:

- The wiki's AI-standalone table records problem 728 as "Full solution
  (Lean)" by "Aristotle, GPT-5.2 Pro", dated "6 Jan, 2026" (wiki read
  2026-08-14) [@erdosproblems2026wiki].
- Problem 90, Erdős's 1946 unit-distance growth conjecture, was disproved in
  May 2026. The vendor announcement of 2026-05-20 is titled

  > "Model disproves discrete geometry conjecture"
  > — OpenAI, announcement title, 2026-05-20 [@openai2026discretegeometry]

  and the argument was digested by nine mathematicians into a human-verified
  account (arXiv 2605.20695), with the explicit exponent, greater than
  1.014, stated by Sawin (arXiv 2605.20579). The wiki's table carries the
  same event as "OpenAI internal model", dated "20 May, 2026", which is the
  date the imputed series records for problem 90.
- OpenAI's 2026-08-01 Astra release — ten claimed solutions published with
  a 249-page manuscript and public Lean 4 certificates — includes, per the
  press account cited, "three problems from Paul Erdős's famous catalogue,
  including problem 183 on multicolored Ramsey numbers"
  [@openai2026astra]. The claims post-date the wiki freeze and were awaiting
  peer review as of 2026-08-14; the catalogue's pages for problems 146, 180
  and 183 all still read open with no mention of the claims, read
  2026-08-14, and none of the three appears in the wiki's tables. Read
  again on 2026-12-05, the three pages are marked disproved, disproved and
  solved, each crediting "an internal model at OpenAI" with no dated
  reference, so all three sit among the undated rows of the imputed series.

On scale, Tao's statement in the 2026-03-20 interview:

> "Fifty-odd problems have been solved with AI assistance, which is great,
> but there's like six hundred to go"
> — Terence Tao, interview with Dwarkesh Patel, 2026-03-20 [@tao2026interview]

The snapshot CSVs themselves carry no finder attribution; the AI/human split
in the imputed series is the `basis` and `reference_kind` columns' record of
whether a row's date rests on the wiki, as stated in Method.

## Sources

- [@erdosproblems2026catalogue] — the catalogue, its statuses, and the
  site's warning that status edits lag solutions.
- [@erdosproblems2026wiki] — the AI-contribution wiki, frozen 2026-06-30;
  source of the AI-standalone stock, the problem-728 record, and the
  disclaimers quoted above.
- [@deepmind2026nexus] — AlphaProof Nexus: 9 of 353 open Erdős problems
  resolved, 44 of 492 OEIS conjectures proved, quoted above from the
  paper's abstract.
- [@openai2026discretegeometry] — the 2026-05-20 unit-distance disproof:
  vendor announcement, the nine-author verified account (arXiv 2605.20695),
  and Sawin's explicit exponent (arXiv 2605.20579).
- [@openai2026astra] — press account of the 2026-08-01 Astra release behind
  the three-catalogue-problems claim quoted above.
- [@tao2026interview] — the interview quoted above; also the source note
  for the "fifty-odd problems" scale.
- Prestige ledgers over importance-selected corpora, of the same instrument
  type: [Hilbert](../math-hilbert/README.md),
  [Landau](../math-landau/README.md),
  [Thurston](../math-thurston/README.md),
  [Smale](../math-smale/README.md),
  [Millennium](../math-millennium/README.md),
  [TOPP](../math-topp/README.md).
- The catalogue's curator's own top-10 subset is scored in
  [math-erdos-top10](../math-erdos-top10/README.md); its twelve rows all
  index into this catalogue.
