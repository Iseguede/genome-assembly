def de_bruijn_kmers(k_mers: list[str]) -> dict[str, list[str]]:
    graph: dict[str, list[str]] = {}
    for kmer in k_mers:
        graph.setdefault(kmer[:-1], []).append(kmer[1:])
    return graph

def eulerian_path(g: dict[str, list[str]]) -> list[str]:
    balance: dict[str, int] = {}
    for u, vs in g.items():
        balance[u] = balance.get(u, 0) + len(vs)
        for v in vs:
            balance[v] = balance.get(v, 0) - 1
    start = next((u for u, b in balance.items() if b == 1), next(iter(g)))
    remaining = {u: list(vs) for u, vs in g.items()}
    stack, path = [start], []
    while stack:
        out = remaining.get(stack[-1])
        if out:
            stack.append(out.pop())
        else:
            path.append(stack.pop())
    return path[::-1]

def genome_path(path: list[str]) -> str:
    return path[0] + "".join(p[-1] for p in path[1:])

def string_reconstruction(patterns: list[str], k: int) -> str:
    """Reconstructs a string from its k-mer composition."""
    return genome_path(eulerian_path(de_bruijn_kmers(patterns)))
