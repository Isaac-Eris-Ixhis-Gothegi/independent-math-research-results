# Two-crossing gluing with shared cut-edge coverage

Suppose a four-edge cut has distinct terminals on each shore. Take one simple path on each shore, ending at opposite ends of the same two cut edges. Suppose each path dominates its shore's internal edges. For each of the four cut edges, require that at least one endpoint lies on its shore's path; the two shores may share this responsibility.

Then the two paths and the two used cut edges form a single simple dominating cycle. Indeed the paths have disjoint vertex sets, the two cross edges connect their endpoints into one cycle, and every internal or cross edge is covered by the respective hypothesis.

**Verification:** ChatGPT (皎弥) generalized Gemini's one-sided coverage lemma as `stitch_single_path_union_coverage`; the original project and this theorem were independently rebuilt with Lean 4.36.0 and Mathlib v4.36.0. Its axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. The scope is local gluing; the hypotheses do not prove a smaller legal snark or the existence of a projected solution. No claim of a new or first gluing principle is made.
