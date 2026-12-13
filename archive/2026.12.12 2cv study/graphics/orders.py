from collections import Counter


def recipes(row):
    parts = {k: Counter(k) for k in row["labels"] if k in "abcdefghi"}
    for a, b, k in row["recipes"]:
        now = parts[a] + parts[b]
        existing = parts.setdefault(k, now)
        assert existing == now
    # A bench can deliver several independent assemblies. A required goal must occur on
    # every path to that assembly, even when a newly drawn route bypasses
    # the old intermediate. Count shared parts first, then intersect paths.
    parents = {k: [] for k in parts}
    ends = set(parts)
    for a, b, k in row["recipes"]:
        parents[k].append((a, b))
        ends.difference_update((a, b))
    assert ends <= set(row["goals"]), (row["title"], ends)
    required = {}
    for k in sorted(parts, key=lambda key: parts[key].total()):
        paths = [required[a] | required[b] for a, b in parents[k]]
        required[k] = {k} | (set.intersection(*paths) if paths else set())
    common = set.union(*(required[k] for k in ends))
    missed = set(row["discoveries"]) - common
    assert not missed, (row["title"], "route can miss discovery", missed)
    skipped = set(row["goals"]) - common
    assert not skipped, (row["title"], "optional assembly used as goal", skipped)
    return parts
