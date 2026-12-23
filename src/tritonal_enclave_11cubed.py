"""Tritonal Enclave 8192 on 11^3. All Rights Reserved, without Prejudice. -ARR"""

def index_to_cube(i):
    """8192 index -> (anchor13, stratum_q, x, y, z), each axis 0..10."""
    if not 0 <= i < 8192:
        raise ValueError("index must be 0..8191")
    anchor = i >> 12
    offset = i & 4095          # 12 folds, 4096 states
    q, cell = divmod(offset, 1331)
    x, rem = divmod(cell, 121)
    y, z = divmod(rem, 11)
    return anchor, q, x, y, z

def cube_to_index(anchor, q, x, y, z):
    """Inverse. Valid only when q*1331 + cell < 4096."""
    cell = x * 121 + y * 11 + z
    offset = q * 1331 + cell
    if anchor not in (0, 1) or not (0 <= q <= 3) or not all(0 <= v <= 10 for v in (x, y, z)) or offset >= 4096:
        raise ValueError("invalid cube address")
    return anchor * 4096 + offset

def signed(x, y, z):
    """Centre anchorage at (0,0,0), axes run -5..+5."""
    return x - 5, y - 5, z - 5

def anchor_toggle(i):
    """13th anchorage: same cube address, other state."""
    return i ^ 4096

def reflect_axis(i, axis):
    """Reflect one cube axis, coordinate v -> 10-v. Chirality candidate, HELD."""
    a, q, x, y, z = index_to_cube(i)
    c = [x, y, z]; c[axis] = 10 - c[axis]
    return cube_to_index(a, q, *c)

def rotate_axes(i):
    """Tritonal slot rotation: (x,y,z) -> (z,x,y)."""
    a, q, x, y, z = index_to_cube(i)
    return cube_to_index(a, q, z, x, y)
