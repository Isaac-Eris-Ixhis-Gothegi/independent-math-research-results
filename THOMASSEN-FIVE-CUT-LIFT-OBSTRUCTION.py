"""Thomassen DCC: a scoped five-cut exact-trace lifting obstruction (2026-12-10).
Run: python3 verify.py  (standard library only).

Both graphs are simple connected cubic snarks of girth five. A genuine cyclic
five-cut has retained shore {0,...,6}. Replacing the other shore by the path
7-8-9, with the seams below, gives Petersen. A lift must preserve precisely
the retained edges on the cycle and the used seam indices. Nineteen of
the 20 reduced dominating cycles admit such a lift; one does not.

For the failing cycle only seams 0 and 1 are active. Old seam endpoint 18
must be visited because its retained neighbor 3 is outside the cycle.
Its only old neighbors are the two active endpoints 19 and 7. The old path
would have to be 19-18-7, leaving (8,10) undominated.

For this fixed retained shore and port labelling, the same configuration
forces a cyclic 4-cut in any c4ec host with a cyclic old shore: include
retained vertices 0,1,3,5,6 and old vertices 19,7,18 (or their corresponding
ports). This contains the retained 5-cycle 0-1-6-3-5-0. Its boundary has
at most four edges: two retained edges and at most one old exit from each
of the two active endpoints. No seams cross. The complement has at least
four vertices, so if it were a forest its cubic boundary would be at least
six. Thus both sides contain a cycle, and c4ec forces equality. This only
excludes this particular obstruction from c5ec, not every failure mode.

This is not a counterexample to the DCC, to existential lifting, or to
universal lifting restricted to c5ec. No minimality or priority claimed.
Provenance: witness found by ChatGPT background research; independent
enumeration and structural implication by ChatGPT, in Isaac's DCC project.
Related-work check (2026-12-10, limited): Broersma et al. contractible
subgraphs (author PDF
https://home.zcu.cz/~ryjacek/publications/files/062.pdf);
Macajova–Rajnik, https://arxiv.org/abs/2107.09756, provides completion
results, not the trace-lifting property tested here.
"""
from itertools import combinations

def edge(a,b): return tuple(sorted((a,b)))

old = {(0,1),(2,4),(0,5),(2,5),(3,5),(1,6),(3,6),(4,6),(1,7),
       (8,10),(9,10),(7,11),(11,12),(8,13),(2,14),(10,14),(11,14),
       (8,15),(12,15),(9,16),(12,16),(13,16),(4,17),(9,17),(15,17),
       (3,18),(7,18),(0,19),(13,19),(18,19)}
A = set(range(7))
inside = {e for e in old if set(e)<=A}
olds = [(0,19),(1,7),(2,14),(3,18),(4,17)]
news = [(0,9),(1,7),(2,7),(3,8),(4,9)]
new = inside | set(news) | {(7,8),(8,9)}

def adj(n,E):
    nbs=[set() for _ in range(n)]
    for a,b in E:
        assert 0<=a<b<n
        nbs[a].add(b); nbs[b].add(a)
    return nbs

def comps(n,E):
    g=adj(n,E); unseen=set(range(n))
    while unseen:
        st=[unseen.pop()]; C=set(st)
        while st:
            p=st.pop(); more=g[p]&unseen
            C.update(more); unseen.difference_update(more); st.extend(more)
        yield C

def cycles(n,E):
    g=adj(n,E)
    def dfs(s,p,seen):
        for w in g[p[-1]]:
            if w==s and len(p)>2 and p[1]<p[-1]: yield p
            if w>s and w not in seen: yield from dfs(s,p+(w,),seen|{w})
    for s in range(n): yield from dfs(s,(s,),{s})

def odd(n,E):
    g=adj(n,E)
    def match(S):
        if not S:
            yield set(); return
        a=min(S)
        for b in g[a]&S:
            for M in match(S-{a,b}): yield M|{edge(a,b)}
    # In a cubic graph, a 3-edge-coloring is equivalent to a perfect
    # matching whose complement consists entirely of even cycles.
    return min(sum(len(c)%2 for c in comps(n,E-M)) for M in match(set(range(n))))

def cyclic_cut(n,E,k):
    for cut in combinations(E,k):
        H=E-set(cut)
        if sum(sum(set(e)<=C for e in H)>=len(C) for C in comps(n,H))>=2:
            return True
    return False

def inspect(n,E,tot,dc,cyc):
    assert len(list(comps(n,E)))==1 and all(len(t)==3 for t in adj(n,E))
    cs=list(cycles(n,E))
    assert min(map(len,cs))==5 and len(cs)==tot and odd(n,E)>0
    assert not any(cyclic_cut(n,E,k) for k in range(cyc))
    assert cyclic_cut(n,E,cyc)
    ds=[c for c in cs if all(a in c or b in c for a,b in E)]
    assert len(ds)==dc
    return ds

def trace(c,seams):
    E={edge(a,b) for a,b in zip(c,c[1:]+c[:1])}
    return frozenset(E&inside),tuple(i for i,e in enumerate(seams) if e in E)

assert {e for e in old if len(set(e)&A)==1}==set(olds)
assert {0,1,6,4,2,5}<=A and {8,10,9,17,15}.isdisjoint(A)
assert all(edge(a,b) in old for c in [(0,1,6,4,2,5),(8,10,9,17,15)]
           for a,b in zip(c,c[1:]+c[:1]))
source=inspect(20,old,1255,184,4)
reduced=inspect(10,new,57,20,5)
traces={trace(c,olds) for c in source}
bad=[c for c in reduced if trace(c,news) not in traces]
assert bad==[(0,5,2,4,6,1,7,8,9)]
assert trace(bad[0],news)[1]==(0,1)
assert adj(20,old)[18]=={3,7,19} and (8,10) in old
print("PASS: 19/20 exact-trace lifts; both graph classes and the genuine 5-cut verified.")
