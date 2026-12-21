"""Sample-based tests. Run with `python -m pytest` or `python tests/test_samples.py`.

Several problems accept more than one correct answer, so those tests check that
the output is valid rather than identical to the sample output.
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.kmer_composition import kmer_composition
from src.genome_path import genome_path
from src.overlap_graph import overlap_graph
from src.de_bruijn_string import de_bruijn_string
from src.de_bruijn_kmers import de_bruijn_kmers
from src.eulerian_cycle import eulerian_cycle
from src.eulerian_path import eulerian_path
from src.string_reconstruction import string_reconstruction
from src.k_universal_string import k_universal_string
from src.string_reconstruction_read_pairs import string_reconstruction_read_pairs
from src.contig_generation import contig_generation
from src.gapped_genome_path import gapped_genome_path
from src.maximal_non_branching_paths import maximal_non_branching_paths


def edges(g):
    return Counter((u, v) for u, vs in g.items() for v in vs)


def walk_edges(walk):
    return Counter(zip(walk, walk[1:]))


def paired_composition(text, k, d):
    return Counter((text[i:i + k], text[i + k + d:i + 2 * k + d])
                   for i in range(len(text) - 2 * k - d + 1))


def test_kmer_composition():
    assert Counter(kmer_composition("CAATCCAAC", 5)) == Counter(
        "CAATC AATCC ATCCA TCCAA CCAAC".split())
    assert kmer_composition("CCCCCCC", 2) == ["CC"] * 6


def test_genome_path():
    assert genome_path("ACCGA CCGAA CGAAG GAAGC AAGCT".split()) == "ACCGAAGCT"
    assert genome_path("TT TG GT TT".split()) == "TTGTT"


def test_overlap_graph():
    g = overlap_graph("AAG AGA ATT CTA CTC GAT TAC TCT TCT TTC".split())
    assert edges(g) == Counter({
        ("AAG", "AGA"): 1, ("AGA", "GAT"): 1, ("ATT", "TTC"): 1,
        ("CTA", "TAC"): 1, ("CTC", "TCT"): 1, ("GAT", "ATT"): 1,
        ("TCT", "CTA"): 1, ("TCT", "CTC"): 1, ("TTC", "TCT"): 1})


def test_de_bruijn_string():
    g = de_bruijn_string("GCTTCTTC", 4)
    assert edges(g) == Counter({("CTT", "TTC"): 2, ("GCT", "CTT"): 1,
                                ("TCT", "CTT"): 1, ("TTC", "TCT"): 1})


def test_de_bruijn_kmers():
    g = de_bruijn_kmers("GAGG CAGG GGGG GGGA CAGG AGGG GGAG".split())
    assert edges(g) == Counter({("AGG", "GGG"): 1, ("CAG", "AGG"): 2,
                                ("GAG", "AGG"): 1, ("GGA", "GAG"): 1,
                                ("GGG", "GGA"): 1, ("GGG", "GGG"): 1})


def test_eulerian_cycle():
    g = {0: [3], 1: [0], 2: [1, 6], 3: [2], 4: [2], 5: [4],
         6: [5, 8], 7: [9], 8: [7], 9: [6]}
    c = list(eulerian_cycle(g))
    assert c[0] == c[-1] and walk_edges(c) == edges(g)


def test_eulerian_path():
    g = {0: [2], 1: [3], 2: [1], 3: [0, 4], 6: [3, 7], 7: [8], 8: [9], 9: [6]}
    p = list(eulerian_path(g))
    assert p[0] == 6 and p[-1] == 4 and walk_edges(p) == edges(g)


def test_string_reconstruction():
    patterns = "CTAC CTCC TCCT ACTC CCTC CCTA TACT".split()
    text = string_reconstruction(patterns, 4)
    assert Counter(kmer_composition(text, 4)) == Counter(patterns)


def test_k_universal_string():
    for k in range(1, 11):
        s = k_universal_string(k)
        circ = s + s[:k - 1]
        assert len(s) == 2 ** k
        assert len({circ[i:i + k] for i in range(len(s))}) == 2 ** k


def test_string_reconstruction_read_pairs():
    cases = [
        (4, 2, "ACAC|CTCT ACAT|CTCA CACA|TCTC GACA|TCTC"),
        (4, 2, "GTTT|ATTT TTTA|TTTG TTAC|TTGT TACG|TGTA ACGT|GTAT CGTT|TATT"),
        (3, 2, "GGG|GGG AGG|GGG GGG|GGT GGG|GGG GGG|GGG"),
    ]
    for k, d, reads in cases:
        pairs = [tuple(r.split("|")) for r in reads.split()]
        text = string_reconstruction_read_pairs(pairs, k, d)
        assert paired_composition(text, k, d) == Counter(pairs)


def test_contig_generation():
    got = contig_generation("ATG ATG TGT TGG CAT GGA GAT AGA".split())
    assert Counter(got) == Counter("ATG ATG TGT TGGA CAT GAT AGA".split())


def test_gapped_genome_path():
    pairs = [tuple(r.split("|")) for r in
             "GACA|TCTC ACAC|CTCT CACA|TCTC ACAT|CTCA".split()]
    assert gapped_genome_path(pairs, 4, 2) == "GACACATCTCTCA"


def test_maximal_non_branching_paths():
    g = {1: [2], 2: [3], 3: [4, 5], 6: [7], 7: [6]}
    got = Counter(tuple(p) for p in maximal_non_branching_paths(g))
    assert got == Counter({(1, 2, 3): 1, (3, 4): 1, (3, 5): 1, (6, 7, 6): 1})


if __name__ == "__main__":
    tests = [f for name, f in sorted(globals().items()) if name.startswith("test_")]
    for t in tests:
        t()
        print(f"ok  {t.__name__}")
    print(f"\n{len(tests)} tests passed")
