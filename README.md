# D3(5, 3) >= 30

Explicit lower-bound witness and verification scripts for a variable-length ternary insertion-deletion code with maximum length `n = 5` and minimum insdel distance `d = 3`, containing **30** codewords.

## Summary

- Alphabet: `{0, 1, 2}`
- Word lengths: `<= 5` (search space: `364` ternary words)
- Distance metric: `d(a, b) = len(a) + len(b) - 2 * LCS(a, b)`
- Minimum pairwise insdel distance: `3`
- Size: **30** unique codewords (`0` conflicts, found independently by 4/4 Rust SA jobs in `1.7s`)
- Previous published lower bound (Houghten's table, `cosc.brocku.ca/~shoughten/insdel.html`): `29` (range `29-40`)
- Witness source artifacts: `D3_5_3_30-rust-rep1..4` (GitHub Actions run `#51546741305`)

## Author

Md Mushfiqur Rahim (Independent Researcher)
ORCID: `0009-0003-1021-685X`
