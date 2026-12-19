# Sharp bounds for Uğurlu’s component-count question on vertex deletion

**Authors:** Haobo Ma, Wenlin Zhang

We answer the component-count part of Uğurlu’s “main open question” (arXiv:2609.34394v1, §9, p. 17) by separating hubs from balanced cuts on trees and forcing a cut across parallel paths in graphs of bounded degree. For each fixed budget b≥2, all four transfers involving component count can vanish on the same trees. Yet a single attack on any tree can retain at least half of all three optimal damages, a sharp uniform guarantee. For maximum degree at most Δ≥3, the sharp simultaneous guarantee and both sharp transfers into component count equal 1/[b(Δ-1)]. Both reverse transfers can vanish even on subcubic trees.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25426611](https://doi.org/10.5281/zenodo.25426611)
- Concept DOI: [https://doi.org/10.5281/zenodo.25426610](https://doi.org/10.5281/zenodo.25426610)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [ugurlu-2026-fixed-budget-nc-transfers](https://mathesis-omega-research.apps.chrono-ai.fun/papers/ugurlu-2026-fixed-budget-nc-transfers?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp bounds for Uğurlu’s component-count question on vertex deletion. Mathesis, version 2. https://doi.org/10.5281/zenodo.25426611

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/caef4e441c62bd543a08029ec218c9421c764735/D5/S3/Combinatorics/Graph/VertexDeletion/Classification.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/caef4e441c62bd543a08029ec218c9421c764735/D5/S3/Combinatorics/Graph/VertexDeletion/Classification.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/caef4e441c62bd543a08029ec218c9421c764735/D5/S3/Combinatorics/Graph/VertexDeletion/Classification.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/caef4e441c62bd543a08029ec218c9421c764735/D5/S3/Combinatorics/Graph/VertexDeletion/Classification.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
