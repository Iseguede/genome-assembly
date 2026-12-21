def gapped_genome_path(gapped_patterns: list[tuple[str, str]], k: int, d: int) -> str:
    """Constructs a genome path from gapped patterns."""
    first = [a for a, _ in gapped_patterns]
    second = [b for _, b in gapped_patterns]
    prefix = first[0] + "".join(p[-1] for p in first[1:])
    suffix = second[0] + "".join(p[-1] for p in second[1:])
    shift = k + d
    for i in range(shift, len(prefix)):
        if prefix[i] != suffix[i - shift]:
            return "there is no string spelled by the gapped patterns"
    return prefix + suffix[-shift:]
