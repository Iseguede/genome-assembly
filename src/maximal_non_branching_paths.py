from typing import Iterable


def maximal_non_branching_paths(g: dict[int, list[int]]) -> Iterable[Iterable[int]]:
    """Finds maximal non-branching paths in a graph."""
    out: dict[int, list[int]] = {}
    indeg: dict[int, int] = {}
    for u, vs in g.items():
        out.setdefault(u, []).extend(vs)
        indeg.setdefault(u, 0)
        for v in vs:
            out.setdefault(v, [])
            indeg[v] = indeg.get(v, 0) + 1

    def one_in_one_out(v: int) -> bool:
        return indeg[v] == 1 and len(out[v]) == 1

    paths = []
    used: set[int] = set()
    for v in out:
        if one_in_one_out(v):
            continue
        for w in out[v]:
            path = [v, w]
            while one_in_one_out(w):
                used.add(w)
                w = out[w][0]
                path.append(w)
            paths.append(path)
    # Isolated cycles made only of 1-in-1-out nodes.
    for v in out:
        if one_in_one_out(v) and v not in used:
            cycle = [v]
            used.add(v)
            w = out[v][0]
            while w != v:
                used.add(w)
                cycle.append(w)
                w = out[w][0]
            cycle.append(v)
            paths.append(cycle)
    return paths
