#!/usr/bin/env python3
"""Extract every recorded bound from Tao's crowdsourced optimization-constants repository.

Run: python3 problems/math-optimization-constants/fetch.py

Writes optimization-constants-bounds.csv: one row per line of every
"Known upper bounds" and "Known lower bounds" table in the upstream's
constants/*.md pages, read at the last upstream commit on or before
AS_OF_DATE, so a refetch on a later day reproduces the committed snapshot
until AS_OF_DATE moves.

Each row carries two dates. `year` is the four-digit year in the row's
citation key (MV2009 -> 2009) or, failing that, in the matching entry of the
page's reference list: the literature date of the bound. `added_date` is the
day the row's bound and reference first appeared on the upstream's main
branch, read from the first-parent history so a pull request is dated by its
merge rather than by its author's commits. Rows present at the repository's
creation in January 2026 carry that seeding date, which says nothing about
when the bound was found; the series is therefore dated by `year`, and
`added_date` only orders events within 2026.

The first row of each table is its `initial` bound. Every later row is
classified against the best numeric value above it in the same table
(smaller is better for an upper bound, larger for a lower bound): `yes` when
it strictly improves on it, `no` when it does not, and `assumed` when either
side is symbolic (an asymptotic rate, a closed form with no decimal), in
which case the upstream's own table order is taken as the order of
improvement. The series counts `yes` and `assumed` rows as record steps.

`ai_named` is a text match, not an attribution: it is yes when the row's own
comment cell or the page's reference entry for its citation key names one
of the AI systems or terms in AI_TERMS. Every such row needs a line in the
hand-maintained optimization-constants-ai-review.csv, keyed by constant,
side, reference and bound, whose `basis` is a phrase that must occur in that
row's comment or reference text; its `ai_credit` is copied into the output.
A row that names AI with no review line is written as `unreviewed` and the
fetch exits NEEDS_PERSON, as it does when a basis phrase no longer occurs.

A second file, optimization-constants-by-year.csv, rolls the record steps
up by citation year.

The upstream is cloned (bare) into .cache/ and fetched on later runs.
"""

from __future__ import annotations

import re
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from lib.dates import AS_OF_DATE  # noqa: E402
from lib.table import read_csv, write_csv  # noqa: E402
from lib.web import NEEDS_PERSON  # noqa: E402

UPSTREAM = "https://github.com/teorth/optimizationproblems.git"
CLONE = ROOT / ".cache" / "optimizationproblems.git"
OUT = HERE / "optimization-constants-bounds.csv"
OUT_YEARS = HERE / "optimization-constants-by-year.csv"
REVIEW = HERE / "optimization-constants-ai-review.csv"
STEP = ("yes", "assumed")

SIDES = {"## known upper bounds": "upper", "## known lower bounds": "lower"}

# Named systems and generic terms. Case-sensitive where a short token would
# otherwise match ordinary words ("AI" in "AIM", "agent" in "reagent").
AI_TERMS = [
    ("AlphaEvolve", r"AlphaEvolve"),
    ("AlphaProof", r"AlphaProof"),
    ("FunSearch", r"FunSearch"),
    ("OpenEvolve", r"OpenEvolve"),
    ("ShinkaEvolve", r"ShinkaEvolve"),
    ("ThetaEvolve", r"ThetaEvolve"),
    ("TTT-Discover", r"TTT-Discover"),
    ("SimpleTES", r"SimpleTES"),
    ("AgentDiscover", r"AgentDiscover"),
    ("EinsteinArena", r"EinsteinArena"),
    ("Aristotle", r"\bAristotle\b"),
    ("GPT", r"\bGPT-?\d"),
    ("ChatGPT", r"ChatGPT"),
    ("OpenAI", r"OpenAI"),
    ("Claude", r"\bClaude\b"),
    ("Gemini", r"\bGemini\b"),
    ("DeepSeek", r"DeepSeek"),
    ("Grok", r"\bGrok\b"),
    ("Codex", r"\bCodex\b"),
    ("LLM", r"\bLLMs?\b"),
    ("language model", r"[Ll]anguage [Mm]odel"),
    ("AI", r"\bAI\b"),
    ("agent", r"\b[Aa]gent(?:s|ic)?\b"),
]


def git(*args: str) -> str:
    result = subprocess.run(["git", "-C", str(CLONE), *args],
                            capture_output=True, check=True)
    # One historical commit carries a non-UTF-8 byte; replace rather than fail.
    return result.stdout.decode("utf-8", errors="replace")


