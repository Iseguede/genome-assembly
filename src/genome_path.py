def genome_path(path: list[str]) -> str:
    """Forms the genome path formed by a collection of patterns."""
    return path[0] + "".join(p[-1] for p in path[1:])
