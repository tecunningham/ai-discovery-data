# Firefox vulnerability disclosures

- **Domain:** vulnerabilities
- **Role:** discovery series
- **Metric:** distinct CVEs per quarter, split by whether the reporter credit names an AI method, an AI-security employer, a fuzzer, or none of these; advisory–CVE mentions retained as a sensitivity count
- **Coverage:** 2016–2026, partial through 2026-11-24, the latest advisory in the snapshot
- **Data:** per-CVE ledger [`firefox-cves.csv`](firefox-cves.csv); quarterly [`firefox-by-quarter.csv`](firefox-by-quarter.csv); annual [`firefox-by-year.csv`](firefox-by-year.csv); per-reporter rows in [`firefox-finders.csv`](firefox-finders.csv); every AI-marked CVE with its credit strings in [`firefox-ai-cves.csv`](firefox-ai-cves.csv)
- **Upstream:** <https://github.com/mozilla/foundation-security-advisories> (rendered at <https://www.mozilla.org/en-US/security/advisories/>)
- **Verdict:** accelerating — 1091 distinct CVEs through 2026-11-24 against 210 in 2025; the part year alone is 5.2 times the 2025 full year

![Quarterly Firefox distinct-CVE disclosures, split by AI method, AI affiliation, and fuzzer credit.](discovery-cyber-firefox.png)

## Definition

Mozilla publishes one YAML file per security advisory, and each CVE inside
it carries a `reporter` string. The same CVE can appear in advisories for
several products or releases, so a mention count moves with how Mozilla
packages releases as well as with discovery. The counted unit is therefore
the distinct CVE ID: a flaw fixed in Firefox, Firefox ESR and Thunderbird on
the same day is one event, not three.

A "discovery" in this series is one distinct CVE ID appearing in that year's
advisories, dated by its earliest announcement. It is a disclosure count,
not a count of bugs found or bugs remaining. Each CVE carries one of four
credit bands: `explicit_ai` when a reporter string names an AI system or
method, `ai_affiliated` when it names only an AI-security employer, `fuzz`
when it names a fuzzer, and `other` otherwise. Because Mozilla's reporter
strings frequently name fuzzers, fuzzing is counted as its own band rather
than folded into the human or the AI side.

## Facts

- **by-year (distinct CVEs):** 2016: 65 · 2017: 187 · 2018: 152 ·
  2019: 139 · 2020: 162 · 2021: 146 · 2022: 177 · 2023: 194 · 2024: 200 ·
  2025: 210
- **2026 (through 2026-11-24):** 1091 distinct CVEs, 5.2 times the 2025 full
  year; annualizes to about 1214
- **2026 quarters:** 126 distinct CVEs in 2026-Q1 and 146 in 2026-Q2, each
  larger than any complete quarter before them; then 320 in 2026-Q3 and 499
  in 2026-Q4 through 2026-11-24
- **prior trend:** distinct CVEs rose 44% from 2021 to 2025; AI-marked CVEs
  over those years total 1
- **ai-marked:** 0 before 2025; 1 in 2025; 140 in 2026, or 13% of the part
  year — 98 name an AI system or method and 42 name only an AI-security
  employer
- **fuzz band:** 3 distinct CVEs in 2018, 4 in 2022, then 12, 17, 30 and 44
  across 2023–2026; the part year annualizes to about 49
- **mentions per distinct CVE:** 1.8 in 2016, 3.0 in 2025, 3.9 in 2026
- **impact mix (all finders):** 47% of distinct CVEs are rated High or
  Critical and 15% Low
- **impact mix (AI-marked):** of the 141 AI-marked CVEs, 117 are High, 17
  Moderate and 7 Low, with none Critical — 17% Low or Moderate against 53%
  across all finders
- **impact mix (fuzz):** 85 of the 112 fuzz-credited CVEs are High or
  Critical
- **remainders:** 15 of the ledger's 2,723 rows have no parseable
  announcement date; 4 of the 2,723 ledger rows carries an Unrated impact

