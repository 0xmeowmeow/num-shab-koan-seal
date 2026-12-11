# Num-shab · Koan: a sealed record

A private archive was sealed on 12 December 2026 by its SHA-256 fingerprint:

    82228397708b0b6cd686219dcf06b40d9b4ea7336b7b1183e7ca7b895fa3e6bd

The contents are not public. This repository lets anyone verify the archive later, without trusting anyone.

- `index.html`: a one-file app. Drop a file to hash it in your browser (nothing is uploaded) and get **running** (it is the sealed file) or **stopped**. It also stacks two visual-cryptography shares.
- `num-shab-koan-2026-12-12.tar.gz.ots`: an OpenTimestamps proof. Verify with `ots verify` once the archive is released.
- `share_a.png`, `share_b.png`: a two-share visual lock. Each alone is noise; stacked, the fingerprint appears.
- `FINGERPRINT-CUNEIFORM.txt`: the fingerprint in sixteen cuneiform signs.
- `baby.py`, `baby_weights.npz`: a 988-number neural network trained to recite the fingerprint (`python3 baby.py ask`).
- `VERIFY.md`: the plain-text statement.

Witnesses for the date: Zenodo, https://doi.org/10.5281/zenodo.25083357 · OpenTimestamps (Bitcoin proof-of-work) · Wayback Machine.

Nothing here depends on elliptic-curve cryptography. SHA-256 is a hash; the date proofs are hash chains.

Licence: CC BY 4.0. Author: Meow-Ludo Disco Gamma Meow-Meow, independent researcher, Australia.
