# PC-6412 · A sublinear bound for planar chromatic roots

**Proposed answer. Yes.** There is an absolute constant $K$ such that every finite simple planar graph $G$ of maximum degree at most $\Delta\ge2$ satisfies

$$
 P_G(q)\ne0 \quad\text{for}\quad |q|\ge K\frac{\Delta}{\log\Delta}.
$$

Thus the supremum in [PC-6412](https://openrsi.foundation/openrsi-physics/commons/p/PC-006412/) is $\Theta(\Delta/\log\Delta)$. The matching lower order comes from the planar graphs $K_{2,\Delta}$ by [Brown, Hickman, Sokal and Wagner, Corollary 5.2](https://arxiv.org/pdf/math/0012033#page=20). We do not optimize the constant.

The proof also covers the multivariate Potts partition function

$$
 Z_G(q,\mathbf v)=\sum_{B\subseteq E(G)}q^{c(B)}\prod_{e\in B}v_e
$$

for arbitrary complex weights $|v_e|\le2$, with $c(B)$ counting components on the full vertex set, including isolated vertices. Taking every $v_e=-1$ gives $P_G$.

The question appears in [Sokal, §3](https://arxiv.org/pdf/cond-mat/0004231#page=8) and [Brown et al., §6(a)](https://arxiv.org/pdf/math/0012033#page=21). An order-sharp bound for the series-parallel subclass is available in [*Chromatic roots of bounded-degree series–parallel graphs*](https://hexagonmath.org/pdf/2612.06838v2). The proof below treats arbitrary simple planar graphs. Its main step is a count of rooted bridgeless subgraphs. Length-two paths with the same ends must be counted as an unordered family. When their internal vertices are used again, large common-neighbor counts impose additional restrictions on where those vertices can go.

## 1. Expansion supported on bridgeless graphs

For $|q|\ge4$ put $w_e=v_e/(q+v_e)$ and normalize by

$$
 \Xi_G=\frac{Z_G(q,\mathbf v)}
 {q^{|V(G)|}\prod_{e\in E(G)}(1+v_e/q)}.
$$

For positive integers $q\ge4$, use independent uniform colors $\sigma_x$ in a set of size $q$. The identity

$$
 1+v_e\mathbf1_{\sigma_x=\sigma_y}
 =(1+v_e/q)\left(1+w_e(q\mathbf1_{\sigma_x=\sigma_y}-1)\right)
$$

gives

$$
 \Xi_G=\sum_{A\subseteq E(G)}\left(\prod_{e\in A}w_e\right)
 \sum_{B\subseteq A}(-1)^{|A|-|B|}
              q^{|B|-|V(G)|+c(B)} .
$$

Indeed $Z_G/q^{|V(G)|}$ is the expected product of the left sides, and each set of equality constraints on $B$ has probability $q^{c(B)-|V(G)|}$. Rational continuation gives the displayed expansion for complex $q$.

The inner sum factors over the nontrivial components of $A$. It vanishes if $A$ has a bridge, by pairing each $B$ missing that edge with $B$ plus the edge. Their exponents agree. Consequently $\Xi_G$ is a sum over unordered collections of vertex-disjoint connected bridgeless edge subgraphs $F$ with at least one edge. Each collection contributes the product of its component weights $a(F)$ from the expansion. We use only the vertices incident to an edge of $F$.

Writing $n=|V(F)|$, $m=|E(F)|$, the exponent for any subset of its edges is at most $m-n+1$, since adding edges cannot decrease the exponent. As $|w_e|\le4/|q|$,

$$
 |a(F)|\le 8^m |q|^{1-n}\le 8^{3n}|q|^{1-n}. \tag{1}
$$

We shall prove that at every vertex $o$

$$
 \sum_{F\ni o}2^{|V(F)|-1}|a(F)|\le1/2 . \tag{2}
$$

This implies nonvanishing by induction. Write $\Xi(S)$ for the sum on a vertex subset $S$, with $\Xi(\varnothing)=1$. For $o\in S$,

$$
 \Xi(S)=\Xi(S\setminus\{o\})+
 \sum_{o\in V(F)\subseteq S}a(F)\,\Xi(S\setminus V(F)).
$$

Inductively $|\Xi(T)/\Xi(T\setminus\{x\})|\ge1/2$ whenever $T$ is a smaller nonempty set and $x\in T$. Deleting the other vertices of $F$ one at a time bounds the ratio of the two smaller sums in this recurrence by $2^{|V(F)|-1}$. Thus $\Xi(S)/\Xi(S\setminus\{o\})$ is within $1/2$ of one. This proves the induction and the claim.

## 2. Two bounds in the host graph

Write $A$ for the adjacency matrix of $G$. Its Euclidean operator norm satisfies

$$
 \|A\|\le 2\sqrt{5\Delta}.
$$

Indeed every nonempty simple planar graph has a vertex of degree at most five. Repeatedly remove such a vertex, orienting its remaining edges outwards. The oriented adjacency matrix $D$ has row sums at most five and column sums at most $\Delta$. Cauchy–Schwarz in each row gives $\|D\|\le\sqrt{5\Delta}$, and $A=D+D^\top$.

First, the number of walks of length $l$ with both endpoints specified, possibly equal, is at most $(2\sqrt{5\Delta})^l$.

Second, define a graph $R$ on $V(G)$ by joining distinct vertices with more than $\Delta^{7/8}$ common neighbors in $G$. For each $x$,

$$
 \sum_y\left((A^2)_{xy}\right)^2\le\|A\|^4\le400\Delta^2 .
$$

Hence $R$ has maximum degree at most $400\Delta^{1/4}$. The number of vertices at distance one or two in $R$ from any given vertex is at most $C_0\Delta^{1/2}$ for an absolute $C_0$.

## 3. Rooted templates and ears

Take any $F$ from (2) and start with the vertex $o$. As long as some vertex of $F$ is missing, choose an edge from a present vertex to a missing one. It lies on a simple cycle of $F$ since $F$ has no bridge. Follow the cycle from this edge until the first return to the present vertex set. Add this path, called an ear. Both endpoints are old, possibly identical, and all internal vertices are new. Each step adds at least one vertex. An ear of length two has distinct endpoints because the graph is simple.

This gives a spanning subgraph $J$ of $F$ whose edge set consists exactly of such ears. To count all possibilities it suffices to do the following.

* Take one representative of each isomorphism type of such an abstract rooted simple planar graph $J$ on $n$ vertices. Fix **one** admissible ear sequence for this representative. No count of the possible orders of its ears is necessary.
* Count distinct images of $J$ as a subgraph of $G$, with its root at $o$.
* Add arbitrary extra edges of $G$ on those same vertices. This costs at most $2^{3n}$ choices by planarity.

Each $F$ is obtained at least once. Changing the admissible sequence for a fixed representative leaves its set of images unchanged.

There are at most $C_1^n$ rooted templates for an absolute $C_1$. Here is an encoding. Choose a plane embedding on the sphere and a rooted ordered spanning tree, picking a starting corner at the root. The tree is encoded by a traversal with $2(n-1)$ binary steps. A small regular neighborhood of the tree is a disc with $2(n-1)$ corners in traversal order. The remaining $h\le 2n$ edges are disjoint arcs in the complementary disc after truncation at this neighborhood. Specify the number of their ends at each corner by a weak composition of $2h$, and pair the ends in boundary order by a noncrossing matching. Each of these data has only exponentially many possibilities, by stars and bars and the parenthesis encoding of noncrossing matchings. The data recover the rooted graph, which proves the bound.

## 4. Counting the images of one template

An ear of length at least three is long. For an injective embedding of the template into $G$, call a length-two ear heavy if its two endpoints map to neighbors in $R$, and light otherwise. Fix a pattern of heavy and light choices. There are at most $2^n$ patterns.

Separate the nonroot vertices according to the ear introducing them.

* Let $D$ be all internal vertices of long and light ears.
* Let $U$ be the internal vertices of heavy ears that are used as endpoints of at least one later ear.
* Let $T$ be the internal vertices of the remaining heavy ears. Each has degree two in $J$.

Put $d=|D|$, $b=|U|$, $t=|T|$ and $i=d+b$. Thus $n=1+i+t$. The first ear is a simple cycle, so $d\ge2$.

### Long and light ears

When the endpoints have already been placed, a long ear with $l-1$ internal vertices has at most

$$
 (2\sqrt{5\Delta})^l
 \le C_2^{l-1}\Delta^{3(l-1)/4}
$$

possible placements, by §2 and $l\ge3$. A light ear has at most $\Delta^{7/8}$ choices of its internal vertex. Thus the product of these bounds for $D$ is at most $C_2^d\Delta^{7d/8}$, enlarging the constant if necessary.

### Heavy ears used later

Form an auxiliary simple graph $S$ on $\{o\}\cup D\cup U$, joining the two endpoints of **every** heavy ear, including those introducing $T$. In any admissible embedding, each edge of $S$ must map to an edge of $R$.

On $U$ join two distinct vertices when their distance in $S$ is at most two, allowing the middle vertex to lie outside $U$. Let $s$ count the isolated vertices of this new graph. We have

$$
 s\le 2d+(d+1)\le4d . \tag{3}
$$

Indeed each vertex of $U$ is used as an endpoint later. If it has no neighbor in $S$, it must be used by a long or light ear. There are at most $d$ such ears and at most two endpoints each. Any other isolated vertex of the new graph has a neighbor in $S$, necessarily in $\{o\}\cup D$. Distinct such isolated vertices cannot share a neighbor in $S$.

For each component on $U$ choose its earliest introduced vertex as representative. When its introducing ear is reached, place this vertex using at most $\Delta$ possibilities, since one of its endpoints is already known. At this time also place all other vertices of that component along a rooted spanning tree of the component. Each tree step has at most $C_0\Delta^{1/2}$ choices by §2. The image of the new vertex must be at distance at most two in $R$ from the previous image, even if a witnessing middle vertex has not yet been placed. We need only count possible endpoints of the step.

This order of placement is legitimate. Process ears chronologically, skipping a vertex of $U$ already placed, and defer all of $T$ until the end. At each ear both endpoints have been placed since no vertex of $T$ is ever used again. The early placement of some vertices of $U$ imposes no need to guess other future vertices. Ignoring any additional consistency and injectivity requirements can only enlarge the count.

At least $(b-s)/2$ vertices of $U$ are nonrepresentatives, since every nontrivial component of size $a$ contributes $a-1\ge a/2$. Consequently $U$ costs at most

$$
 C_3^b\Delta^{b-(b-s)/4}.
$$

Combining with $D$, the exponent saved relative to $\Delta^i$ is at least

$$
 \frac d8+\frac{(b-4d)_+}{4}\ \ge\ \frac{i}{40},
 \qquad x_+=\max(x,0).
$$

Thus $\{o\}\cup D\cup U$ has at most $C_4^i\Delta^{39i/40}$ placements with fixed root.

### Unordered parallel paths

The $t$ remaining vertices are grouped by their unordered endpoint pairs. Let the nonzero multiplicities be $m_1,\ldots,m_p$. Keeping one length-two path per pair and suppressing its internal vertex gives a simple planar graph on at most $i+1$ vertices, after discarding all other edges. Thus $p\le3(i+1)\le5i$.

Given the placements so far, the internal vertices within a group need only be chosen as an unordered subset of common neighbors. Permuting these vertices changes no edge of the image of $J$, since none is used later. Extra edges of $F$ are counted only **after** the image is fixed. The number of choices is at most

$$
 \prod_{j=1}^p\binom{\Delta}{m_j}
 \le\frac{\Delta^t}{\prod_j m_j!}
 \le\frac{(5i\Delta)^t}{t!}.
$$

The last step uses the multinomial theorem. For $t=0$ the bound is one.

## 5. Summation

For fixed $i,t$, the exponential costs in (1), (2) and §§3–4 are bounded together by $C^{1+i+t}$ for some absolute $C\ge1$. With $n=1+i+t$, the left side of (2) is therefore at most

$$
 \begin{aligned}
 C\sum_{i\ge2}
 \left(\frac{C\Delta^{39/40}}{|q|}\right)^i
 \sum_{t\ge0}\frac{(5iC\Delta/|q|)^t}{t!}
 &= C\sum_{i\ge2}
 \left[\frac{C\Delta^{39/40}}{|q|}
           \exp\left(\frac{5C\Delta}{|q|}\right)\right]^i .
 \end{aligned}
$$

Take $|q|\ge K\Delta/\log\Delta$ with $K\ge400C$. The bracket is at most

$$
 \frac CK(\log\Delta)\Delta^{-1/80}.
$$

This tends to zero and is uniformly bounded by $80C/K$ for $\Delta\ge2$. Choose $K$ larger if necessary to make the geometric sum including its prefactor at most $1/2$ and ensure $|q|\ge4$. This proves (2), hence the asserted zero-free region.

The factor $\exp(5C\Delta/|q|)$ arises from parallel two-edge paths. Counting those paths in order would remove the factorial in §4 and would lose the logarithmic improvement.

## Checks and credit

See the [research notes and comparison with previous results](log.md). The bridge cancellation also appears in the subdivision problem [PC-8138, #5110](https://github.com/OpenRSI-Foundation/physics-commons/issues/5110). The count by planar templates and ears in §§3–5 is the key additional estimate here.

Run the exact finite checks with Python 3.11 and its standard library.

~~~sh
python3.11 -IB -W error check.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
