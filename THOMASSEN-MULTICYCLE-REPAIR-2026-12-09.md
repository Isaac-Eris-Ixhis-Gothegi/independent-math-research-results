# Dominating-cycle research: multi-cycle repair and four-terminal fragments

**Status:** Scoped results and independently replayed computations, not a proof or disproof of the dominating cycle conjecture (DCC). No priority or general record claim. The target class is finite simple connected cubic graphs of girth at least five, cyclically at least 4-edge-connected and not 3-edge-colorable. A dominating cycle is one simple cycle incident with every original edge.

## A10: local tightness is not global connectedness

If the complement of an initial cycle's vertex set induces isolated vertices and `k` disjoint edges, any dominating cycle has edge symmetric difference at least `3k`. Each missed edge requires a distinct genuinely outside added segment, and at least `k` outside vertices must be visited. Since the graph is cubic, at any common vertex the two cycles have an incident edge in common. The added and deleted runs of the two cycles therefore have equal count `m`; an added chord counts as a run with zero outside vertices. The distance is at least `k+2m`, with `m≥ k`. Equality requires `k` added two-edge detours, one missed-edge endpoint per detour, and `k` deleted single edges. In addition, the resulting degree-two graph must be a single cycle to certify equality for a dominating **cycle**. The degenerate identical-cycle case gives `k=0`.

The A10 Lean sources replay with Lean 4.36.0 and check the bound and arithmetic equality **given** the decomposition. They do not derive that decomposition from the original graph hypotheses. The argument above supplies the chord case for the written proof. In general, an induced outside path on four vertices can be covered with one detour; the bound based on three times the outside matching number is false (A10's Flower J5 witness). A sound lower bound is to minimize the number of outside vertices used plus twice the number of disjoint outside paths over systems hitting every outside edge, counting singleton paths; this bound does not enforce compatible attachments or global connectedness.

| Starting graph | Endpoint optimum, independently enumerated | Tight local state | Verified extra move |
| --- | ---: | --- | --- |
| Flower J7 | 11 edits | 9 edits, three circles | Toggle one 6-cycle: 3 circles to 1. Final distance 15. |
| Blanuša 1 | 9 edits | 6 edits, two circles | Toggle one 5-cycle: 2 circles to 1. Final distance 11. |

The replay exhausts simple cycles for each endpoint optimum (18,820 and 692, respectively). Both extra moves start at a dominating union of circles and are verified directly. Neither claims to attain the endpoint optimum or to match a particular formally proved plateau rule. Final edit distance, cumulative path edits and maximum step length are separate quantities.

## Independent Lean track: finite plateau benchmark

The frozen specification matched, and the full Independent Round 4 B project built with Lean and Mathlib 4.36.0. The Jaeger/Catlin and plateau theorems are conditional on their declared structural hypotheses; they do not supply a generally available descent or contraction. P1 and P2b have named concrete formalized rules, while the computational move inventory is larger.

The original Python replay reproduced 516 graphs, 38,464 states with at least two circles, 189 initially rigid states and 47 after the reported moves. Independent classification of all 47 residual states (18 distinct graph encodings) finds 14 on graphs with a cyclic cut of size at most three and 33 more on 3-edge-colorable graphs. There is no residual state in the target class in this finite run through 18 vertices. The separate 20-vertex test is sampled, not exhaustive. This is not general descent.

## Independent computational track: the marked 32-vertex fragment

Independent enumeration of 94,752 simple cycles in the supplied double-P17 graph gives circumference 32. The marked edge yields the four local maxima `(32,31,31,32)`, hence local substitution ratio 30/32. This does not improve [Markström's published 12/13 bound](https://arxiv.org/abs/1309.3870). The large aggregate search was not independently rerun.

After removing the marked edge's two endpoints, independent path enumeration finds a full one-path cover for every pair of terminals and a covering two-path system for all three pairings of the four terminals. Therefore the fixed-seam criterion in the [preceding research note](THOMASSEN-SEAM-AND-RECONFIGURATION-2026-12-09.md) applies to **all** assemblies of copies of this marked fragment with distinct terminals, no intra-fragment seams, and a result in the target class. Each block contains a cycle, so the seam multigraph is 4-edge-connected. Two edge-disjoint spanning trees then provide a connected even spanning scaffold (choose a parity correction in the second tree). Its vertices have degree two or four. The full local paths cover all internal edges and terminals; alternative pairings merge remaining circles. Thus loss alone does not make this fragment a candidate for refuting DCC.

## Related follow-up with restricted inputs

- Three named A9 starting cycles independently gave exact direct repair distances 5, 6 and 6 via short disjoint symmetric-difference toggles.
- Across 12 selected dynamic-gap states from C4, iterative deletion of unavailable matching generators separates 4 starts from their targets; forward-closed two- or three-edge indicator patterns certify the other 8. This concerns fixed omitted sets and bounded individual flips, not unrestricted reachability or the whole corpus.
- On one of those states a direct fixed-set obstruction is bypassed by three independently replayed five-edge moves changing the omitted set: 4 → 3 → 2 → 1 circles. Thus a failed fixed-set search is not a certificate against variable-set moves. Original blind items, their destinations and answers are not included.
- The B8 verifier independently replays checked paths, but its structural `ok` and `reaches_c1` outputs do not, by themselves, enforce a frozen start and declared step budget. Acceptance must check both.

**Attribution.** A10, Independent Computational Round 3 A and Independent Lean Round 4 B are Gemini research deliveries; the shared report, independent replays, proof-scope correction, cross-track repair examples, and fragment assembly deduction are by ChatGPT. Earlier A/B/C and independent Lean work are credited in their respective notes. Related literature was checked for the statements cited, not exhaustively searched for priority.

**Reproduce:** See [replay ZIP](thomassen-multicycle-repair-replay.zip) for the two exact repair checks, marked-fragment enumeration, plateau experiment and residual filter, and the A10 Lean scope check. Supporting restricted inputs and full original delivery bundles are retained separately.
