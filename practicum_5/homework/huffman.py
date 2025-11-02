from pathlib import Path
import heapq
from typing import Any
from abc import ABC, abstractmethod

import networkx as nx
import numpy as np

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph, NDArrayFloat


class HuffmanCoding:
    def __init__(self) -> None:
        self.codes = {}
        self.reverse_codes = {}

    def encode(self, sequence: list[Any]) -> str:
        freq = {}
        for s in sequence:
            freq[s] = freq.get(s, 0) + 1

        heap = [[w, [sym, ""]] for sym, w in freq.items()]
        heapq.heapify(heap)
        while len(heap) > 1:
            lo = heapq.heappop(heap)
            hi = heapq.heappop(heap)
            for pair in lo[1:]:
                pair[1] = "0" + pair[1]
            for pair in hi[1:]:
                pair[1] = "1" + pair[1]
            heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])

        huffman_tree = sorted(heapq.heappop(heap)[1:], key=lambda p: (len(p[-1]), p))
        self.codes = {a: b for a, b in huffman_tree}
        self.reverse_codes = {b: a for a, b in huffman_tree}

        encoded = "".join(self.codes[s] for s in sequence)
        return encoded
        

    def decode(self, encoded_sequence: str) -> list[Any]:
        decoded = []
        current = ""
        for bit in encoded_sequence:
            current += bit
            if current in self.reverse_codes:
                decoded.append(self.reverse_codes[current])
                current = ""
        return decoded


class LossyCompression:
    def __init__(self) -> None:

        self.levels = 16
        self.min_val = None
        self.max_val = None
        self.huffman = HuffmanCoding()

    def compress(self, time_series: NDArrayFloat) -> str:
        self.min_val = np.min(time_series)
        self.max_val = np.max(time_series)
        # Shift all the values to zero, bring them to the range 0-1 and determine the level
        quantized = np.floor((time_series - self.min_val) / (self.max_val - self.min_val) * (self.levels - 1)).astype(int)
        return self.huffman.encode(quantized.tolist())

    def decompress(self, bits: str) -> NDArrayFloat:
        decoded = np.array(self.huffman.decode(bits))
        step = (self.max_val - self.min_val) / (self.levels - 1)
        return self.min_val + decoded * step


if __name__ == "__main__":
    ts = np.loadtxt("ts_homework_practicum_5.txt")

    compressor = LossyCompression()
    bits = compressor.compress(ts)
    decompressed_ts = compressor.decompress(bits)

    compression_ratio = (len(ts) * 32 * 8) / len(bits) 
    print(f"Compression ratio: {compression_ratio:.2f}")

    compression_loss = np.sqrt(np.mean((ts - decompressed_ts)**2))
    print(f"Compression loss (RMSE): {compression_loss}")

