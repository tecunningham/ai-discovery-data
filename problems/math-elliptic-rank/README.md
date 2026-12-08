# Elliptic-curve rank records

- **Domain:** mathematics
- **Role:** discovery series
- **Metric:** the largest rank exhibited for an elliptic curve over Q,
counted as one step per record, split into a proved-lower-bound frontier and a
frontier of ranks known exactly; a third table holds every curve on the ICARM
leaderboard with its rank and its size, and a fourth dates the posts around the
2026 rank ≥ 30 record
- **Coverage:** twenty-one record steps, 1938 to 2026, dated by year; the
leaderboard snapshot spans 2026-05-27 to 2026-12-05, read 2026-12-05
- **Data:**
[`elliptic-curve-rank-records.csv`](elliptic-curve-rank-records.csv),
[`elliptic-curve-rank-exact.csv`](elliptic-curve-rank-exact.csv),
[`elliptic-rank-leaderboard.csv`](elliptic-rank-leaderboard.csv),
[`rank30-timeline.csv`](rank30-timeline.csv)
- **Upstream:** <https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html> for
both frontiers, one subpage per record;
<https://elliptic-rank.icarm.cloud/database.json> for the leaderboard table;
the five dated posts and reads listed in `rank30-timeline.csv`
- **Verdict:** inconclusive — 3 record steps in 2026 against 0 in 2025 and 1
in 2024; 5 steps over 2001–2026 against 14 over 1974–2000

![Record rank of an elliptic curve over Q from 1938 to 2026; the 2026 rank 30 and rank 31 steps are AI-credited.](discovery-math-elliptic-rank.png)

## Definition

For an elliptic curve *E* over **Q**, Mordell's theorem makes *E*(**Q**) a
finitely generated abelian group, so *E*(**Q**) is a finite torsion group times
Z^*r*. The integer *r* is the rank. Which values of *r* occur is open: the
older conjecture is that rank is unbounded, and more recent heuristics point
the other way. Nothing in the problem statement has changed since it was posed,
so one integer can be tracked across nine decades of methods.

A discovery is an exhibited curve whose rank exceeds every previously exhibited
rank, dated by the year in Dujella's table. Exhibiting a curve of rank at least
*r* means giving the curve together with *r* independent points of infinite
order; each of the table's rows links a subpage carrying exactly that. A step
is therefore a construction, not a theorem about which ranks are possible.

Two frontiers run in parallel and are counted separately. The first is the
lower-bound frontier: rank at least *r*, where the points prove a bound and the
true rank may be higher. The second is the exact frontier: curves whose rank is
known unconditionally rather than bounded below, which runs behind the first.

The ICARM Elliptic Curve Rank Leaderboard counts a different thing. It fixes
the rank and asks how *small* a curve of that rank can be, ordering submissions
by conductor, naive height, Faltings height and discriminant. Its rank bounds
are certified before a curve is recorded:

> the points are proven independent in E(**Q**) modulo torsion, so rank ≥ the
> number of points
> — elliptic-rank.icarm.cloud, submission form, read 2026-08-20

## Facts

- **steps:** 21 recorded steps, 1938 to 2026, 19 credited human and 2 credited
  ai
- **span:** rank ≥ 3 (Billing, 1938) to rank ≥ 32 (Elkies–Klagsbrun–Li, 2026)
- **by-period:** 2 steps over 1938–1945 · 14 steps over 1974–2000 · 5 steps
  over 2001–2026
- **longest gap:** 29 years, from 1945 to 1974
- **recent steps:** rank ≥ 28 (Elkies, 2006) · rank ≥ 29 (Elkies–Klagsbrun,
  2024) · rank ≥ 30 (Alp&ouml;ge–Howell, 2026) · rank ≥ 31 (Alp&ouml;ge–Howell,
  2026) · rank ≥ 32 (Elkies–Klagsbrun–Li, 2026)
- **exact frontier:** 10 recorded steps, rank = 10 (Kretschmer, 1986) to rank =
  22 (Li, 2026)
