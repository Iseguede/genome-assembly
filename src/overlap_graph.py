def overlap_graph(patterns: list[str]) -> dict[str, list[str]]:
    """Forms the overlap graph of a collection of patterns."""
    unique = sorted(set(patterns))
    by_prefix: dict[str, list[str]] = {}
    for p in unique:
        by_prefix.setdefault(p[:-1], []).append(p)
    graph = {}
    for p in unique:
        nbrs = by_prefix.get(p[1:], [])
        if nbrs:
            graph[p] = nbrs
    return graph
