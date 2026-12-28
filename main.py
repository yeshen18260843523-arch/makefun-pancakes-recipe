#!/usr/bin/env python3
"""Pancake recipe entry: ratio, rest, and the bubble cue in one line."""

import os
import sys

RECIPE = (
    "Whisk 1 cup flour, 1 tbsp sugar, 2 tsp baking powder, 1/2 tsp salt, "
    "3/4 cup buttermilk, 1 egg, 2 tbsp melted butter; rest 10 min, "
    "ladle on medium-low, flip when bubbles pop open, "
    "1 min, never press."
)
LIMIT = 200


def batter_checks(line):
    problems = []
    if len(line) > LIMIT:
        problems.append("too long for one line")
    for cue in ("baking powder", "buttermilk", "bubbles", "rest 10 min", "never press"):
        if cue not in line:
            problems.append(f"missing {cue}")
    if line.count("\n"):
        problems.append("recipe spilled onto a second line")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"


def serve():
    line = batter_checks(RECIPE)
    target = output_path()
    folder = os.path.dirname(os.path.abspath(target))
    os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    serve()