- **ai-attributed:** 2 of 21 record steps, the 2026 rank ≥ 30 and rank ≥ 31
  steps

![Conductor against proved rank for every curve on the ICARM leaderboard.](leaderboard-math-elliptic-rank.png)

- **board rows:** 8744 curves, 2026-05-27 to 2026-12-05, from 58 submitters,
  covering ranks 0 to 32
- **board cadence:** 71 curves in 2026-05 · 171 in 2026-06 · 22 in 2026-07 ·
  210 in 2026-08 · 3263 in 2026-09 · 2575 in 2026-10 · 2200 in 2026-11 · 232
  in 2026-12
- **board record curve:** curve #4239, rank ≥ 32, log conductor 414.0857, naive
  height 498.3114, submitted 2026-10-15
- **timeline:** 5 dated events, 2024-08-29 to 2026-08-20
- **challenge to record:** rank ≥ 30 posed publicly on 2026-08-05 and
  submitted on 2026-08-20, 15 days later

The collection-wide [cumulative index](../../CUMULATIVE.md) redraws this series
as the standing record over time:

![Standing rank record over time.](cumulative-math-elliptic-rank.png)

## Challenge and response

The 2026 rank ≥ 30 record answers a dated public challenge. On 2026-08-05,
fifteen days before the curve was submitted, Bartosz Naskręcki posed rank 30
as a problem addressed to AI systems as well as to people:

> Here is another awesome challenge for your brain and AI. Find an elliptic
> curve with at least 30 independent points.
> — Bartosz Naskręcki (@nasqret), X, 2026-08-05 [@naskrecki2026rank30]

The prior record was announced by the maintainer of the tables this series is
built from:

> New record for the rank of elliptic curves over Q, due to Noam Elkies and Zev
> Klagsbrun, is 29!
> — Andrej Dujella (@dujella1), X, 2024-08-29 [@dujella2024rank29]

Daniel Litt plotted the same frontier the next day, and stated what the shape
of the series measures:

> maybe a reasonable measure of how much effort new records require
> — Daniel Litt (@littmath), X, 2024-08-30 [@litt2024rankrecords]

The rank ≥ 30 record then stood for three days on the board: curve #302, with
31 independent points, was submitted on 2026-08-23 under Ava Howell's name,
and Dujella's table records the rank ≥ 31 record as Alp&ouml;ge–Howell, 2026,
naming no AI system. Dujella's table then records a rank ≥ 32 record as
Elkies–Klagsbrun–Li, 2026, likewise naming no AI system; the board's first
rank-32 curve, #4239, was submitted on 2026-10-15 by the account
`zevklagsbrun`. The standing record is rank ≥ 32. The board commentary on
each of these curves is quoted in the AI-attribution register below.

## Method

[`fetch.py`](fetch.py) rebuilds all three CSVs. The two record frontiers are
read from Dujella's page: the lower-bound table sits in a fixed-width `<pre>`
block, one row per record, and each row's rank links a subpage carrying the
curve, its independent points and a centred author-and-year line. The fetcher
parses the table and also reads every subpage, keeping the table's author
string where the two differ and failing if the years disagree. At the
2026-08-20 read the rank ≥ 30 row's author column in the table was empty and
its credit string came from its subpage; the 2026-09-14 read carries
Alp&ouml;ge–Howell for both 2026 rows, and the 2026-12-05 read adds the rank
≥ 32 row as Elkies–Klagsbrun–Li in both the table and the subpage. The exact
frontier has no table at all: its records are named in the
page's prose, and the fetcher collects the `rkeq<r>.html` links and reads the
author and year from each subpage.

The leaderboard CSV is the ICARM board's own `/database.json`, one row per
curve. The conductor and discriminant are integers hundreds of digits long, so
the vendored columns are their natural logarithms — the quantities the board
plots — and the exact integers stay upstream. Submitter and submission date are
recorded as the board gives them. The board updates an existing curve's row in
place: a curve's rank rises when more independent points are certified for it,
and a submitter's display name can change, so a refetch can rewrite earlier
rows as well as append new ones.

