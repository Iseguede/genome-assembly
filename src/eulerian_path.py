from typing import Iterable


def eulerian_path(g: dict[int, list[int]]) -> Iterable[int]:
    """Constructs an Eulerian path in a graph."""
    balance: dict[int, int] = {}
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
