from typing import Iterable


def eulerian_cycle(g: dict[int, list[int]]) -> Iterable[int]:
    """Constructs an Eulerian cycle in a graph."""
    remaining = {u: list(vs) for u, vs in g.items()}
    start = next(iter(g))
    stack, cycle = [start], []
    while stack:
        u = stack[-1]
        out = remaining.get(u)
        if out:
            stack.append(out.pop())
        else:
            cycle.append(stack.pop())
    return cycle[::-1]
