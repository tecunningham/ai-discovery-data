"""Interactive charts for this folder's docs page.

tools/build_docs.py loads this module and embeds the Vega-Lite specs
``charts(slug)`` returns into the page rendered from the README.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.vega import AI, HUMAN, load, stacked_bars  # noqa: E402

FROM_YEAR = 1990


def charts(slug: str):
    rows = [dict(row, other_steps=str(int(row["steps"]) - int(row["ai_steps"])))
            for row in load(slug, "optimization-constants-by-year.csv")
            if int(row["year"]) >= FROM_YEAR]
    spec = stacked_bars(
        rows, "year",
        {"other_steps": "human or uncredited", "ai_steps": "AI-credited"},
        {"human or uncredited": HUMAN, "AI-credited": AI},
        y_title="Record steps")
    return [("Record steps per citation year", spec,
             "The final bar is a partial year.")]