[`rank30-timeline.csv`](rank30-timeline.csv) is the one table here with no
fetcher: its five rows are transcribed by hand from four public posts and one
HTTP `Last-Modified` header, each row carrying the URL it came from. It is
maintained by editing the file. The gap the page states is the difference
between its challenge row and its submission row.

Neither upstream records how a record was found, so the `credit` and
`credit_evidence` columns are this folder's own and are set in one place, the
`CREDITS` table in `fetch.py`. Every row defaults to `human` / `published`. The
2026 rank ≥ 30 and rank ≥ 31 rows are set to `ai` / `self-reported`, and the
evidence for each is quoted in the AI-attribution register below. The rank ≥ 32 row added at the
2026-12-05 read keeps the default; the exact-frontier CSV has no credit
columns.

[`figure.py`](figure.py) draws three PNGs.
`discovery-math-elliptic-rank.png` steps the lower-bound frontier against year
in human blue, extended flat to the snapshot date, with the exact frontier as a
grey dashed step behind it; each record is a point coloured by the pair
(`credit`, `credit_evidence`), so the two AI-credited records take the
collection's soft red rather than its AI red — the same family, visibly weaker
evidence. Five records are labelled by matching the `discoverer` column, and
the corner note counts the period splits and the AI-credited steps at plot
time. `leaderboard-math-elliptic-rank.png` scatters log conductor against rank
for every board curve, joins the smallest curve at each rank, and marks the
board curve at each rank the record CSV credits to an AI.
`cumulative-math-elliptic-rank.png` is the shared standing-record shape with
both frontiers on one panel.

## Limitations

- **a secondary chronology.** The record rows reproduce one maintainer's
  table and its subpages rather than twenty-one primary papers read in turn.
  Dujella's own reference list is carried on the same page and is not
  transcribed here.
- **the table is the scoring rule.** The page's prose still named rank ≥ 29
  as the current record while its table and subpage carried the 2026 rank ≥ 30
  row, as of the 2026-08-20 read; the CSV follows the table.
- **a lower bound is not the rank.** A row states that a curve has at least
  that rank. The exact frontier is a separate, lower series for that reason,
  and no row here asserts a curve's true rank.
- **ranks are skipped.** Records jumped from 4 to 6, 9 to 12 and 24 to 28, so
  the step count is a count of records, not of ranks.
- **the 2026 rank ≥ 30 credit is self-reported.** It rests on one editable commentary
  field written by a pseudonymous account, quoted below; no paper or
  named-author statement carried it as of 2026-08-20.
- **the 2026 rank ≥ 31 credit is self-reported.** It rests on one sentence in
  the same editable commentary field, written by the submitting account Ava
  Howell, and on one third-party preprint that repeats it, both quoted below.
  Dujella's table and subpage name Alp&ouml;ge–Howell only, as of 2026-12-05.
- **the 2026-12-05 credit read covers three sources.** Dujella's page and its
  31 record subpages, and the board commentary and commentary history of
  curves #302, #4076, #4118 and #4239, were read. The ICARM Zulip thread
  linked from curve #4239 requires a login and was not read, and the "ICARM
  Research Announcement" items in Dujella's reference list carry no link.
- **the leaderboard has no baseline.** Its first submission is dated
  2026-05-27 and its opening weeks are seeding rather than discovery, so its
  own submission counts cannot be compared against a prior-year rate.
- **the fifteen-day gap is a coincidence of dates, not a causal link.**
  Nothing in either source states that the challenge post prompted the
  submission; the two rows record when each was published.
- **one timeline row is a header, not a statement.** The date Dujella's table
  gained the 2026 row is the page's HTTP `Last-Modified` value at the
  2026-08-20 read, which moves whenever the file is edited for any reason.
- **year granularity.** The record CSV dates each step to a year, which is what
  the upstream gives, while the board records timestamps to the second; the two
  time axes are not interchangeable.

## AI attribution

