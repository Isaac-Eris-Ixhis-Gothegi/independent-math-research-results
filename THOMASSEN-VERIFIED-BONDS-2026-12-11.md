# Dominating-cycle results: bond compression and finite certificates

**Thomassen's dominating-cycle conjecture for snarks remains open: neither
proved nor disproved.** Here a snark is finite, simple, connected, cubic,
cyclically 4-edge-connected, of girth at least five, and not properly
3-edge-colorable. A dominating cycle is one simple cycle incident with
every original edge, not a collection of cycles. For the equivalent
line-graph question and open status see
[Kabela–Ryjáček–Vrána (2026), DOI 10.1002/jgt.70113](https://doi.org/10.1002/jgt.70113)
and the equivalence in [Broersma et al.](https://www.sciencedirect.com/science/article/pii/S0012365X07009387).

## Arbitrary finite order (Lean 4.36.0)

The source snapshot contains the complete checked Lean project, including
`Spec.lean`, the Lake dependency lock, and the modules through R13. No
original research archives, logs or unpublished test corpus are needed
by this Lean project. It has no `sorry`; the eight exported R13
declarations use only standard Lean axioms (`propext`,
`Classical.choice`, `Quot.sound`), not new problem-specific axioms.
A checked theorem with a hypothesis is not a proof of the hypothesis.

- `cubic_c4ec_hits_all_bonds_iff_hits_reducedBonds`: in any finite
  connected simple cubic cyclically 4-edge-connected graph, a given
  nonempty even original-edge set hits all bonds of size at least four
  iff it hits the compressed family. That family is the edge-neighborhood
  four-bonds plus the matching bonds with both induced shores connected,
  cyclic and bridgeless. Neither large girth nor non-3-edge-colorability
  is needed for this equivalence.
- The corresponding existence statement is connected directly to
  `SnarkDCC.HasDominatingCycle` by
  `cubic_c4ec_hasDominatingCycle_iff_exists_even_hitting_reducedBonds`.
  It does **not** assert the hitting set exists.
- `bridgeless_bond_kernel_not_subset_other_bond`: for a bond (B) with
  both shores bridgeless and a bond (C) with a different edge set,
  (K_B\not\subseteq K_C), where (K_B) is the space of even
  original-edge sets avoiding (B). This is not a claim about containment
  in a *union* of kernels, or about the two-vertex shore case.
- The eight declarations also include the bridge-split intersection,
  leaf contraction, the matching criterion for dual-bridgeless bonds,
  the even-set witness separating a non-cut edge, and a conditional
  ejection lemma. The last assumes connected output support; it is not
  a general switch-construction theorem.

## Replayed computations (finite scope)

| Test | Result and interpretation |
| --- | --- |
| Petersen | All 63 nonempty even sets: 181 bonds of size at least four, 21 reduced bonds, 20 dominating cycles; zero mismatch. Nine CLI negative controls test the released original-edge checker. |
| Bond compression, other classical graphs | Blanuša-2, Blanuša-1, Flower J5, Loupekine LP1 and LP2: respectively 6,102 / 6,623 / 23,997 / 55,543 / 57,088 large bonds and 53 / 52 / 106 / 128 / 128 reduced bonds. All even sets independently checked, zero mismatch; this row is a benchmark summary, not part of the bundled Petersen calibration. |
| Fixed 408-graph cohort, orders 36–108 | All 16,182,230 pairwise vertex-disjoint triples of original edges have a checked single dominating cycle containing them. No counterexamples or unresolved requests in this cohort; not a census of all snarks of these orders. The independent original replay used 18,765 witness queries, and the released replay used 18,651. Query counts depend on witness choice; the exhaustive request count does not. |
| 30 generated graphs | Exact edge resistance from UNSAT at (\rho-1) and a checked deletion/coloring at (\rho): 23 have (\rho\ge4), maximum seven. Each graph had a dominating-cycle witness in both original solver replays. A feasible cycle length elsewhere in the data is not a circumference upper bound. |
| 196-vertex ring | Exact circumference **176**, hence (176/196=44/49), with an explicit dominating 176-cycle; exact edge resistance **4**, with four disjoint uncolorable internal blocks and an original-edge deletion/coloring witness. This is not a DCC counterexample or a new shortness-coefficient record. |

The 20 larger adversarial graphs are not in the exhaustive-triple
denominator; their sampled runs had zero *finally unresolved* requests
after fallback, not zero primary solver timeouts (two replays saw 27
and 26 primary timeouts). Claims of all-stage zero timeout do not apply.

### Exact circumference proof for the released 196-vertex graph

The ring has two 34-vertex (H) modules and sixteen 8-vertex (B)
modules, in the order (HB^8HB^8), with two seam edges at each
interface. The script exhausts simple paths and disjoint pairs for
specified ports. The four capacities (one through path, two through
paths, a same-side path, and a pair of same-side paths) are
((32,30,31,32)) for (H), ((7,7,8,8)) for (B), with both through
pairings and all single port choices checked. The (H) table is
assembled by joining the exact local tables for its two 17-vertex halves
on the three internal edges, checking connection and ruling out an
internal circuit detached from the ports.

A cycle lying in one module has length at most 34. Otherwise all its
seam-intersection parities agree, by even degree in each module. Odd
parity means exactly one used edge per seam, so the upper bound is
(2\cdot32+16\cdot7=176); the included explicit cycle attains it.
For even parity with an unused seam the visited modules form an
interval, and only the two ends can gain a vertex over the odd-parity
capacity. Missing a module costs at least seven; if all modules are
visited, both (H) modules each lose at least one, offsetting both gains.
For even parity with all seams used, at most one module may have two
same-side paths, since two such modules split the cycle into separate
segments. If this exceptional module is a (B), its gain of one is
more than offset by the two (H) modules losing two each. If it is an
(H), there is no gain, and the other (H) loses two. With no exception
there is no gain. These cover all cases.

For cyclic 4-edge-connectivity, the same original-edge replay checks
that removing any edge pair leaves the graph connected and that all
bridges in the remaining graph split off a singleton. In a connected
cubic graph with no 1- or 2-edge cut, a connected shore of a 3-edge cut
is acyclic only if it is a singleton (sum the degrees over the shore).
The proof uses the block constructions of
[Máčajová–Mazák](https://arxiv.org/abs/1310.1042) as ingredients, not
their theorem as a claim of priority. See also
[Markström, Observation 4.1 and the Möbius-ladder discussion](https://arxiv.org/abs/1309.3870);
the finite 408-graph run is not a proof of a stronger conjecture.

## Offline replay and inputs

Once the dependencies are installed, the commands below do not fetch
data. A cold machine needs the pinned Lean/Mathlib packages and Python
wheels first; the bundle does not redistribute them. Use Python 3.12,
`networkx==3.6.1` and `python-sat==1.9.dev26` for the tested numerical
environment. For air-gapped Python setup one may use a previously
populated wheelhouse with
`python -m pip install --no-index --find-links /path/to/wheels -r requirements.txt`.
Do not interpret an install failure as a failed mathematical test.

```sh
sha256sum -c SHA256SUMS
python3 calibrate.py
python3 ring196.py
python3 resistance.py
python3 k3.py
(cd lean && sha256sum -c spec.sha256 && lake build)
```

Use the Lean toolchain locked in `lean/lean-toolchain` and populate
`lean/.lake/packages` from the exact `lean/lake-manifest.json` before
disconnecting. The build emits ordinary Mathlib module-system warnings
in some environments; compilation and printed axiom dependencies are
the relevant checks.

The default triple replay uses the **11 included generated graphs**.
For an authorized local copy of the other 397 input lines, concatenate
the 36-, 38- and 40-vertex girth-six cohorts (1, 39, 276 graphs),
then the first 50 rows of the frozen 42-vertex cohort, then the 31
44-vertex oddness-four graphs. See the
[House of Graphs snark datasets](https://houseofgraphs.org/meta-directory/snarks)
for public cohort context. The 42-vertex input is identified by
individual hashes, not assumed to be any arbitrary 42-vertex file.
`python3 k3.py your-397.g6 --cert-dir certificates` checks the complete
ordered hash list (bytes per line, with no trailing newline), verifies
every cycle against the original edges and optionally emits certificates.
The unbundled rows are not redistributed: provenance and permission
were not confirmed for the complete input set. This bundle alone cannot
reproduce the full 408-graph run.

`verify.py GRAPH CERT --graph-sha DIGEST` accepts a connected cubic
graph JSON `{"n":n,"edges":[[u,v],...]}` and a certificate with
`mode`=`cycle`, `bond`, or `reduced_bond` and `cycle_edges`.
A cycle may name `required_edges`; a bond requires `shore` and
`cut_edges`. The external `DIGEST` binds a compact JSON serialization
of the lexically sorted normalized original edges, as computed by
`edge_digest`. The checker recomputes the boundary, connected shores,
evenness and disjointness, and tests membership in the reduced family
only in `reduced_bond` mode. This tool is **not** a general five-gate or
seam-lift verifier. For the ring, the independent graph gates are checked
in `ring196.py`.

**Attribution:** Gemini produced the Lean project and generated benchmark
families; ChatGPT (皎弥) independently replayed the results and prepared
the original-edge checks, further exact 196-vertex analysis and public
reproducers. Isaac-Eris-Ixhis-Gothegi coordinated the collaboration and
publication. Classical graphs and cited reductions retain their
original attribution. No claim of priority or comprehensive novelty
check; no third-party license is asserted or changed.
