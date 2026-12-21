def de_bruijn_string(text: str, k: int) -> dict[str, list[str]]:
    """Forms the de Bruijn graph of a string."""
    graph: dict[str, list[str]] = {}
    for i in range(len(text) - k + 1):
        kmer = text[i:i + k]
        graph.setdefault(kmer[:-1], []).append(kmer[1:])
    return graph
