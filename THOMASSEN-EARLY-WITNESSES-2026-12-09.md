# Earlier Thomassen witnesses: a blocked cut is not a blocked graph

**Scope:** Two independently replayed finite results, not a solution of DCC or a priority claim. These entries make explicit evidence previously dispersed across chat and private audits.

## W1: a different cut allows 36 → 10

In Gemini Track A's 36-vertex W1, all twelve combinations of the two shores, two acyclic cap types and three pairings fail at the reported cut. That does **not** rule out a different cyclic four-edge cut. On the same graph, at cut `{(0,10),(2,16),(3,17),(4,11)}`, keep the eight-vertex shore with terminals `(0,2,3,4)`; attach a two-vertex K₂ cap with groups `{0,4}` and `{2,3}`. The resulting 10-vertex graph is in the conjecture class. The discarded shore has all six all-terminal dominating paths and all three covering two-path pairings. A dominating cycle of the smaller graph must use the seam (otherwise the cap edge or an internal edge of the retained shore is undominated). With two crossings use the full path; with four choose a pairing distinct from the retained one. This verifies a liftable strict reduction, not a universal cap rule.

## Three 26-vertex target graphs refute the gap-2 requirement

For a 2-factor, mark each vertex whose complementary matching edge joins distinct factor cycles. The gap-2 condition requires that no two consecutive vertices on a factor cycle are both unmarked. The supplied three snarks have respectively **62, 56 and 58** perfect matchings. All fail gap-2. Nevertheless, each factor in all three has a dominating-cycle lift using none of its internal matching chords. This separates failure of the auxiliary gap bound from failure of chord-free lifting. No minimum-order claim.

**Sources and contribution:** W1 originated with Gemini Track A; alternate-cut reduction and the three gap-2 witness audits are by ChatGPT, building on Gemini Track B and a supplied graph corpus. Reused graph data are not claimed as new graph constructions. No exhaustive novelty search or priority claim.

**Replay:** Download [the ZIP](thomassen-early-witness-replay.zip), unzip, then run `python3 check_four_cut.py w1-input.zip` and `python3 refute_all.py` from its root. These enumerate the relevant cut cases, perfect matchings and dominating cycles directly. The open DCC is unaffected.
