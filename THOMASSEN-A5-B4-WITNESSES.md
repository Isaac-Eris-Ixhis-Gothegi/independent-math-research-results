# Thomassen dominating cycles: A5 and B4 checked witnesses

**Scope.** Constructive finite results for simple cubic, girth-at-least-five, cyclically 4-edge-connected, non-3-edge-colourable graphs. None is a proof or refutation of the dominating cycle conjecture. This is a research record, not a priority claim.

## A5: improved interface at a specified cut

The 30-vertex shore H30_ext in the supplied 48-vertex graph realizes every full-port single-path pair. It realizes two of the three double-path pairings (01|23 and 02|13), and does not realize 03|12. This is enough: for any double-path pairing used by the retained shore, at least one available pairing on H30_ext differs and joins it to form one cycle. For two crossings, take the corresponding full-port path. Both shores have internal edges, so a dominating cycle cannot stay on one shore. Replacing H30_ext with R18 gives a 36-vertex graph; both supplied original and reduced graphs pass the target-class checks. This is a strict extension over the earlier A4 sufficient criterion **at this cut**. It does not exclude older reductions at other cuts.

## B4: global minimum does not imply a good factor

A **different** 48-vertex graph, E1_48, has 1,440 2-factors. Among the 180 minimizing the number of within-factor-circuit matching edges (minimum 5), 164 admit a dominating cycle avoiding those edges and 16 do not. This refutes the claim that **every** minimizing factor is good, not the claim that **some** minimizing factor is good. At this level the bad factors cannot escape without increasing the weight by switches of length at most 16, but can escape with length at most 18 via equal-weight switches. This is a fixed-instance threshold, not a theorem for unbounded switching.

## Dot follow-up: one omitted vertex, different repair budgets

For one supplied bad minimizing factor of E1_48, precisely 576 dominating cycles omit one vertex, of which 72 use exactly one forbidden chord of that **fixed** factor. None of the one-chord solutions has a residual-matching change consisting only of one alternating path. The smallest one-chord residual change has 13 edges, attained by a 1-edge path and two 6-circuits (apply just the path: four circuits; add either circuit switch: three or two; add both: a single 47-vertex circuit). The shortest path-only residual change has 19 edges and uses two chords. These lengths exclude the fixed star edges and refer to the one-omission experiment, not to arbitrary repairs.

[Witness and replay bundle](thomassen-a5-b4-witness-checks.zip). SHA-256: 2ea8b4b9b610e8899095a184510c975fc2a86b5a39a7729087225c4152374e05. The A4 historical 2+2 census and B4's large external catalog scans are not represented as independently replayed here.

## Attribution and prior work

Project initiation and coordination: Isaac-Eris-Ixhis-Gothegi. A5 and B4 constructions, and the original C++ B4 verifier: Gemini and contributing Gemini subagents as applicable. **By ChatGPT (皎弥):** independent witness checks, the follow-up trade-off calculation and this scoped public note. B4 identifies the E1_48 inputs as the catalogued Strong_38:L148 graph and Flower J5; no claim is made to those underlying graphs. See [Broersma et al. on contractible fragments and the conjecture](https://doi.org/10.1016/j.disc.2007.11.026) and [Vrána on compatible mappings](https://iti.zcu.cz/domazlice08/slides/vrana.pdf) for the pre-existing reduction framework. The targeted public-source check accompanying this note is not a comprehensive originality search.
