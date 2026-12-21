def de_bruijn_kmers(k_mers: list[str]) -> dict[str, list[str]]:
    """Forms the de Bruijn graph of a collection of k-mers."""
    graph: dict[str, list[str]] = {}
    for kmer in k_mers:
        graph.setdefault(kmer[:-1], []).append(kmer[1:])
    return graph
