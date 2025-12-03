"""
Unit tests - run with: pytest src/amini/
"""

from amini.sequences import gc_content, find_motifs


def test_gc_content():
    assert gc_content("ATGC") == 50.0
    assert gc_content("GCGC") == 100.0
    assert gc_content("") == 0.0


def test_find_motifs():
    result = find_motifs("TATATATA", "TATA")
    assert len(result) == 2
    assert result[0] == (0, 4)
