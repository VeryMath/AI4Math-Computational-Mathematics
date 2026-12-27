# A family missed by vertex deletion

For a Hamilton cycle and a nonempty proper vertex set S, removing S leaves at most
|S| path segments. Edges outside the cycle can only connect them. Thus
c(G−S)≤|S| is necessary. If at least half the vertices are removed, the remaining
vertex count already gives this bound. The checker examines smaller sets in order
and saves the first violation. Passing the test alone gives no Hamilton cycle.

There is a separate obstruction. Both edges of any degree-two vertex must appear
in a spanning cycle. Three such neighbors force three cycle edges at their common
neighbor, exceeding its cycle degree.

## Construction

`forced_family(k,r)` builds a clique A on vertices 1,…,k for k≥3, adds a vertex
v=0 and a vertex bᵢ=k+i for each i. Add paths v–bᵢ–i and the extra edges v–i for
1≤i≤r, where 0≤r≤k. Vertex v has k forced neighbors. No graph in this family has
a Hamilton cycle.

It suffices to check the deletion inequality for r=0 because adding edges cannot
increase the component count. If v is removed and the clique survives, the only
extra components are surviving bᵢ whose corresponding clique vertices were
removed, giving at most 1+|S∩A|≤|S| components. If v and all of A are removed,
at most k vertices remain. If v survives, the graph has at most two components,
one containing v and the other containing the surviving clique if separate.
Two components require S to intersect all k disjoint pairs {i,bᵢ}. One component
always meets the inequality for nonempty S.

## Scope

For k=3, r=0,1,2,3 the graphs are isomorphic to atlas numbers 580, 697, 808,
916 respectively in NetworkX 3.7. These four helped identify the forced-edge
rule. The Petersen graph is a separate failure case for the two rules together.
The script counts spanning cycles by completing simple paths from one fixed
vertex, dividing by two for reversal, and comparing with NetworkX simple cycles.
Both algorithms can have exponential cost. The script limits single-graph checks
to 10 vertices and the atlas to 7. The construction itself is unrestricted.
