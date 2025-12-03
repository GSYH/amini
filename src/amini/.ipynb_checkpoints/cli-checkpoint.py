"""
Command line interface
"""

import sys
import json
from .sequences import gc_content, find_motifs
from .parsers import read_fasta

def main():
    if len(sys.argv) < 3:
        print("Usage: amini analyze INPUT.fasta --output RESULTS.json [--motif PATTERN]")
        return
    
    command = sys.argv[1]
    if command == "analyze":
        analyze(sys.argv[2:])
    else:
        print(f"Unknown command '{command}'. Use 'analyze'")

def analyze(args):
    input_file = None
    output_file = None
    motif = None
    
    i = 0
    while i < len(args):
        if args[i] == "--output":
            output_file = args[i+1]
            i += 2
        elif args[i] == "--motif":
            motif = args[i+1]
            i += 2
        else:
            input_file = args[i]
            i += 1
    
    if not input_file or not output_file:
        print("Error: Need INPUT.fasta and --output RESULTS.json")
        return
    
    print(f"Analyzing {input_file}...")
    
    sequences = read_fasta(input_file)
    if not sequences:
        return
    
    results = []
    for name, dna in sequences:
        result = {
            "gene": name,
            "length": len(dna),
            "gc_percent": round(gc_content(dna), 1)
        }
        
        if motif:
            result["motif_hits"] = find_motifs(dna, motif)
        
        results.append(result)
        print(f"  {name}: {result['gc_percent']}% GC")
    
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"Saved {len(results)} results to {output_file}")

if __name__ == "__main__":
    main()