from typing import Iterable


def kmer_composition(text: str, k: int) -> Iterable[str]:
    """Forms the k-mer composition of a string."""
    return [text[i:i + k] for i in range(len(text) - k + 1)]