def sync() -> str:
    """Clone or update the bare mirror; return the as-of revision."""
    if CLONE.exists():
        git("fetch", "--quiet", "origin", "+refs/heads/*:refs/heads/*")
    else:
        CLONE.parent.mkdir(exist_ok=True)
        subprocess.run(["git", "clone", "--quiet", "--bare", UPSTREAM,
                        str(CLONE)], check=True)
    cutoff = (AS_OF_DATE + timedelta(days=1)).isoformat()
    revision = git("rev-list", "-1", "--first-parent", f"--before={cutoff}",
                   "main").strip()
    if not revision:
        raise SystemExit(f"no upstream commit on or before {AS_OF_DATE}")
    return revision


def cells(line: str) -> list[str]:
    """Split a markdown table row on unescaped pipes."""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", body)]


def is_data_row(line: str) -> bool:
    if not line.startswith("|"):
        return False
    parts = cells(line)
    first = parts[0]
    if len(parts) > 1 and parts[1] == "Reference":
        return False  # a header row, whatever its first column is called
    return (bool(first) and not first.startswith("Bound")
            and not set(first) <= set("-: "))


def row_key(bound: str, ref: str) -> str:
    """Identity of a row across edits: bound and reference, asterisks and spaces dropped."""
    return re.sub(r"[\s*\\]", "", bound) + "|" + re.sub(r"\s", "", ref)


def number(text: str) -> float | None:
    """Best-effort numeric reading of a bound cell; None when it is symbolic."""
    text = re.sub(r"\(exact[^)]*\)", "", text)
    text = re.sub(r"\([^)]*\*?\)\s*$", "", text) if text.count("$") > 2 else text
    text = text.replace("{,}", "").replace("\\,", "").replace("\\!", "")
    text = re.split(r"\\approx|≈|=", text)[-1]
    text = re.sub(r"\\dots|\\ldots|\\cdots|\.\.\.|…", "", text)
    text = re.sub(r"\([a-z ]+\)\s*$", "", text)  # "(unpublished)", "(poly-time)"
    text = text.replace("$", "").replace("\\*", "").replace("^*", "").replace("*", "")
    text = re.sub(r"\s*\^\s*", "^", text)
    text = re.sub(r"\\(?:mathbf|textbf)\{([^}]*)\}", r"\1", text)
    text = text.replace("\\le", "").replace("\\ge", "")
    text = text.strip().lstrip("<>≤≥ ").strip()
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text)
    scientific = re.fullmatch(
        r"(-?\d+(?:\.\d+)?)\s*(?:\\times|\\cdot|×|·)\s*10\^\{?(-?\d+)\}?", text)
    if scientific:
        return float(scientific.group(1)) * 10 ** int(scientific.group(2))
    power = re.fullmatch(r"10\^\{?(-?\d+(?:\.\d+)?)\}?", text)
    if power:
        return 10 ** float(power.group(1))
    fraction = re.fullmatch(r"(-?\d+)\s*/\s*(\d+)", text)
    if fraction:
        return int(fraction.group(1)) / int(fraction.group(2))
    frac = re.fullmatch(r"\\frac\{(-?\d+)\}\{(\d+)\}", text)
    if frac:
        return int(frac.group(1)) / int(frac.group(2))
    text = re.split(r"\s*<\s*", text)[0]  # "3.79199 < 3.792": the first figure
    plain = re.fullmatch(r"-?\d+(?:\.\d+)?", text)
    if plain:
        return float(plain.group(0))
    return None


def strict(bound: str, side: str) -> bool:
    """A bound written as a strict inequality ("$> 1$" after "$1$") improves
    on the equal value above it."""
    text = bound.replace("$", "").strip()
    return text.startswith(("<", "\\lt")) if side == "upper" else text.startswith((">", "\\gt"))


def references(lines: list[str]) -> dict[str, str]:
    """Citation key -> full reference-list entry."""
    entries: dict[str, str] = {}
    in_refs = False
    for line in lines:
        if line.startswith("## "):
            in_refs = line.strip().lower() == "## references"
            continue
        match = re.match(r"\s*-\s*\[([^\]]+)\]\s*(.*)", line) if in_refs else None
        if match:
            entries[match.group(1)] = match.group(2)
    return entries


def citation_key(ref: str) -> str:
    match = re.search(r"\[+([^\[\]]+)\]", ref)
    return match.group(1) if match else ref.strip()


def citation_year(key: str, ref: str, entry: str) -> str:
    """Four-digit year in the key or reference cell, then in the reference
    entry, then a two-digit key suffix (Zha95 -> 1995, Gri26 -> 2026)."""
    for text in (key, ref, entry):
        match = re.search(r"(?<!\d)(1[89]\d\d|20\d\d)(?!\d)", text)
        if match:
            return match.group(1)
    match = re.search(r"(?<!\d)(\d\d)[a-z]?$", key)
    if match:
        two = int(match.group(1))
        return str(2000 + two if two <= AS_OF_DATE.year % 100 else 1900 + two)
    return ""


