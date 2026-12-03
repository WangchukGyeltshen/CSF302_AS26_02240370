"""
CSF302 Lab 7 - Q2: Huffman Coding
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python huffman.py                        the three sample files
    python huffman.py a.txt b.txt ...        any text files
"""
import heapq
import itertools
import sys
from collections import Counter

STUDENT_ID_370 = "02240370"
SAMPLE_FILES_370 = ["text_english.txt", "text_dna.txt", "text_code.txt"]


class Node370:
    """A leaf holds a symbol; an internal node holds two children."""
    def __init__(self, freq_370, symbol_370=None, left_370=None, right_370=None):
        self.freq_370 = freq_370
        self.symbol_370 = symbol_370
        self.left_370 = left_370
        self.right_370 = right_370


# ---------------------------------------------------------------
# Q2.1 Build the tree with a priority queue
# ---------------------------------------------------------------
def build_huffman_tree_370(freq_370):
    """Repeatedly join the two least frequent trees.
    Heap entries are (freq, tiebreak, node); the counter stops heapq from
    trying to compare two Node objects when frequencies are equal."""
    tiebreak_370 = itertools.count()
    heap_370 = [(f_370, next(tiebreak_370), Node370(f_370, s_370))
                for s_370, f_370 in freq_370.items()]
    heapq.heapify(heap_370)
    while len(heap_370) > 1:
        f1_370, _, a_370 = heapq.heappop(heap_370)
        f2_370, _, b_370 = heapq.heappop(heap_370)
        heapq.heappush(heap_370, (f1_370 + f2_370, next(tiebreak_370),
                                  Node370(f1_370 + f2_370, None, a_370, b_370)))
    return heap_370[0][2]


def assign_codes_370(root_370):
    """Left edge = 0, right edge = 1; a code is the path from the root to a leaf."""
    if root_370.symbol_370 is not None:           # only one distinct character
        return {root_370.symbol_370: "0"}
    codes_370 = {}

    def walk_370(node_370, path_370):
        if node_370.symbol_370 is not None:
            codes_370[node_370.symbol_370] = path_370
            return
        walk_370(node_370.left_370, path_370 + "0")
        walk_370(node_370.right_370, path_370 + "1")

    walk_370(root_370, "")
    return codes_370


# ---------------------------------------------------------------
# Q2.3 Encode and decode
# ---------------------------------------------------------------
def encode_370(text_370, codes_370):
    return "".join(codes_370[ch_370] for ch_370 in text_370)


def decode_370(bits_370, root_370):
    """Walk down from the root: 0 = left, 1 = right. At a leaf, output its
    symbol and start again from the root. Works because no code is a prefix
    of another."""
    if root_370.symbol_370 is not None:            # one-character file
        return root_370.symbol_370 * len(bits_370)
    out_370, node_370 = [], root_370
    for bit_370 in bits_370:
        node_370 = node_370.left_370 if bit_370 == "0" else node_370.right_370
        if node_370.symbol_370 is not None:
            out_370.append(node_370.symbol_370)
            node_370 = root_370
    return "".join(out_370)


def show_symbol_370(ch_370):
    names_370 = {" ": "space", "\n": "\\n", "\t": "\\t", "\r": "\\r"}
    return names_370.get(ch_370, ch_370)


# ---------------------------------------------------------------
# Q2.2 / Q2.4 Code table and compression ratio for one file
# ---------------------------------------------------------------
def process_file_370(path_370):
    with open(path_370, encoding="utf-8", newline="") as f_370:
        text_370 = f_370.read()
    freq_370 = Counter(text_370)
    root_370 = build_huffman_tree_370(freq_370)
    codes_370 = assign_codes_370(root_370)

    print("=" * 78)
    print(f"File: {path_370}  ({len(text_370):,} characters, "
          f"{len(freq_370)} distinct)")
    print("=" * 78)
    print(f"{'symbol':>8} {'freq':>7} {'code length':>11}  code")
    for sym_370, f_370 in sorted(freq_370.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{show_symbol_370(sym_370):>8} {f_370:>7,} {len(codes_370[sym_370]):>11}  "
              f"{codes_370[sym_370]}")

    bits_370 = encode_370(text_370, codes_370)
    decoded_370 = decode_370(bits_370, root_370)
    fixed_bits_370 = 8 * len(text_370)
    ratio_370 = len(bits_370) / fixed_bits_370
    print(f"\nFirst 64 encoded bits : {bits_370[:64]}")
    print(f"Decoded == original   : {decoded_370 == text_370}")
    print(f"8-bit fixed length    : {fixed_bits_370:,} bits")
    print(f"Huffman               : {len(bits_370):,} bits "
          f"({len(bits_370) / len(text_370):.3f} bits per character)")
    print(f"Compression ratio     : {ratio_370:.3f} "
          f"(saves {1 - ratio_370:.1%})\n")
    return [path_370, len(text_370), len(freq_370), fixed_bits_370, len(bits_370),
            ratio_370, decoded_370 == text_370]


if __name__ == "__main__":
    print(f"CSF302 Lab 7 Q2 - Student {STUDENT_ID_370}\n")
    files_370 = sys.argv[1:] or SAMPLE_FILES_370
    summary_370 = [process_file_370(p_370) for p_370 in files_370]
    print("=" * 78)
    print("Q2.4 Summary (ratio = Huffman bits / 8-bit fixed-length bits)")
    print("=" * 78)
    print(f"{'file':<18} {'chars':>7} {'distinct':>8} {'8-bit':>9} {'Huffman':>9} "
          f"{'ratio':>6} {'bits/char':>9} decoded OK")
    for name_370, n_370, d_370, fixed_370, huff_370, ratio_370, ok_370 in summary_370:
        print(f"{name_370:<18} {n_370:>7,} {d_370:>8} {fixed_370:>9,} {huff_370:>9,} "
              f"{ratio_370:>6.3f} {huff_370 / n_370:>9.3f} {ok_370}")
