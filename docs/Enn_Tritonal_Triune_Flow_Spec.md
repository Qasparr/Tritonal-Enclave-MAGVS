# Enn Tritonal Triune Flow, 9 Tones

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

Enn read as ninefold. Three tritonal frames in flow, nine tones total.

## Full fidelity flow, 192 bits

Three 64-bit tritonal words in sequence. Each tone keeps seed13 plus intensity8.
Frame roots rise by fifth: 432, 648, 972. Each frame is root, root x sqrt(2), root x 2.

| Frame | Tones, Hz rounded | Word64 |
| --- | --- | --- |
| I Root | 432, 611, 864 | 0x86C3FC4C780360E0 |
| II Crossing | 648, 916, 1296 | 0x8A238072960510D0 |
| III Return | 972, 1375, 1944 | 0x8F3340ABF40798FF |

## Packed performance word, 64 bits

1 anchor + 9 x 7-bit tone codes = 64. Code layout: pitch4 semitone class, octave2, quality1.
Pitch values 12..15 reserved: 12 rest, 13 anchor tone, 14 crossing marker, 15 return marker.
Example packed word: 0x806209C0B744A194

## Flow orders

- Linear: 1 2 3 4 5 6 7 8 9, frame by frame
- Column: 1 4 7 2 5 8 3 6 9, roots, crossings, returns
- Diagonal anchor: 1 5 9, root of I, crossing of II, return of III

## Limits, signed

- Packed64 is equal-temperament quantized and carries no seed13 or intensity. Performance shorthand, not archive.
- Flow192 is the archive form. Nine full slots cannot fit one 64-bit word, 9 x 21 = 189 bits plus anchors.
- Exact tritonal frequencies are irrational at the crossing. Seed values are rounded Hz, exact values stored in JSON.
- Frame root rise by fifth and Enn as ninefold are House design readings. Arithmetic BUILT, correspondence HELD.
