"""64-bit Tritonal Trifold Scalar Vector Matrix Enclave. All Rights Reserved, without Prejudice. -ARR"""
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Scalar:
    seed13: int
    intensity8: int
    def __post_init__(self):
        if not (0 <= self.seed13 < 8192 and 0 <= self.intensity8 < 256):
            raise ValueError("seed13 0..8191, intensity8 0..255")
    def scale_intensity(self, k):
        """Scalar operation. Seed identity unchanged, intensity saturates."""
        return Scalar(self.seed13, max(0, min(255, round(self.intensity8 * k))))

@dataclass(frozen=True)
class Vector:
    """Tritonal vector: Root, Crossing, Return scalars in one 64-bit word."""
    anchor: int
    slots: tuple
    def encode64(self):
        if self.anchor not in (0, 1) or len(self.slots) != 3:
            raise ValueError("anchor and three slots required")
        word = self.anchor << 63
        for i, s in enumerate(self.slots):
            word |= ((s.seed13 << 8) | s.intensity8) << (42 - 21 * i)
        return word

def exact_tone(panel, frame, slot):
    """Generating form. Exact matrix is rank one outer product."""
    return 432 * (1.5 ** (panel + frame)) * (math.sqrt(2) ** slot)

def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

def panel_seed_matrix(panel):
    return [[round(exact_tone(panel, f, s)) for s in range(3)] for f in range(3)]
