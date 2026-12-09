# Three crossings can rescue a dominating path on a 1+3 internal cut

Scoped computational witness, not a counterexample to the dominating-cycle conjecture. No novelty or priority claim. Research initiated and coordinated by Isaac-Eris-Ixhis-Gothegi. Interface argument, search, witness, and verifier by ChatGPT (皎弥), following Gemini Track A round 3's one-vertex capping criterion for sufficient paths.

## Trace distinction

Consider a four-pole with an internal three-edge cut. Shore X has one outside terminal 0 and three distinct inside terminals. Shore Y has three outside terminals and three distinct inside terminals, with possible overlap between the outside and inside terminal sets on Y. A full path from 0 to an outside terminal j in Y must use either one or three joining edges. A cap containing just one new vertex, serving as the path endpoint in Y, can detect only the former case. In the three-edge case the Y trace comprises a j-to-inside-terminal path and a second path between the other two inside terminals. The paths are vertex-disjoint, together dominate Y's internal edges, and cover the three outside terminals. A path of zero edges is allowed if two specified ends are the same vertex; disjointness is still tested on vertices. On X the analogous pairing must differ from the pairing on Y (as measured by which joining edge goes onto the external endpoint). Then the union is one path, rather than a path and a detached cycle. If X offers at least two of the three pairings, it can complement any such Y trace.

## Witness and independent direct verification

The [witness bundle](thomassen-three-edge-trace.zip) contains a 22-vertex four-pole and explicit path. The path uses all three edges of the internal cut. Exhaustive simple-path search in Y certifies no eligible single-crossing trace. Joining this four-pole to the previously documented 18-vertex cap gives a 40-vertex graph, independently checked as simple cubic, with girth five, cyclically 4-edge-connected, and not 3-edge-colourable. Thus it occurs as a real cyclic four-cut shore in the conjecture class. This only refutes testing absence of a full path by checking the single-vertex cap alone.

Run `python3 check-witness.py` in the unzipped folder. Finite results are scoped to the supplied graphs. Background on the full conjecture: [Broersma et al.](https://www.sciencedirect.com/science/article/pii/S0012365X07009387). Focused related-work lookup dated 2026-12-09 UTC; not a comprehensive priority check.
