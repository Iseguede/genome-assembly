# Genome Assembly Algorithms

Python solutions to the genome assembly problems in *Bioinformatics Algorithms* (Compeau & Pevzner), Chapter 3: "How Do We Assemble Genomes?". Each solution passed the course's debug datasets.

## Problems

| Problem | File | Approach |
|---|---|---|
| String Composition | `src/kmer_composition.py` | Slide a k-wide window along the text |
| String Spelled by a Genome Path | `src/genome_path.py` | First k-mer, then the last letter of each k-mer after it |
| Overlap Graph | `src/overlap_graph.py` | Index k-mers by prefix and look up each suffix, with no all-pairs comparison |
| De Bruijn Graph from a String | `src/de_bruijn_string.py` | One edge per k-mer, from its prefix to its suffix |
| De Bruijn Graph from k-mers | `src/de_bruijn_kmers.py` | Same graph built from a k-mer collection, keeping repeated edges |
| Eulerian Cycle | `src/eulerian_cycle.py` | Hierholzer's algorithm with a stack, linear time and no recursion limit |
| Eulerian Path | `src/eulerian_path.py` | Start at the node with out-degree − in-degree = 1, then Hierholzer |
| String Reconstruction | `src/string_reconstruction.py` | De Bruijn graph → Eulerian path → spell the path |
| k-Universal Circular String | `src/k_universal_string.py` | Eulerian cycle through the de Bruijn graph of all binary k-mers |
| String Reconstruction from Read-Pairs | `src/string_reconstruction_read_pairs.py` | Paired de Bruijn graph; keep only Eulerian paths whose two halves agree |
| String Spelled by Gapped Patterns | `src/gapped_genome_path.py` | Spell both halves and check their overlap, shifted by k + d |
| Maximal Non-Branching Paths | `src/maximal_non_branching_paths.py` | Walk from branching nodes, then collect isolated cycles |
| Contig Generation | `src/contig_generation.py` | Maximal non-branching paths in the de Bruijn graph, spelled as strings |

## Notes

- **The paired de Bruijn pitfall.** Some Eulerian paths in a paired de Bruijn graph spell a first-read string and a second-read string that disagree where they overlap. The read-pair solver first tries random Eulerian paths from every candidate start node. If none of those agree, it falls back to a search that abandons a path at the first letter where the two halves disagree. When the graph is one big cycle, any node could be the start, so the solver tries them all.
- **More than one answer.** Eulerian cycles and paths, string reconstruction, and k-universal strings can have many valid answers. The tests check that an output is valid rather than identical to the sample output.

## Running the tests

```bash
python tests/test_samples.py
# or
python -m pytest
```

No dependencies beyond the Python 3.9+ standard library.
