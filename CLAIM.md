# CLAIM: D3(5,3) — 30 codewords (variable-length ternary insertion-deletion code)

**Claimed by:** Md Mushfiqur Rahim (Independent Researcher, GitHub: [MD-Mushfiqur123](https://github.com/MD-Mushfiqur123), ORCID: [0009-0003-1021-685X](https://orcid.org/0009-0003-1021-685X))

## The claim

A ternary code of **30 codewords** over `{0, 1, 2}`, all words of length <= 5, with minimum insertion-deletion distance **>= 3** between every pair. This improves the published lower bound of **29** (Houghten's live tables at `cosc.brocku.ca/~shoughten/insdel.html`, range `29-40`) by +1. This is a lower-bound claim; optimality is open.

## Priority chain

| When (UTC) | What |
|---|---|
| 2026-12-24 08:35 | Zero-dependency Rust SA solver `d3_sa.rs` committed (`e7df4b3`) in `covering-hunt-lab` |
| 2026-12-24 08:39 | `D3(5,3) >= 30` discovered independently by 4/4 Rust cloud jobs in `1.7s` (run `#51546741305`, artifacts `D3_5_3_30-rust-rep1..4`) |
| 2026-12-24 09:28 | Public repository `MD-Mushfiqur123/d3-5-3-30` created |

## Verification

Run the independent verifiers in `verifiers/` on the downloaded witness JSON:
```bash
python3 verifiers/d3_verify.py witness/D3-5-3-30.json 5 3
python3 verifiers/verify_indep_editdp.py witness/D3-5-3-30.json 3
```
