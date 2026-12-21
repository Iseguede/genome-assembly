import random

def _spell(path, k, d):
    """Spells the string for a path of paired nodes, or None if the reads disagree."""
    prefix = path[0][0] + "".join(p[0][-1] for p in path[1:])
    suffix = path[0][1] + "".join(p[1][-1] for p in path[1:])
    shift = k + d
    if prefix[shift:] != suffix[:len(prefix) - shift]:
        return None
    return prefix + suffix[len(prefix) - shift:]

def _random_eulerian_path(graph, start, rng):
    remaining = {u: list(vs) for u, vs in graph.items()}
    for vs in remaining.values():
        rng.shuffle(vs)
    stack, path = [start], []
    while stack:
        out = remaining.get(stack[-1])
        if out:
            stack.append(out.pop())
        else:
            path.append(stack.pop())
    return path[::-1]

def _backtrack(graph, start, n_edges, k, d):
    """Depth-first search over Eulerian paths, pruning as soon as the reads disagree."""
    counts = {u: {} for u in graph}
    for u, vs in graph.items():
        for v in vs:
            counts[u][v] = counts[u].get(v, 0) + 1
    shift = k + d
    prefix, suffix = list(start[0]), list(start[1])
    path = [start]
    frames = [list(counts.get(start, {}))]
    while frames:
        if len(path) - 1 == n_edges:
            return "".join(prefix) + "".join(suffix[len(prefix) - shift:])
        options, u = frames[-1], path[-1]
        while options:
            v = options.pop()
            if counts[u][v] == 0:
                continue
            i = len(prefix)
            if i >= shift and v[0][-1] != suffix[i - shift]:
                continue
            counts[u][v] -= 1
            prefix.append(v[0][-1]); suffix.append(v[1][-1]); path.append(v)
            frames.append(list(counts.get(v, {})))
            break
        else:
            frames.pop()
            if len(path) == 1:
                return None
            v = path.pop()
            counts[path[-1]][v] += 1
            prefix.pop(); suffix.pop()
    return None

def string_reconstruction_read_pairs(paired_reads: list[tuple[str, str]],
                                     k: int, d: int) -> str:
    """Reconstructs a string from its (k, d)-mer composition."""
    graph: dict[tuple[str, str], list[tuple[str, str]]] = {}
    balance: dict[tuple[str, str], int] = {}
    for a, b in paired_reads:
        u, v = (a[:-1], b[:-1]), (a[1:], b[1:])
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, [])
        balance[u] = balance.get(u, 0) + 1
        balance[v] = balance.get(v, 0) - 1
    # An unbalanced start node is forced; if the graph is balanced, any node with edges may be the start.
    starts = [u for u, x in balance.items() if x == 1] or [u for u in graph if graph[u]]

    # Fast path: random Eulerian paths until one spells a consistent string.
    rng = random.Random(0)
    for _ in range(20):
        for start in starts:
            text = _spell(_random_eulerian_path(graph, start, rng), k, d)
            if text is not None:
                return text
    # Fallback: exhaustive search with early pruning.
    for start in starts:
        text = _backtrack(graph, start, len(paired_reads), k, d)
        if text is not None:
            return text
    return ""
