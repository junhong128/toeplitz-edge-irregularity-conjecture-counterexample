# Edge Irregularity Strength of the Third Power of a Path

### Target

Ali Ahmad, Martin Bača and Muhammad Faisal Nadeem, *On edge irregularity strength of Toeplitz graphs*, U.P.B. Scientific Bulletin, Series A 78(4) (2016), pp.155–162. [Publisher PDF, §4 Conjecture 1, p.161](https://scientificbulletin.upb.ro/static/pdfs/full15e_507690.pdf#page=7).

For every integer n≥5 with n≡1 (mod 4), the conjectured value is

    es(T_n⟨1,2,3⟩) = (3n−1)/2.

The [definition on p.156](https://scientificbulletin.upb.ro/static/pdfs/full15e_507690.pdf#page=2) assigns integers from 1 through k to vertices. Each edge receives the sum of its endpoint labels. All edge sums must be distinct. The minimum such k is es. Neither injectivity nor surjectivity of the vertex labeling is required. [Theorem 3.4 on p.160](https://scientificbulletin.upb.ro/static/pdfs/full15e_507690.pdf#page=6) makes the graph explicit. On vertices v₁,…,vₙ, the edges are precisely those pairs whose indices differ by 1, 2 or 3. The graph is the third power of the path. Theorem 3.5 gives the proposed value as an upper bound. Negating Conjecture 1 only requires one eligible n with a different minimum. A smaller feasible labeling suffices.

### Witness and all its edge sums

At n=9 the proposed minimum is 13. Label v₁ through v₉, in order, by

    2, 1, 5, 3, 9, 6, 10, 11, 12.

The sums in order of increasing first index within each edge length are

| index difference | sums |
|---|---|
| 1 | 3, 6, 8, 12, 15, 16, 21, 23 |
| 2 | 7, 4, 14, 9, 19, 17, 22 |
| 3 | 5, 10, 11, 13, 20, 18 |

There are 21 entries. They form exactly the integers 3 through 23 with no repetition. This establishes es≤12.

### Sharpness and extension

Every edge is part of a triangle, since it lies within four consecutive vertices inducing K₄. Equal labels at its endpoints would give the same sum on the other two edges of that triangle. Hence all edge sums lie between 3 and 2k−1. The count of distinct sums requires

    3n−6 = (n−1)+(n−2)+(n−3) ≤ 2k−3,

so k≥⌈(3n−3)/2⌉. In particular the nine-vertex labeling is optimal.

For n=9 the labels end in k−2,k−1,k and the sums fill 3,…,2k−1. Given these properties, append vertices labeled in order

    k+2, k+4, k+5, k+6.

Each new vertex contributes precisely three edges to its three immediate predecessors. Here are their sums after subtracting 2k.

| appended label | three offsets |
|---|---|
| k+2 | 0, 1, 2 |
| k+4 | 3, 4, 6 |
| k+5 | 5, 7, 9 |
| k+6 | 8, 10, 11 |

Thus every new sum appears exactly once from 2k through 2k+11. Old edges are unchanged. The last three labels are now k′−2,k′−1,k′ with k′=k+6, and the filled interval ends at 2k′−1. This proves by induction that for **every n≥9 with n≡1 (mod 4)**, the exact value is (3n−3)/2, one below the proposed value.

At n=5 a k=6 labeling would have to use all nine sums from 3 to 11. The extremes 3, 4, 10 and 11 respectively force label pairs {1,2}, {1,3}, {4,6}, {5,6}, since equal endpoints are impossible. Five vertices cannot carry all six labels. The labeling (1,3,4,5,7) gives sums 4 through 12, so es=7. This is the only admissible n at which the conjectured value holds.

### Relevance to an earlier author's follow-up

Ahmad, Nadeem and Gupta, [*On super edge-magic deficiency of certain Toeplitz graphs*, pp.516–517, Open Problem 2.6](https://dergipark.org.tr/en/download/article-file/499695#page=5), study the same residue. The super edge-magic deficiency is the least number of isolated vertices to adjoin so that, with N total vertices and q edges, a bijection of vertices and edges to 1,…,N+q puts 1,…,N on vertices and gives every edge plus its two endpoints the same total.

The original vertices in our constructions have distinct labels. This holds at n=5 and n=9, and each inductive step adds four distinct labels larger than every previous one. Adjoin k−n isolates, assign the unused labels through k to them, and let s be the smallest endpoint sum. An edge with sum w receives label k+q+s−w. The sums run consecutively from s through s+q−1, so the edge labels use exactly k+1,…,k+q and the total is constant. Conversely any super edge-magic extension forces distinct sums on original edges, hence N≥es. The resulting deficiency in this residue is 2 at n=5 and (n−3)/2 at all n≥9. This is a consequence of the same constructions, also unverified.


