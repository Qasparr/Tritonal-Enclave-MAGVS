# 64-bit Tritonal Trifold Scalar Vector Matrix Enclave

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

## Hierarchy

Scalar: one tone state, seed13 plus intensity8, 21 bit slot.
Vector: tritonal triple Root Crossing Return, anchor1 plus 3 x 21 = 64 bit word.
Matrix: one Enn panel, 3 frames x 3 slots. Archive 3 vectors = 192 bit. Packed performance 64 bit.
Trifold tensor: 3 panels x 3 frames x 3 slots, 27 scalars. Archive 9 vectors = 576 bit. Packed 3 words = 192 bit.

## Generating form

T[p,f,s] = 432 x (3/2)^(p+f) x (sqrt(2))^s
p panel, f frame, s slot, each 0 to 2.

Exact panel matrix is outer product of frame root vector and slot ratio vector [1, sqrt(2), 2].
Exact rank is therefore 1. Rounded seed matrix is near rank 1, determinant small, rounding perturbation signed.
Intensity matrix is designed separately and is not rank 1. Pitch structure and intensity structure carry different information.

## Operators

Scalar scale: intensity multiplied and saturated 0 to 255, seed identity unchanged.
Vector extraction: roots column, crossings column, returns column. Column flow is matrix transpose read row by row.
Matrix transpose: frames and slots exchange, linear flow becomes column flow.
Panel shift: multiply exact frequencies by 3/2, panel p becomes p+1, seam tones coincide.
Fold incidence: 15 x 27 matrix maps 27 instances to 15 distinct pitches, row sums are seam counts.
Diagonal anchor mask: selects tones 1, 5, 9 in Enn panel.

## Algebra grades

Frequency and intensity matrices live over reals for analysis.
Seed arithmetic modulo 8192 is a ring, not a field, 8192 composite with zero divisors.
Optional prime scalar reading modulo 8191, a Mersenne prime, covers values 0 to 8190.
Seed 8191 then needs special handling. Optional reading HELD, not silently substituted.

## Limits, signed

Rank 1 exact pitch matrix means panel pitch data is highly redundant by design. That is fold structure, not 27 independent pitches.
Matrix language does not add information. It adds operators, transforms, and audit paths.
Scalar Vector Matrix here is House hierarchy naming, not support vector machine.
