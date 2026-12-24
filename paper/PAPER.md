# D3(5,3) >= 30: A Verified Best-Known Ternary Insertion-Deletion Code

**Md Mushfiqur Rahim**
Independent Researcher
ORCID: 0009-0003-1021-685X

## Abstract

We report a variable-length ternary insertion-deletion code with maximum word length 5 and minimum insdel distance 3 containing **30** codewords, improving the published lower bound of 29 (range 29-40) by 1 codeword. Witnesses were discovered independently by 4/4 parallel Rust simulated-annealing jobs (`d3_sa.rs`, `rustc -O`) in 1.7 seconds each (GitHub Actions run `#51546741305`).

## Definitions

For words `a, b` over `{0, 1, 2}`, `d_ID(a, b) = |a| + |b| - 2 * LCS(a, b)`. `D3(5, 3)` is the maximum size of a code over the 364 ternary words of length `<= 5` with pairwise `d_ID >= 3`.

## Method

Simulated annealing minimizing the number of conflicting pairs (`d_ID < 3`) for fixed target size `T = 30`, implemented in zero-dependency Rust (`d3_sa.rs`).

## Verification

Independent verifiers in `verifiers/` check uniqueness, alphabet `{0, 1, 2}`, length `<= 5`, and pairwise `d_ID >= 3`.

## References

1. S. Baker, R. Flack, S. Houghten, "Optimal Variable-Length Insertion-Deletion Correcting Codes and Edit Metric Codes", Congressus Numerantium 186 (2008), 65-80.
2. S. Houghten, live tables: https://cosc.brocku.ca/~shoughten/insdel.html
