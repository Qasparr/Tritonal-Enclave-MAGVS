# Tritonal Enclave 8192 on 11^3

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

## The fold count

1 seed folded 12 times: 2^12 = 4096 states. These are the 12 pitch-mask bits.
Anchorage on the 13th: one anchor bit doubles the states, 2 x 4096 = 8192.
The 13th is not another pitch. It is the state selector.

## The cube

11^3 = 1331 cells. Three tritonal axes, Root, Crossing, Return, each 0..10, signed -5..+5 around centre (5,5,5), cell 665.
Cell = x*121 + y*11 + z.

## The wrap, per anchored half

4096 = 3 x 1331 + 103.
Each half wraps the cube three full times. Cells 0..102 carry a fourth stratum, cells 103..1330 carry three.
Address tuple: (anchor13, stratum q, x, y, z). Inverse: index = anchor*4096 + q*1331 + cell, valid when q*1331 + cell < 4096.

Direct wrap of all 8192 by 1331 was rejected: its layer 3 spans 3993..5323 and the anchor boundary 4096 cuts through it. Twin-state wrap keeps anchorage clean. Same cube, two states.

## Examples

- 432 -> anchor 0, q 0, (3,6,3), signed (-2,+1,-2)
- 611 -> anchor 0, q 0, (5,0,6), signed (0,-5,+1)
- 864 -> anchor 0, q 0, (7,1,6), signed (+2,-4,+1)
- 1331 -> anchor 0, q 1, (0,0,0). Return to cube origin, one stratum up.
- 4096 -> anchor 1, q 0, (0,0,0). Same origin, anchored state.

## Operations

- Anchor toggle: index XOR 4096, same cube address, other state. BUILT.
- Axis reflection v -> 10-v: chirality flip candidate. HELD.
- Axis rotation (x,y,z) -> (z,x,y): tritonal slot rotation. BUILT as permutation, meaning HELD.
- Pitch fold rotation: rotate the 12-bit mask, then recompute cube address. Address is overlay, operations move the entry.

## Limits, signed

- Cube address alone is many-to-one. Stratum q and anchor13 are required for inverse.
- Cells 0..102 hold 8 entries across both states, other cells hold 6. The cube is not uniformly loaded, remainder 103 is real.
- Overlay only. V1 index, codon, and Colovr values do not change, hashes stand.
