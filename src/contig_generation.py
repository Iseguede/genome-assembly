def contig_generation(patterns: list[str]) -> list[str]:
    """Generates contigs from a list of patterns."""
    graph: dict[str, list[str]] = {}
    indeg: dict[str, int] = {}
    for p in patterns:
        u, v = p[:-1], p[1:]
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, [])
        indeg[v] = indeg.get(v, 0) + 1
        indeg.setdefault(u, 0)

    def one_in_one_out(v: str) -> bool:
        return indeg[v] == 1 and len(graph[v]) == 1

    contigs = []
    used: set[str] = set()  # 1-in-1-out nodes already placed in a contig
    for v in graph:
        if one_in_one_out(v):
            continue
        for w in graph[v]:
            path = [v, w]
            while one_in_one_out(w):
                used.add(w)
                w = graph[w][0]
                path.append(w)
            contigs.append(path)
    # Isolated cycles made only of 1-in-1-out nodes.
    for v in graph:
        if one_in_one_out(v) and v not in used:
            path = [v]
            used.add(v)
            w = graph[v][0]
            while w != v:
                used.add(w)
                path.append(w)
                w = graph[w][0]
            path.append(v)
            contigs.append(path)
    return [p[0] + "".join(n[-1] for n in p[1:]) for p in contigs]