Two of the 21 record steps carry an AI credit: the `credit` column is `ai`
for the 2026 rank ≥ 30 and rank ≥ 31 rows and `human` for the other 19,
including the rank ≥ 32 row that followed them. Both AI credits come from the
ICARM board's commentary field. No AI system is named in Dujella's record table, in the centred
credit line of any of its 31 record subpages, or in the prose naming the
exact-rank records, as of the 2026-12-05 read. The three rows new at that read
— rank ≥ 32, rank = 21 and rank = 22 — carry no AI credit in Dujella's pages
or in the board commentary of the matching curves (#4239, #4076, #4118) as of
2026-12-05; each is registered below.

### 2026 — rank ≥ 30, Alp&ouml;ge–Howell

- **credit:** ai
- **credit_evidence:** self-reported
- **discoverer:** Alp&ouml;ge–Howell in Dujella's table; the curve was
  submitted by `ranksunbounded`, a pseudonymous leaderboard account
- **certificate:** curve #273, 30 independent points, rank bound proved by the
  board's 2-descent check before the row was recorded
- **notes:** submitted 2026-08-20 08:10:53 UTC and the credit added to the
  commentary at 17:51:36 UTC the same day; Dujella's table carried the row that
  day with an empty author column

> [edit: Hmm not sure where to put this so editing Drew's comment (sorry
> Drew!): it was Claude, with Levent Alpöge and Ava Howell!]
> — elliptic-rank.icarm.cloud, curve #273 commentary, edited by ranksunbounded, read 2026-08-20

The rank bound and the credit rest on different evidence. The bound follows
from the 30 witness points by a check that does not depend on who supplied
them; the credit is one sentence appended to another contributor's comment, in
a field any logged-in user may edit. Andrew Sutherland, commenting on the same
curve, adds a conditional statement about the exact rank:

> Under GRH+BSD the rank is exactly 30
> — Andrew Sutherland, elliptic-rank.icarm.cloud, curve #273 commentary, 2026-08-20

### 2026 — rank ≥ 31, Alp&ouml;ge–Howell

- **credit:** ai
- **credit_evidence:** self-reported
- **discoverer:** Alp&ouml;ge–Howell in Dujella's table and subpage, which
  name no AI system as of 2026-12-05; curve #302 was submitted by the board
  account Ava Howell
- **certificate:** curve #302, 31 independent points, submitted 2026-08-23
- **notes:** the board's commentary history dates the sentence quoted here to
  the account Ava Howell at 2026-08-23 20:02:58 UTC; the row was coded
  `human` / `published` until the 2026-12-05 read

> BSD + GRH certified to rank 31, found by Claude, Levent Alpöge, and Ava
> Howell.
> — elliptic-rank.icarm.cloud, curve #302 commentary, read 2026-12-05

> Elliptic curves over Q of rank ≥ 31 were first found by Levent Alpöge and
> Ava Howell, with the help of Claude, and announced at the ICARM database
> — Dylan T. Costa and Álvaro Lozano-Robledo, arXiv:2610.31925v2, section 2, 2026-11-04

### 2026 — rank ≥ 32, Elkies–Klagsbrun–Li

- **credit:** human
- **credit_evidence:** published
- **discoverer:** Elkies–Klagsbrun–Li in Dujella's table and subpage; curve
  #4239 was submitted by the board account `zevklagsbrun`
- **certificate:** curve #4239, 32 independent points, submitted 2026-10-15
  17:27:56 UTC
- **notes:** Dujella's reference list cites "N. Elkies, Z. Klagsbrun and S.
  Li, Elliptic curve rank leaderboard: curve 4239, ICARM Research
  Announcement, Oct 2026"; the commentary history shows seven edits to
  2026-12-04, none naming an AI system

> Specialization of a rank 17 fibration of the known K3 surface of
> discriminant 1152. Discovered by Noam Elkies, Zev Klagsbrun, and Samuel Li.
> — elliptic-rank.icarm.cloud, curve #4239 commentary, first entry by zevklagsbrun 2026-10-15, read 2026-12-05

Dujella's prose and the same commentary also carry a conditional statement
about this curve's exact rank, which is not a row of either record CSV:

