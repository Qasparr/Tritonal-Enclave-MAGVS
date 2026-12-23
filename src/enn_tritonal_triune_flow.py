"""Enn Tritonal Triune Flow, 9 tones. All Rights Reserved, without Prejudice. -ARR"""

def encode_frame(anchor, slots):
    """One tritonal frame: 64-bit word, three (seed13, intensity8) slots."""
    if anchor not in (0, 1) or len(slots) != 3:
        raise ValueError("need anchor and three slots")
    word = anchor << 63
    for i, (seed, intensity) in enumerate(slots):
        if not (0 <= seed < 8192 and 0 <= intensity < 256):
            raise ValueError("seed 0..8191, intensity 0..255")
        word |= ((seed << 8) | intensity) << (42 - 21 * i)
    return word

def encode_flow192(frames):
    """Three frames in flow. frames: list of (anchor, slots). Returns three 64-bit words."""
    if len(frames) != 3:
        raise ValueError("triune flow needs exactly three frames")
    return [encode_frame(a, s) for a, s in frames]

def encode_packed64(anchor, tone_codes):
    """One word: anchor1 + nine 7-bit codes [pitch4|octave2|quality1]."""
    if anchor not in (0, 1) or len(tone_codes) != 9:
        raise ValueError("need anchor and nine tone codes")
    word = anchor << 63
    for i, (pitch, octave, quality) in enumerate(tone_codes):
        if not (0 <= pitch <= 15 and 0 <= octave <= 3 and quality in (0, 1)):
            raise ValueError("pitch 0..15, octave 0..3, quality 0 or 1")
        word |= ((pitch << 3) | (octave << 1) | quality) << (56 - 7 * i)
    return word

def decode_packed64(word):
    anchor = (word >> 63) & 1
    codes = []
    for i in range(9):
        c = (word >> (56 - 7 * i)) & 127
        codes.append((c >> 3, (c >> 1) & 3, c & 1))
    return anchor, codes
