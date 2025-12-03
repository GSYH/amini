
"""
Read FASTA files (DNA sequences)
"""

def read_fasta(filename: str) -> list:
    """
    FASTA format:
    >TP53
    ATGGCCATG...
    
    Returns: [("TP53", "ATGGCCATG..."), ...]
    """
    sequences = []
    
    try:
        with open(filename, 'r') as f:
            name = None
            seq_lines = []
            
            for line in f:
                line = line.strip()
                if line.startswith('>'):
                    if name:
                        sequences.append((name, ''.join(seq_lines)))
                    name = line[1:]
                    seq_lines = []
                else:
                    seq_lines.append(line)
            
            if name:
                sequences.append((name, ''.join(seq_lines)))
        
        print(f"Read {len(sequences)} sequences")
        return sequences
        
    except FileNotFoundError:
        print(f"Error: {filename} not found")
        return []
