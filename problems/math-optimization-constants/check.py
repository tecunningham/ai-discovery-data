#!/usr/bin/env python3
"""Recompute this page's fact lines from the bounds, rollup and review CSVs.

Run with --print to list the recomputed phrases, for pasting after a refetch.
"""

from __future__ import annotations

import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

from lib.dates import AS_OF_DATE  # noqa: E402
from lib.prose import missing, prose, report  # noqa: E402
from lib.table import read_csv  # noqa: E402

STEP = ("yes", "assumed")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def by_year_line(counts: Counter, years: range) -> str:
    return " · ".join(f"{year}: {counts[year]}" for year in years)


def median_gain(rows: list[dict[str, str]]) -> tuple[int, str, int]:
    gains = [float(row["relative_gain"]) for row in rows if row["relative_gain"]]
    small = sum(gain < 1e-4 for gain in gains)
    return len(gains), f"{statistics.median(gains):.3g}", round(100 * small / len(gains))


def claims_and_failures() -> tuple[dict[str, str], list[str]]:
    rows = read_csv(HERE / "optimization-constants-bounds.csv")
    years = read_csv(HERE / "optimization-constants-by-year.csv")
    review = read_csv(HERE / "optimization-constants-ai-review.csv")
    failures: list[str] = []

    status = Counter(row["is_record"] for row in rows)
    pages = {row["constant"] for row in rows}
    steps = [row for row in rows if row["is_record"] in STEP]
    dated = [row for row in steps if row["year"]]
    per_year = Counter(int(row["year"]) for row in dated)
    now = AS_OF_DATE.year
    this_year = [row for row in dated if int(row["year"]) == now]

    # The rollup must agree with the ledger it summarizes.
    for line in years:
        year = int(line["year"])
        local = [row for row in dated if int(row["year"]) == year]
        if (int(line["steps"]) != len(local)
                or int(line["ai_steps"]) != sum(r["ai_credit"] == "yes" for r in local)
                or int(line["constants"]) != len({r["constant"] for r in local})):
            failures.append(f"by-year rollup disagrees with the ledger in {year}")
    if years[-1]["year"] != str(now) or years[-1]["data_through"] != AS_OF_DATE.isoformat():
        failures.append("by-year rollup does not end at AS_OF_DATE")

    # Every row that names AI has a review line, and the review is not stale.
    keyed = {(r["constant"], r["side"], r["ref"], r["bound"]): r for r in review}
    for row in rows:
        key = (row["constant"], row["side"], row["ref"], row["bound"])
        if row["ai_named"] == "yes":
            if key not in keyed:
                failures.append(f"no AI review line for {key}")
            elif keyed.pop(key)["ai_credit"] != row["ai_credit"]:
                failures.append(f"ai_credit differs from its review line for {key}")
        elif row["ai_credit"] != "no":
            failures.append(f"ai_credit set on a row that names no AI: {key}")
    failures += [f"review line matches no row naming AI: {key}" for key in keyed]

    base = range(2000, 2025)
    mean = sum(per_year[year] for year in base) / len(base)
    ai_steps = [row for row in steps if row["ai_credit"] == "yes"]
    ai_years = Counter(int(row["year"]) for row in ai_steps if row["year"])
    ai_undated = sum(not row["year"] for row in ai_steps)
    months = Counter(int(row["added_date"][5:7]) for row in this_year)
    constants_moved = {year: len({r["constant"] for r in dated if int(r["year"]) == year})
                       for year in (now - 2, now - 1, now)}
    first_seen: dict[str, str] = {}
    for row in rows:
        if row["added_date"]:
            first_seen[row["constant"]] = min(first_seen.get(row["constant"], "9"),
                                              row["added_date"])
    seeded = sum(day[:7] in (f"{now}-01", f"{now}-02") for day in first_seen.values())
    n_base, g_base, s_base = median_gain([r for r in dated if int(r["year"]) in base])
    n_prev, g_prev, s_prev = median_gain([r for r in dated if int(r["year"]) == now - 1])
    n_now, g_now, s_now = median_gain(this_year)

    per_constant: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in ai_steps:
        per_constant[row["constant"]].append(row)

    claims = {
        f"**rows:** {len(rows)} listed bounds on {len(pages)} constant pages: "
        f"{status['initial']} initial, {status['yes']} numerically checked "
        f"record steps, {status['assumed']} record steps taken on table "
        f"order, {status['no']} listed bounds that do not improve on the one "
        "above": "rows fact",
        f"**steps:** {len(steps)} record steps, {len(dated)} with a citation "
        f"year, the earliest cited {min(per_year)}": "steps fact",
        f"**recent years:** {by_year_line(per_year, range(now - 6, now + 1))} "
        f"(to {AS_OF_DATE.isoformat()})": "recent-years fact",
        f"**constants moved:** {now - 2}: {constants_moved[now - 2]} · "
        f"{now - 1}: {constants_moved[now - 1]} · {now}: {constants_moved[now]}":
            "constants-moved fact",
        f"**{now} by merge month:** "
        + " · ".join(f"{MONTHS[m - 1]}: {months[m]}"
                     for m in range(1, AS_OF_DATE.month + 1)): "merge-month fact",
        f"**ai-credited:** {len(ai_steps)} record steps: "
        + ", ".join(f"{ai_years[y]} in {y}" for y in sorted(ai_years))
        + (f", {ai_undated} without a citation year" if ai_undated else ""):
            "ai-credited fact",
        f"**step size:** median relative improvement {g_base} over 2000–2024 "
        f"({n_base} steps), {g_prev} in {now - 1} ({n_prev}), {g_now} in {now} "
        f"({n_now}); below $10^{{-4}}$: {s_base}%, {s_prev}%, {s_now}%":
            "step-size fact",
        f"**seeding:** {seeded} of {len(first_seen)} pages first appeared in "
        f"January or February {now}": "seeding fact",
        f"**unverified:** {sum(r['asterisk'] == 'yes' for r in this_year)} of "
        f"the {len(this_year)} record steps cited {now} carry the upstream "
        "asterisk": "unverified fact",
        f"{len(this_year)} record steps cited {now} through "
        f"{AS_OF_DATE.isoformat()} against {per_year[now - 1]} in {now - 1} "
        f"and a {mean:.1f}/year mean over 2000–2024": "verdict clause",
        f"{len(pages)} constant pages": "metric page count",
    }
    for constant, local in sorted(per_constant.items()):
        local_years = sorted({row["year"] for row in local if row["year"]})
        claims[f"**{constant}:** {len(local)} AI-credited record "
               f"step{'s' if len(local) > 1 else ''}, "
               f"{'–'.join(dict.fromkeys([local_years[0], local_years[-1]]))}"] = (
            f"register line for {constant}")
    return claims, failures


def main() -> int:
    claims, failures = claims_and_failures()
    if "--print" in sys.argv:
        for phrase in claims:
            print(phrase)
        return 0
    return report(failures + missing(prose(HERE), claims))


if __name__ == "__main__":
    raise SystemExit(main())
