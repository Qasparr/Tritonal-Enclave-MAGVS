"""Tritonal Trinity Tridecim 64 encoder. All Rights Reserved, without Prejudice. -ARR"""
BASES = ["U", "C", "A", "G"]

def encode(anchor, slots):
    """anchor: 0 or 1. slots: three (index13, intensity8) pairs. Returns int 0..2^64-1."""
    if anchor not in (0, 1) or len(slots) != 3:
        raise ValueError("need anchor bit and exactly three tone slots")
    word = anchor << 63
    for i, (index13, intensity8) in enumerate(slots):
        if not (0 <= index13 < 8192 and 0 <= intensity8 < 256):
            raise ValueError("index13 must be 0..8191, intensity8 must be 0..255")
        word |= ((index13 << 8) | intensity8) << (42 - 21 * i)
    return word

def decode(word):
    if not (0 <= word < 2**64):
        raise ValueError("word must fit in 64 bits")
    anchor = (word >> 63) & 1
    slots = []
    for i in range(3):
        slot = (word >> (42 - 21 * i)) & ((1 << 21) - 1)
        slots.append((slot >> 8, slot & 255))
    return anchor, slots

def bases32(word):
    """Second reading: 32 bases, 2 bits each, U=00 C=01 A=10 G=11."""
    return "".join(BASES[(word >> (62 - 2 * k)) & 3] for k in range(32))

def rgba16(word):
    """Third reading: R16 G16 B16 A16 channels."""
    return tuple((word >> (48 - 16 * k)) & 65535 for k in range(4))

if __name__ == "__main__":
    word = encode(1, [(432, 255), (611, 192), (864, 255)])
    print(hex(word), decode(word), bases32(word), rgba16(word))
