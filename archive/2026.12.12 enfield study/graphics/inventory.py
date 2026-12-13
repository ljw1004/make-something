"""Check the Bullet's three catalogue passes and one physical build against the story."""

import re

from plate import CHAPTERS, HERE, NAMES, RETURN_NAMES, pieces, routes

PROJECT = HERE.parent
SPAN = re.compile(r"\[≈([0-9.]+) cm\]")


def survey():
    stages = []
    for index in range(3):
        text = (PROJECT / f"parts{index}.md").read_text()
        rows = {}
        ancestors = []
        for line in text.splitlines():
            depth = (len(line) - len(line.lstrip())) // 2
            if line.lstrip().startswith("- **"):
                ancestors = ancestors[:depth]
                assert len(ancestors) == depth and line.endswith("*"), line
                match = SPAN.search(line)
                span = float(match[1]) if match else None
                if span and ancestors:
                    assert span <= ancestors[-1], line
                if not span:
                    assert "[unimportant:" in line, line
                ancestors.append(span)
            item = re.match(r"\s*- (\d+-\d+\.\d+) · (.*)", line)
            if not item:
                continue
            key, body = item.groups()
            assert key not in rows, key
            rows[key] = body
            if index and "[unimportant:" not in body:
                assert 0 < float(SPAN.search(body)[1]) <= ancestors[-1], line
        stages.append(rows)
    catalogue, hierarchy, shortlist = stages
    assert catalogue.keys() == hierarchy.keys()
    for key, value in hierarchy.items():
        assert catalogue[key].startswith(value.split(" [")[0] + " · p"), key
    assert {k: v for k, v in hierarchy.items() if "[unimportant:" not in v} == shortlist
    print(len(catalogue), "catalogue entries,", len(shortlist), "sized candidates")
    return {key.split(".")[0] for key in catalogue}


def check_tree(manuscript, groups):
    # Resolve bottom-up by recipe. Different states can legitimately share a name.
    supplied = {NAMES[k]: k for k in pieces["bullet"]}
    chapters = {k: n for n, (_, items, _) in enumerate(CHAPTERS, 1) for k in items}
    captions = dict(
        re.findall(
            r"^- `(\w+)` [^\n]+\n  - icon: .*?\{([^}]+)\}",
            manuscript,
            re.MULTILINE | re.DOTALL,
        )
    )
    assert set(captions) == set(chapters) - {"running"}
    results = {(a, b): k for k, choices in routes.items() for a, b in choices}
    stack = []
    used = set()
    for line in reversed((PROJECT / "parts3.md").read_text().splitlines()):
        if not line.lstrip().startswith("- "):
            continue
        depth = (len(line) - len(line.lstrip())) // 2
        name, span, detail = line.strip()[2:].split(" · ", 2)
        if name.startswith("**"):
            left, right = stack.pop(), stack.pop()
            assert left[0] == right[0] == depth + 1, name
            key = results[right[1], left[1]]
            assert name == f"**{NAMES[key]}**" and int(span) == chapters[key], key
            assert detail == f"*{captions[key]}*", key
        else:
            key = supplied[name]
            assert re.fullmatch("≈[0-9.]+ cm", span), key
            assert set(detail.split("+")) <= groups, detail
        assert key not in used, key
        used.add(key)
        stack.append((depth, key))
    assert stack == [(0, "bullet")] and pieces["bullet"] <= used
    print(len(used), "build tree nodes match the manuscript")


def check_names(n, start, recipes):
    """Find ambiguous names on any one bench, including independent fit orders."""
    todo, seen = [frozenset(start)], set()
    while todo:
        state = todo.pop()
        if state in seen:
            continue
        seen.add(state)
        names = [RETURN_NAMES.get((n, k), NAMES[k]) for k in state]
        assert len(set(names)) == len(names), (n, names)
        for a, b, result in recipes:
            if a in state and b in state:
                todo.append(state.difference((a, b)).union((result,)))
    return len(seen)
