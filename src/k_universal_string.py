from itertools import product


def k_universal_string(k: int) -> str:
    """Generates a k-universal circular string."""
    if k == 1:
        return "01"
    graph: dict[str, list[str]] = {}
    for bits in product("01", repeat=k):
        kmer = "".join(bits)
        graph.setdefault(kmer[:-1], []).append(kmer[1:])
    stack, cycle = ["0" * (k - 1)], []
    while stack:
        out = graph.get(stack[-1])
        if out:
            stack.append(out.pop())
        else:
            cycle.append(stack.pop())
    cycle.reverse()
    text = cycle[0] + "".join(node[-1] for node in cycle[1:])
    return text[:-(k - 1)]