def ai_terms(text: str) -> list[str]:
    return [name for name, pattern in AI_TERMS if re.search(pattern, text)]


def first_added(revision: str) -> dict[str, str]:
    """Row key -> date the row first appeared on main, on any page.

    Keyed without the page because the upstream renamed pages early on
    (constants/1.md became 1a.md), which would otherwise lose their history.
    """
    log = git("log", "--first-parent", "--reverse", "--diff-merges=first-parent",
              "-p", "--unified=0", "--format=@@COMMIT %cs", revision,
              "--", "constants/")
    seen: dict[str, str] = {}
    day = ""
    for line in log.splitlines():
        if line.startswith("@@COMMIT "):
            day = line.split()[1]
        elif line.startswith("+|") and is_data_row(line[1:]):
            parts = cells(line[1:])
            if len(parts) >= 2:
                seen.setdefault(row_key(parts[0], parts[1]), day)
    return seen


def main() -> int:
    revision = sync()
    added = first_added(revision)
    review = {(r["constant"], r["side"], r["ref"], r["bound"]): r
              for r in read_csv(REVIEW)}
    problems: list[str] = []
    pages = sorted(
        path.removeprefix("constants/").removesuffix(".md")
        for path in git("ls-tree", "--name-only", revision, "constants/").split()
        if path.endswith(".md"))
    rows: list[dict[str, str]] = []
    for page in pages:
        lines = git("show", f"{revision}:constants/{page}.md").splitlines()
        title = lines[0].lstrip("# ").strip() if lines else ""
        refs = references(lines)
        side = ""
        best: float | None = None
        index = 0
        for line in lines:
            if line.startswith("## "):
                side = SIDES.get(line.strip().lower(), "")
                best, index = None, 0
                continue
            if not side or not is_data_row(line):
                continue
            parts = cells(line) + ["", ""]
            bound, ref, comment = parts[0], parts[1], parts[2]
            key = citation_key(ref)
            entry = refs.get(key, "")
            value = number(bound)
            gain = ""
            if index == 0:
                status = "initial"
                best = value
            elif value is None or best is None:
                status = "assumed"
                best = value if value is not None else best
            elif ((value < best) if side == "upper" else (value > best)) or (
                    value == best and strict(bound, side)):
                status = "yes"
                if best:
                    gain = f"{abs(value - best) / abs(best):.6g}"
                best = value
            else:
                status = "no"
            text = comment + " " + ref + " " + entry
            terms = ai_terms(text)
            credit = "no"
            if terms:
                line = review.get((page, side, key, bound))
                if line is None:
                    credit = "unreviewed"
                    problems.append(f"{page} {side} [{key}] {bound}: names "
                                    f"{', '.join(terms)}; no review line")
                else:
                    credit = line["ai_credit"]
                    if line["basis"] not in text:
                        problems.append(f"{page} {side} [{key}] {bound}: basis "
                                        f"{line['basis']!r} no longer occurs")
            rows.append({
                "constant": page,
                "title": title,
                "side": side,
                "row": str(index),
                "bound": bound,
                "value": "" if value is None else repr(value),
                "ref": key,
                "year": citation_year(key, ref, entry),
                "added_date": added.get(row_key(bound, ref), ""),
                "asterisk": "yes" if "*" in bound else "no",
                "is_record": status,
                "relative_gain": gain,
                "ai_named": "yes" if terms else "no",
                "ai_terms": "; ".join(terms),
                "ai_credit": credit,
            })
            index += 1
    write_csv(OUT, rows)
    write_csv(OUT_YEARS, by_year(rows))
    print(f"{len(rows)} rows from {len(pages)} pages at {revision[:12]} "
          f"(as of {AS_OF_DATE}) -> {OUT.name}")
    for problem in problems:
        print(f"⚠️ {problem}")
    return NEEDS_PERSON if problems else 0


def by_year(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Record steps per citation year, from the first dated step to AS_OF_DATE."""
    steps = [row for row in rows if row["is_record"] in STEP and row["year"]]
    first = min(int(row["year"]) for row in steps)
    out = []
    for year in range(first, AS_OF_DATE.year + 1):
        local = [row for row in steps if int(row["year"]) == year]
        out.append({
            "year": str(year),
            "steps": str(len(local)),
            "ai_steps": str(sum(row["ai_credit"] == "yes" for row in local)),
            "constants": str(len({row["constant"] for row in local})),
            "data_through": (AS_OF_DATE.isoformat() if year == AS_OF_DATE.year
                             else f"{year}-12-31"),
        })
    return out


if __name__ == "__main__":
    raise SystemExit(main())
