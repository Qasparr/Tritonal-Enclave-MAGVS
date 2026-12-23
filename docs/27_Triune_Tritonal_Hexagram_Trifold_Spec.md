# 27 Triune Tritonal Hexagram 8192 Trifold

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

## Form

Three Enn panels folded together, 3 x 9 = 27 tone instances.
Panel bases rise by fifth: 432, 648, 972. Each panel frame roots rise by fifth again.
Each frame is root, root x sqrt(2), root x 2.

Per panel: Frame I is the lower trigram, Frame II the upper trigram, together a six-line hexagram.
Frame III is the seal trigram above the hexagram.
Hexagram lines bottom up: Root solid, Crossing changing, Return broken, repeated.
Ternary line states give 3^6 = 729 = 27^2 possible tritonal hexagrams.
This build realizes one form pattern, ternary value 588 bottom up, repeated on three panels at three pitch levels.

## Pitch account

27 instances, 15 distinct pitch seeds. Shared seeds are fold seams where panels overlap.
Maximum seed 4374, inside 8192. Maximum packed octave 3, exactly filling octave2.
Seam seeds with counts: {648: 2, 916: 2, 972: 3, 1296: 2, 1375: 3, 1458: 2, 1944: 3, 2062: 2, 2916: 2}

## Encoding

Archive: 9 frames x 64 bit = 576 bit. Every tone seed13 plus intensity8.
Performance: 3 packed words x 64 bit = 192 bit. Anchor plus nine 7-bit codes per panel, pitch absolute from 432 so panels stay distinct.
Packed words: 0x806209C0B744A194, 0xB816E89432928ECC, 0x92865251D9892AA6

## 8192 account

Seed overlay: seed13 splits hexagram6 plus code7. 64 x 128 = 8192 exact.
Register partition: 27 bins x 303 = 8181, remainder 11 cells, 8181..8191, anchor remainder.
Tone pitch seed and register bin territory are separate addresses. Do not conflate them.

## Limits, signed

- Panel names Mars, Centre, Pallor and hexagram line naming are House design readings. Arithmetic BUILT, correspondence HELD.
- One hexagram form pattern is realized here, not all 729. The editor can address the full ternary space, this plate does not claim it sounds all of it.
- Packed performance words quantize pitch to equal temperament classes. Archive frames carry seed fidelity.
- Shared seam pitches mean 27 instances are not 27 distinct pitches. Count is 15 distinct, signed.
