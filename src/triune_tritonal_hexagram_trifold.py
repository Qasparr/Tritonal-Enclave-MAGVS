"""27 Triune Tritonal Hexagram 8192 Trifold. All Rights Reserved, without Prejudice. -ARR"""
import math

PANEL_BASES = (432, 648, 972)

def tone_exact_hz(panel, frame, slot):
    """panel, frame, slot each 0..2. Returns exact frequency."""
    root = PANEL_BASES[panel] * (1.5 ** frame)
    return root * (1.0, math.sqrt(2.0), 2.0)[slot]

def encode_frame(anchor, slots):
    word = anchor << 63
    for i, (seed, intensity) in enumerate(slots):
        if not (0 <= seed < 8192 and 0 <= intensity < 256):
            raise ValueError("seed 0..8191, intensity 0..255")
        word |= ((seed << 8) | intensity) << (42 - 21 * i)
    return word

def seed_overlay(seed13):
    """8192 = 64 hexagrams x 128 codes."""
    return seed13 >> 7, seed13 & 127

def register_bin(tone_number):
    """27 bins of 303, remainder 8181..8191 is the 11-cell anchor remainder."""
    if not 1 <= tone_number <= 27:
        raise ValueError("tone 1..27")
    b = tone_number - 1
    return b, b * 303, b * 303 + 302
