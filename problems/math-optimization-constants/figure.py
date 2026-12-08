#!/usr/bin/env python3
"""Draw this folder's three figures from the vendored optimization-constants CSVs.

Run: make figure PROBLEM=math-optimization-constants

timelines-math-optimization-constants.png draws each listed bound over
time for the constants with the most record steps, one panel each.
discovery-math-optimization-constants.png stacks record steps per citation
year, AI-credited on top; gains-math-optimization-constants.png plots each
numerically checked step's relative improvement against its year;
cumulative-math-optimization-constants.png is the running total of dated
record steps for the collection-wide cumulative index.
"""

from __future__ import annotations

import sys
import textwrap
from collections import Counter
from datetime import date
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
import matplotlib.pyplot as plt  # noqa: E402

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


PANELS = 30
UPPER, LOWER, GAP = "#555555", "#2b6cb0", "#9fb7d4"


def timeline_x(row: dict[str, str]) -> float:
    """Mid-year by citation year; a 2026 row is placed by its merge date."""
    year = int(row["year"])
    if year == AS_OF_DATE.year and row["added_date"][:4] == str(year):
        day = date.fromisoformat(row["added_date"]).timetuple().tm_yday
        return year + (day - 1) / 365
    return year + 0.5


def timelines() -> None:
    rows = [row for row in read_csv(HERE / "optimization-constants-bounds.csv")
            if row["year"] and row["value"]
            and row["is_record"] in STEP + ("initial",)]
    counts = Counter(row["constant"] for row in rows if row["is_record"] in STEP)
    top = sorted(counts, key=lambda k: (-counts[k], k))[:PANELS]
    era = AS_OF_DATE.year
    now = era + (AS_OF_DATE.timetuple().tm_yday - 1) / 365
    fig, axes = plt.subplots(6, 5, figsize=(20, 22))
    for ax, key in zip(axes.flat, top):
        page = [row for row in rows if row["constant"] == key]
        left = max(min(int(row["year"]) for row in page) - 2, 1940)
        span = era - left

        # Years before 2026 take three quarters of the width, 2026 the rest,
        # so the merges of 2026 are not drawn as one vertical line.
        def at(v: float) -> float:
            v = max(v, left)
            return (v - left) / span * 0.75 if v < era else 0.75 + (v - era) * 0.25

        # The best bound known by each date: a listed bound weaker than one
        # already dated earlier (citation order and table order can disagree)
        # is not a step here.
        best: dict[str, list[tuple[float, float, bool]]] = {}
        for side, better in (("upper", min), ("lower", max)):
            line = sorted((row for row in page if row["side"] == side),
                          key=lambda row: (timeline_x(row), int(row["row"])))
            track: list[tuple[float, float, bool]] = []
            for row in line:
                value = float(row["value"])
                if not track or better(value, track[-1][1]) != track[-1][1]:
                    track.append((at(timeline_x(row)), value,
                                  row["ai_credit"] == "yes" and row["is_record"] in STEP))
            if track:
                best[side] = track
        if len(best) == 2:
            grid = sorted({x for track in best.values() for x, _, _ in track} | {at(now)})

            def value_at(track, x):
                known = [v for at_x, v, _ in track if at_x <= x]
                return known[-1] if known else None

            spans = [(x, value_at(best["upper"], x), value_at(best["lower"], x)) for x in grid]
            spans = [(x, hi, lo) for x, hi, lo in spans if hi is not None and lo is not None]
            if spans:
                ax.fill_between([x for x, _, _ in spans], [lo for _, _, lo in spans],
                                [hi for _, hi, _ in spans], step="post",
                                color=GAP, alpha=0.35, linewidth=0, zorder=1)
        for side, colour in (("upper", UPPER), ("lower", LOWER)):
            track = best.get(side)
            if not track:
                continue
            ax.step([x for x, _, _ in track] + [at(now)],
                    [v for _, v, _ in track] + [track[-1][1]],
                    where="post", color=colour, lw=1.4, zorder=2)
            ax.scatter([x for x, _, ai in track[1:] if not ai],
                       [v for _, v, ai in track[1:] if not ai], color=colour, s=8, zorder=3)
            ax.scatter([x for x, _, ai in track if ai],
                       [v for _, v, ai in track if ai], color=AI, s=20, zorder=4)
        ax.axvspan(0.75, 1, color=AI, alpha=0.055, zorder=0)
        ax.set_xlim(0, 1)
        every = 10 if span > 40 else (5 if span > 12 else 2)
        ticks = [t for t in range((left // every + 1) * every, era, every)
                 if era - t > span * 0.14]
        ax.set_xticks([at(t) for t in ticks] + [0.75, 0.875],
                      [str(t) for t in ticks] + [f"Jan {era % 100}", f"Jul {era % 100}"])
        values = [float(row["value"]) for row in page]
        if min(values) > 0 and max(values) / min(values) > 50:
            ax.set_yscale("log")
        title = page[0]["title"].replace("$", "").replace("\\", "").strip()
        ax.set_title(f"{key}: " + textwrap.shorten(title or "(untitled page)", 42,
                                                    placeholder="…")
                     + f"  ({counts[key]} steps)", fontsize=9, loc="left")
        ax.tick_params(labelsize=7)
        ax.grid(alpha=0.25)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    fig.suptitle(
        f"Optimization constants: best known bounds over time, the {PANELS} "
        "constants with the most record steps\n"
        "Best bound known by each date. Grey: upper; blue: lower; shaded: the gap between them; "
        "red dots: AI-credited steps.\n"
        f"The shaded band is {era} alone, a quarter of each panel, with steps "
        f"placed by upstream merge date; read {AS_OF_DATE.isoformat()}",
        fontsize=13, x=0.01, ha="left", y=0.995)
    fig.tight_layout(rect=(0, 0.03, 1, 0.955))
    source_note(fig, f"Source: {SOURCE_LABEL}.")
    pars = fig.subplotpars
    save(fig, HERE / "timelines-math-optimization-constants.png",
         "The best known upper and lower bound over time for the optimization "
         "constants with the most record steps, one panel per constant.",
         [SOURCE_URL], __file__,
         adjust={"left": pars.left, "right": pars.right, "top": pars.top,
                 "bottom": pars.bottom, "wspace": pars.wspace,
                 "hspace": pars.hspace})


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
    timelines()
    cumulative()


if __name__ == "__main__":
    main()
