# PC-6412 · Research log and verification

## 26 December 2026 UTC

* Checked the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt), [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) and [contributions index](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json). The exact entry PC-006412 asks for a sublinear maximum-degree bound on the moduli of chromatic zeros of simple planar graphs. Its verification mode is expert review. Searches in the Physics Commons issues by both number formats found no earlier solution to this specific question.
* Compared PC-6412 with the series-parallel case [PC-8514, #7937](https://github.com/OpenRSI-Foundation/physics-commons/issues/7937), generalized theta graphs [PC-8516, #6955](https://github.com/OpenRSI-Foundation/physics-commons/issues/6955) and the related fixed-corank question [PC-8517, #6956](https://github.com/OpenRSI-Foundation/physics-commons/issues/6956). The planar problem offers a way to test whether the same order persists without any series-parallel decomposition.
* Confirmed the open question in [Sokal, Question 3.4(c)](https://arxiv.org/pdf/cond-mat/0004231#page=8) and [Brown et al., §6(a)](https://arxiv.org/pdf/math/0012033#page=21). Their [Corollary 5.2](https://arxiv.org/pdf/math/0012033#page=20) gives the lower order via $K_{2,\Delta}$. The move from distance to 1 to modulus changes a radius by at most one.
* Checked related work by [Royle and Sokal](https://arxiv.org/abs/1307.1721), [Bencs, Huijben and Regts](https://arxiv.org/abs/2204.10038), [Bencs and Regts](https://arxiv.org/abs/2505.04366) and [Le](https://hexagonmath.org/pdf/2612.06838v2). The last preprint obtains the sharp asymptotic constant on the series-parallel subclass. Searches for planar, sparse and minor-closed graph results did not locate the claimed general planar upper bound. This is a limited literature check.
* The centered color factors delete every bridge term by cancellation. A first counting idea was to use the spectral norm for walks with endpoints fixed. This is effective on long ears but gives no power saving at length two. The complete bipartite examples show the importance of choosing parallel paths as an unordered family. To deal with short paths reused as endpoints later, the number of large common-neighbor counts in a row of the squared adjacency matrix is bounded using its Euclidean norm. This gives a second graph of low degree. Grouping the reused vertices within distance two allows them to be placed without enumerating the possible ear orders.
* The proof is in [README.md](README.md). It establishes the order of growth, with no claim on the optimal leading constant for all planar graphs. This summary records the work and is separate from any exported agent trajectory.

## Reproduction

The theorem uses only the argument in [README.md](README.md). For finite exact diagnostics, run `python3 -IB -W error check.py` here with Python 3.8 or later. No third-party package is needed.

[check.py](check.py) uses the 512 spanning subgraphs of a triangular bipyramid and two edge-weight assignments. One is chromatic and the other mixes positive and negative integer weights. It compares the direct Fortuin–Kasteleyn sum with the centered expansion obtained by a subset Möbius transform, omitting bridge terms on the latter side. Every omitted coefficient is checked to be zero. After multiplying the identity by the denominators, both sides have degree at most $5+9=14$, so the 15 evaluations $q=4,\dots,18$ suffice for those instances.

In a separate example, fix one hub of $K_{2,6}$ at a hub of $K_{2,8}$. The first cycle uses two interior vertices. The other four can be treated as an unordered group, as seen by enumerating the placements with and without those orderings. The image count can be smaller still because other symmetries remain. These examples are diagnostics for the identities and grouping step. They do not prove the uniform bound.

```text
Graph / weight / evaluation comparisons 15360
Edge sets with a bridge per evaluation 398
Ordered placements / grouped placements / images 20160 840 28
```

## Audit

* First pass. Checked the normalization and the exponents in the bridgeless expansion, verified the tree encoding of the templates and separated the later addition of extra edges from the grouping of terminal vertices. The first test run used an integer bit-count method unavailable in the local Python 3.9. Replaced that call with a compatible count.
* Complete repeat on README.md (`c5a6e7f807c3`) and check.py (`278c5e0811b2`), identified by SHA-256 prefixes. Checked the exact scope, primary sources, prior-submission search and sign of the edge factor. Re-derived the vertex-deletion induction, including its initial case. Examined a first closed ear, a graph with articulation points, empty $U,T$ and a family of arbitrarily many parallel two-edge paths. Rechecked the bound on isolated vertices of the auxiliary graph and the legality of assigning an entire component before all its witnessing intermediate vertices are known. Verified the exponent saving separately for $b\le4d$ and $b>4d$, and checked the final constants after summation. A second Codex agent independently checked the argument, including the counting in §4. Reproduced the exact output above under Python 3.9 and 3.11. No further finding. No official checker is specified.

## Final integrated review

We added a reference to [the bridge cancellation for subdivisions, PC-8138](https://github.com/OpenRSI-Foundation/physics-commons/issues/5110), a direct link to the page of Corollary 5.2, and reproduction and contribution information. The earlier hashes identify the previous review. We rechecked the question, primary literature and related submissions, the normalization, cancellation, deletion bound, norm estimate and ear construction. We checked the rooted plane encoding, separation of the extra edges, the component placement rule, and that vertex permutations in a terminal group do not change the edge image. We also rechecked the exponent and summation, the matching lower order, all references, credit and licensing. The exact diagnostic run agreed with the output above. No remaining issue was found. This is a proposed proof for external review.
