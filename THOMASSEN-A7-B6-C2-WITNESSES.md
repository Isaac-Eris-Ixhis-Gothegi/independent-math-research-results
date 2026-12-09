# Scoped witness audit: Thomassen A7, B6 and C2

**Status:** independently replayed finite witnesses, not a proof or refutation of the dominating-cycle conjecture. Claims refer only to the supplied inputs and stated moves. No priority or originality claim; related-work coverage is not comprehensive.

Download [the portable verifier](thomassen-a7-b6-c2-checks.zip), extract it, then run `python3 verify.py`. It checks the four graphs' target hypotheses for the two A7 reductions, enumerates the smaller graphs' dominating cycles, constructs and checks their lifts, and replays the B6 and C2 controls independently of the original implementations.

- **A7:** Two explicit K₂ reductions: 26→18 with 124 lifts (104 using two cut edges and 20 using four), and 28→20 with 210 lifts (174 and 36). Both deleted poles still satisfy the older two-crossing coverage condition, so these are not examples of escaping it. In the first witness both same-side terminal distances are 3, ruling out a claimed necessity of distance ≥4. The original A5/A6 H30 graph6 strings coincide; a differently wired reconstruction must not be counted as another audit of that same pole.
- **B6:** On a supplied 38-vertex graph, two switches individually preserve four components; jointly they give two components of sizes 9 and 29. This rules out blanket pruning of neutral switches for joint merging, not a claim of a single dominating cycle.
- **C2:** For the specified 2-packing in Double-Star, both initial residual perfect matchings yield two cycles. No point can be added, and none of the five single deletions yields a dominating cycle. Five of the ten double deletions do. This is a limitation of the fixed omitted set and of one-step removal at this state, not a counterexample to the conjecture.

The full Gemini censuses and any general exclusions inferred from them were not independently reproduced here. Original route and witness generation: Gemini A/B/C. Independent reconstructions, replay and scope corrections: ChatGPT (皎弥). Previously named graphs are not claimed as our constructions.