> The rank of the Elkies-Klagsbrun-Li curve (ICARM #4239) is equal to 32,
> assuming only the Riemann Hypothesis for Dedekind zeta functions of totally
> real number fields (R. Jain, rankbound, 2026; Axiom Math, The
> Elkies-Klagsbrun-Li curve has rank 32, 27 Nov 2026).
> — Andrej Dujella, History of elliptic curves rank records, read 2026-12-05 [@dujella2026rankhist]

The page does not state how either cited determination was produced. One
later rank-32 board curve, #6534, submitted 2026-11-04 by Lewis Combes and
not a record step, names an AI system in its commentary:

> Search performed by Claude code Opus 5.5
> — elliptic-rank.icarm.cloud, curve #6534 commentary, read 2026-12-05

### 2026 — rank = 21 and rank = 22 (exact frontier), Li

- **discoverer:** Li in the centred line of Dujella's `rkeq21.html` and
  `rkeq22.html`; the same curves are board curves #4076 and #4118, submitted
  by the account `wgxli` on 2026-10-09
- **notes:** `elliptic-curve-rank-exact.csv` has no credit columns; each
  curve's commentary is a single entry by `wgxli` giving the fibration and
  the specialization parameter, naming no AI system as of 2026-12-05

> The highest rank of an elliptic curve which is (unconditionally) known
> exactly (not only a lower bound for rank) is equal to 22, and it is found by
> Samuel Li in September 2026.
> — Andrej Dujella, History of elliptic curves rank records, read 2026-12-05 [@dujella2026rankhist]

Levent Alpöge is named in one earlier AI-credited resolution recorded in this
collection, the 2026 negative resolution of the Jacobian conjecture in
dimension 3 credited to Alpöge with Claude Fable 5 (see
[../math-smale/README.md](../math-smale/README.md)).

## Sources

- <https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html> — Dujella's history
  of elliptic-curve rank records: the lower-bound table, the prose naming the
  exact-rank records, and the per-record subpages. Supports every row of
  `elliptic-curve-rank-records.csv` and `elliptic-curve-rank-exact.csv`, and
  the per-row `source_url` column points at the subpage a row came from
  [@dujella2026rankhist].
- <https://elliptic-rank.icarm.cloud/database.json> — the ICARM Elliptic Curve
  Rank Leaderboard's public table, maintained by the NSF Institute for
  Computer-Aided Reasoning in Mathematics under grant DMS 2425401. Supports
  every row of `elliptic-rank-leaderboard.csv`, the 2-descent certification
  quoted in Definition, and the commentary quoted in the AI-attribution
  register. Its source is at <https://github.com/icarm/elliptic-rank>
  [@icarm2026ellipticrank].
- <https://arxiv.org/abs/2610.31925> — Costa and Lozano-Robledo, "Elliptic
  curve rank growth in multi-quadratic extensions" (v2, 2026-11-04). Supports
  the quoted sentence on who found the rank ≥ 31 curves; the same passage
  credits the rank ≥ 32 curve to Elkies, Klagsbrun and Li without naming an
  AI system.
- [@naskrecki2026rank30] — the 2026-08-05 challenge post, quoted above and
  recorded as the challenge row of `rank30-timeline.csv`.
- [@dujella2024rank29] — the 2024-08-29 announcement of the rank ≥ 29 record,
  quoted above and recorded as the first row of `rank30-timeline.csv`.
- [@litt2024rankrecords] — the 2024-08-30 plot of record rank by year, quoted
  above for what the series measures; a prior rendering of the same frontier.
- [../math-smale/README.md](../math-smale/README.md) — records the Jacobian
  conjecture resolution credited to Levent Alpöge with Claude Fable 5, the
  earlier AI-credited result naming the same mathematician.
- [../matrix-omega/README.md](../matrix-omega/README.md) — a record frontier
  built the same way, one hand-checked chronology with one AI-credited 2026
  step.
- [Additional candidates](../../ADDITIONAL-CANDIDATES.md) — holds the other
  ICARM record boards, which share this folder's second upstream but have no
  pre-2026 baseline.
