"""
Amini v0.1.0 - Simple bioinformatics tools
"""

__version__ = "0.1.0"

from .sequences import gc_content, find_motifs
from .parsers import read_fasta
from .cli import main

__all__ = ["gc_content", "find_motifs", "read_fasta", "main"]