![Firefox CVEs by impact: distinct-CVE counts by Mozilla's impact rating and reporter credit.](impact-cyber-firefox.png)

The impact heatmap cuts the per-CVE ledger by Mozilla's own rating, one
count grid for all finders and one per credit band, each cell printing its
count. Unrated is a missing rating, not a mild one; its row stays on the
chart while the ledger holds such a row.

![Advisory–CVE mentions against distinct CVE IDs for Firefox.](counting-units-cyber-firefox.png)

The counting-units chart plots the two units together. The gap between them
is Mozilla's packaging: more products shipping the same fix multiply
mentions without adding a distinct CVE.

The collection-wide [cumulative index](../../CUMULATIVE.md) redraws this
series as cumulative distinct CVEs to date:

![Cumulative distinct CVEs to date.](cumulative-cyber-firefox.png)

## Method

The CSVs are built by [`fetch.py`](fetch.py), which walks every
`announce/*.yml` file in Mozilla's repository, takes each advisory's date
and year from its `announced` field — normalizing the ordinal forms a few
advisories write, like "December 15th, 2025" — and skips advisories
announced after the repository's snapshot date, so a refetch reproduces the
committed window. It classifies each CVE's `reporter` string with the shared
markers in [`../../lib/credits.py`](../../lib/credits.py):
`EXPLICIT_AI_METHOD` matches a named system or method (Claude, GPT, Gemini,
Big Sleep, Mythos, and the bare words "LLM" and "agent");
`AI_AFFILIATION` matches an employer (Anthropic, OpenAI, Aisle, XBOW,
ZeroPath, AntAISecurityLab); `FUZZ` matches "fuzz" and is orthogonal to
both, so an AI-written harness can be true in two columns at once. Bare
"Claude" is accepted only from 2024 onward, so a human reporter with that
given name cannot create a historical AI credit. Pre-2016 advisories do not
list CVEs in this structure, which is where the series starts.

Bars need one band per segment, so a display precedence applies: method,
then affiliation, then fuzz, then none. Where one CVE carries different
reporter strings in different advisories, its signals are unioned across the
year before that precedence is applied. The annual CSV keeps the
mention-level columns (`total`, `ai_attributed`, `fuzz_attributed`,
`other_attributed`) beside the distinct-CVE ones, so the older unit remains
auditable.

`firefox-cves.csv` is the ledger the aggregates summarize: one row per
distinct CVE per year, carrying its earliest announcement date and quarter,
the most severe impact any of its mentions carries, its credit band and its
verbatim reporter strings. `firefox-by-quarter.csv` sums it by quarter and
band; rows with no parseable announcement date appear in the annual counts
but not in any quarter, and the main and cumulative charts state that
remainder.

[`figure.py`](figure.py) draws stacked quarterly bars from
`firefox-by-quarter.csv`: `other` in blue, `fuzz` in amber, `ai_affiliated`
in pale red and `explicit_ai` in full red, with the `partial_quarter` bar
outlined. The two red bands are one colour family in two strengths because
they are two grades of evidence, not two kinds of finder. January 2026
onward is shaded, as in every figure here. The same script draws the impact
heatmap from the per-CVE ledger — shading scaled within each panel — and the
counting-units chart, kept as a separate figure because by 2026 mentions run
more than three times distinct CVEs and sharing an axis would flatten the
bars. [`check.py`](check.py) recomputes the fact lines above and fails when
the ledger, the quarterly sums and the annual bands stop agreeing.

## Limitations

- **the AI share has error in both directions.** A reporter string is free
  text, so a researcher who used a model and did not say so counts as human;
  equally, the 42 affiliation-only CVEs name an employer and not a method.
  Only the 98 CVEs naming a system or method are evidence about how a bug
  was found, and 66 of those name it only as "OpenAI Codex Security", the
  product a reporter works with or on.
- **distinct CVEs still depend on Mozilla's process.** Deduplicating by CVE
  ID removes the product-packaging inflation but not the question of when
  Mozilla assigns one ID versus several to related flaws.
- **impact ratings inherit Mozilla's process.** Older advisories rate the
  advisory rather than each CVE, so the ledger falls back to the
  advisory-level `impact` where a CVE has no rating of its own, and a CVE
  mentioned at several impacts keeps the most severe.
- **a disclosure is not a discovery.** The count moves when Mozilla's own
  advisory process changes; the 2016–2017 step reflects a change in how
  Mozilla bundles CVEs into advisories, so the series is not comparable
  across that break.
- **the codebase is fixed but the effort is not.** Nothing here gives a
  denominator of search effort, and Mozilla's security investment grew over
  the period.
- **2026 is a part-year** through the latest advisory on 2026-11-24, so the
  final quarter's bar is outlined and is not comparable with the complete
  quarters beside it.

## AI attribution

Of the 140 AI-marked distinct CVEs in 2026, 31 are credited to a single
seven-person team using Claude; the credit string is identical on all 31
rows of [`firefox-ai-cves.csv`](firefox-ai-cves.csv):

> "Evyatar Ben Asher, Keane Lucas, Nicholas Carlini, Newton Cheng, Daniel
> Freeman, Alex Gaynor, and Joel Weinberger using Claude from Anthropic"
> — Mozilla advisory reporter string for CVE-2026-2763 and 30 further CVEs, vendored in [`firefox-ai-cves.csv`](firefox-ai-cves.csv), read 2026-12-05

Those 31 CVEs are roughly 3% of everything Firefox disclosed in 2026 through
2026-11-24. The remaining 109 AI-marked CVEs of 2026, with credit strings
quoted from the same file as read 2026-12-05, split as follows. 66 name
OpenAI's Codex Security, a vulnerability-scanning system, which the shared
classifier reads as naming an AI system: 64 credit "OpenAI Codex Security
(kylebot)" and one each credits "Hyeonjun Ahn, OpenAI Codex Security
(kylebot) and dodoh4t" and "Jeffrey Crowell - OpenAI Codex Security". 42
name OpenAI with no system or method stated: 29 credit "Amy Burnett of
OpenAI", 11 credit "OpenAI Security Research", and one each credits "Artur
Cygan of Trail of Bits in partnership with OpenAI" and "OpenAI
Preparedness, Bill Demirkapi". And 1 carries the method-naming credit
"Claude, Kai Engert" (CVE-2026-14899). Credits naming OpenAI thus account
for 108 of the 140, against 32 naming Claude.

The single AI-marked CVE of 2025 is CVE-2025-13016, whose reporter strings
are "Aisle Research | Igor Morgenstern" in the vendored ledger — an
affiliation with no method stated. No reporter string carries an AI marker
before 2025, as of the 2026-11-24 snapshot. Alex Gaynor also appears in
OpenSSL's finder table ([`../cyber-openssl/`](../cyber-openssl/README.md))
[@anthropicmythos2026; @aisle2026].

## Sources

- [@mozilla2026advisories] — the advisory repository every count here
  aggregates.
- [@bloomberg2026recordflaws] — press reporting connecting the 2026
  disclosure records to AI systems; the counts here are built from Mozilla's
  primary record, not from that reporting.
- [@anthropicmythos2026] — Anthropic's Mythos preview, background on the
  vendor whose model is named in the 31-CVE credit string.
- [@aisle2026] — Aisle Research vendor commentary; Aisle holds the single
  2025 AI-marked credit.
- [@hackerone2025autonomy] — HackerOne's platform statistics, the only
  public figures on how many reports autonomous systems file.
- Sibling series: [curl](../cyber-curl/README.md) and
  [OpenSSL](../cyber-openssl/README.md) are the other open-source fixed
  codebases with named finders; [OSS-Fuzz](../cyber-oss-fuzz/README.md)
  counts fuzzer-programme output over the same period, with no finder
  credit.
