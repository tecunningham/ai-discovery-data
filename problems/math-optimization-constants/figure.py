#!/usr/bin/env python3
"""Draw this folder's three figures from the vendored optimization-constants CSVs.

Run: make figure PROBLEM=math-optimization-constants

discovery-math-optimization-constants.png stacks record steps per citation
year, AI-credited on top; gains-math-optimization-constants.png plots each
numerically checked step's relative improvement against its year;
cumulative-math-optimization-constants.png is the running total of dated
record steps for the collection-wide cumulative index.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

from lib.chart import (  # noqa: E402
    AI,
    AS_OF_DATE,
    HUMAN,
    common_legend,
    new_chart,
    save,
    shade_era,
    source_note,
    stable_jitter,
    style,
)
from lib.cumulative import events_chart  # noqa: E402
from lib.families import periodic_stacked  # noqa: E402
from lib.table import read_csv  # noqa: E402

FROM_YEAR = 1990
STEP = ("yes", "assumed")
SOURCE_LABEL = "teorth/optimizationproblems constant pages, counted in the vendored CSVs"
SOURCE_URL = "https://github.com/teorth/optimizationproblems"


def steps() -> list[dict[str, str]]:
    rows = [row for row in read_csv(HERE / "optimization-constants-bounds.csv")
            if row["is_record"] in STEP and row["year"]]
    return sorted(rows, key=lambda row: (int(row["year"]), row["constant"],
                                         row["side"], int(row["row"])))


def annual() -> None:
    years = [row for row in read_csv(HERE / "optimization-constants-by-year.csv")
             if int(row["year"]) >= FROM_YEAR]
    pages = len({row["constant"] for row in read_csv(HERE / "optimization-constants-bounds.csv")})
    periodic_stacked(
        HERE / "discovery-math-optimization-constants.png",
        title="Optimization constants: record steps per year",
        subtitle="Improvements to a listed upper or lower bound, by the year in "
                 f"the row's citation; {pages} constant pages",
        ylabel="Record steps",
        periods=[row["year"] for row in years],
        stacks=[
            ("human or uncredited", HUMAN,
             [int(row["steps"]) - int(row["ai_steps"]) for row in years]),
            ("AI-credited", AI, [int(row["ai_steps"]) for row in years]),
        ],
        source_label="optimization-constants-by-year.csv",
        source_url=SOURCE_URL,
        built_by=__file__,
        partial_last=f"to {AS_OF_DATE:%-d %b}",
    )


def gains() -> None:
    rows = [row for row in steps()
            if row["relative_gain"] and float(row["relative_gain"]) > 0
            and int(row["year"]) >= FROM_YEAR]
    fig, ax = new_chart(
        "Optimization constants: size of each record step",
        "Relative improvement over the previous listed bound, numerically "
        "checked steps only; log scale",
    )
    for row in rows:
        # Centred in its year, so 2026 steps sit inside the shaded band.
        x = int(row["year"]) + 0.5 + stable_jitter(
            row["constant"] + row["side"] + row["row"], spread=0.09)
        ax.scatter([x], [float(row["relative_gain"])], s=20, alpha=0.7,
                   color=AI if row["ai_credit"] == "yes" else HUMAN,
                   edgecolor="white", linewidth=0.4, zorder=3)
    ax.set_yscale("log")
    right = AS_OF_DATE.year + 1
    ax.set_xlim(FROM_YEAR, right)
    shade_era(ax, right)
    style(ax, "Relative improvement of the bound")
    ax.legend(handles=common_legend(), frameon=False, fontsize=8,
              loc="lower left")
    source_note(fig, f"Source: {SOURCE_LABEL}.")
    save(fig, HERE / "gains-math-optimization-constants.png",
         "Relative improvement of each numerically checked record step in "
         "the optimization-constants repository, by citation year.",
         [SOURCE_URL], __file__)


def cumulative() -> None:
    rows = steps()
    events_chart(
        HERE / "cumulative-math-optimization-constants.png",
        title="Optimization constants: cumulative record steps",
        ylabel="Record steps to date",
        dates=[row["year"] for row in rows],
        source_label="optimization-constants-bounds.csv",
        source_url=SOURCE_URL,
        built_by=__file__,
    )


def main() -> None:
    annual()
    gains()
    cumulative()


if __name__ == "__main__":
    main()
