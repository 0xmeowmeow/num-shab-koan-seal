# Num-shab · Koan: a sealed record

On 12 December 2026 a private archive, `num-shab-koan-2026-12-12.tar.gz`, was sealed by its SHA-256 fingerprint:

    82228397708b0b6cd686219dcf06b40d9b4ea7336b7b1183e7ca7b895fa3e6bd

Its contents are not published. This record proves only that it existed, unchanged, on this date.

**To verify, when the archive is released:** run `sha256sum num-shab-koan-2026-12-12.tar.gz`. If the output matches the line above, the archive is exactly what was sealed today. Any change to any byte gives a different fingerprint.

The same fingerprint, three other ways:
- `FINGERPRINT-CUNEIFORM.txt`: written in sixteen cuneiform signs, one per hex digit (key included).
- `share_a.png`, `share_b.png`: a two-share visual lock (Naor-Shamir). Each share alone is exactly half black and carries no information; printed on transparencies and stacked, the fingerprint appears.
- `baby.py`, `baby_weights.npz`: a small neural network (988 numbers) trained to recite the fingerprint. `python3 baby.py ask` prints it.

Author: Meow-Ludo Disco Gamma Meow-Meow, independent researcher, Australia.
