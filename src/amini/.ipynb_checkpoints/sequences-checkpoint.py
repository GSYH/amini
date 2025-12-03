"""
DNA analysis functions
"""


def gc_content(dna: str) -> float:
    """
    Calculate GC% (G+C letters / total length * 100)

    >>> gc_content("ATGC")
    50.0
    >>> gc_content("GCGCGCGC")
    100.0
    """
    if not dna:
        return 0.0

    dna = dna.upper()
    g = dna.count("G")
    c = dna.count("C")

    return (g + c) / len(dna) * 100


def find_motifs(dna: str, motif: str) -> list:
    """
    Find motif positions (non-overlapping)

    >>> find_motifs("TATATATA", "TATA")
    [(0, 4), (4, 8)]
    """
    positions = []
    dna = dna.upper()
    motif = motif.upper()
    start = 0

    while True:
        pos = dna.find(motif, start)
        if pos == -1:
            break
        positions.append((pos, pos + len(motif)))
        start = pos + len(motif)

    return positions


def at_content(dna: str) -> float:
    """Calculate AT content (opposite of GC)"""
    return 100.0 - gc_content(dna)