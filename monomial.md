# Simultaneous translated regular points for monomial groups

PythonProgrammer77 with Codex

This supplement to *Prescribing Sylow intersections in finite groups* treats some noncommuting actions in arbitrary dimension. We use the reduction in Section 2 of that paper.

Let $V=\mathbb F_q^n$. Suppose a finite list of groups $R_p$, one $p$-subgroup of $\mathrm{GL}(V)$ for each of several distinct primes $p$ different from the characteristic, acts by monomial matrices in a common basis. They need not normalize one another. Omit trivial groups. Put $s_p=(q-1)_p$ and $e_p=1$ if $s_p>1$, otherwise $e_p=0$. Set
$$
 b_p=e_p+
 \begin{cases}
 0 & \text{the permutation image is trivial},\\
 2s_p & p=2\text{ and the permutation image is nontrivial},\\
 s_p & p>2\text{ and the permutation image is nontrivial}.
 \end{cases}
$$

**Theorem.** If $\sum_p b_p<q$, then for arbitrary $t_p\in V$ there exists $v$ such that every $v+t_p$ has trivial stabilizer in $R_p$. In fact there are at least $(q-\sum_p b_p)^n$ such choices.

For instance over $\mathbb F_{19}$ this permits both the full monomial Sylow 2- and 3-actions together with up to three other permutation prime actions, in every dimension. Indeed $s_2=2$, $s_3=9$, and the costs are 5 and 10. The result imposes no restriction on the orders of the permutation images beyond being prime powers.

**Proof.** For each prime independently enclose the group in a Sylow subgroup of the monomial group. If its permutation image is trivial, use only the diagonal group. In the other cases, after a permutation and diagonal rescaling of the basis we can use a product of scalar groups of order $s_p$ extended by a Sylow $p$-subgroup of $S_n$. This is Sylow by the order formula for the monomial group. For $S_n$ use disjoint complete rooted $p$-ary trees with leaf counts given by the base-$p$ expansion of $n$. At each internal node the children can be cyclically rotated, independently at all nodes. Indeed the number of internal nodes is $\sum_{j\ge1}\lfloor n/p^j\rfloor$, so this gives the full $p$-part. The different primes can have completely different trees on the same coordinates.

At prime $p$ the label of a coordinate is its translated, rescaled value modulo the scalar group of order $s_p$. For $e_p=1$ forbid zero, costing one value per coordinate. Any further single forbidden label at a leaf costs at most $s_p$ values. Distinct translations and changes of basis at distinct primes cause no problem because each input coordinate still varies bijectively at each corresponding leaf.

A pattern means a labeled subtree modulo the permitted rotations at its nodes. We require every subtree to have trivial stabilizer for this permutation action. Recursively, it suffices that all children have trivial stabilizers and their patterns are not all equal, since their number is prime. This kills the permutation part. The remaining diagonal stabilizer is trivial by our treatment of zero.

Order the coordinates in a depth-first traversal of the binary trees, so each binary subtree is an interval. If there is no binary permutation action, use any order.

For an odd prime $p$, at every internal node distinguish the first two child subtrees to finish in this order. As the final leaf of the second child is assigned, require its histogram of leaf labels to differ from that of the first child. This excludes at most one label on that leaf. No leaf incurs this cost twice for the same prime. Indeed it is last in the second completed child but is not last in the node itself, since there is a third child. It cannot therefore be last in a child at a higher node. Two different histograms give different patterns.

For the binary trees we give a recursive rule that also avoids any list of at most two prescribed patterns with trivial stabilizer. Start at the root with the empty list. A forbidden internal pattern is an unordered pair of distinct child patterns. If two forbidden pairs have a common member, tell the first child to avoid the common member. Otherwise tell the first child to avoid one member of each pair. Recursively finish that child. Its actual pattern belongs to at most one forbidden pair. Tell the second child to avoid the actual first pattern and, if necessary, the other member of that one forbidden pair. The second child again has at most two exclusions. At a leaf the recursion forbids at most two labels. The resulting root pattern has trivial stabilizer and avoids the original list.

These instructions only depend on already assigned coordinates. Thus at each step at most $\sum_p b_p$ values are excluded. Counting the branches of this procedure proves the bound. $\square$

**Application to the Lisi–Sabatini conjecture.** Along a normal series one can freely interleave the small elementary abelian factors in Theorem 1 of the paper with elementary abelian factors of arbitrary dimension carrying common monomial actions satisfying the inequality above. To see this, take as $R_p$ the image on the factor of the Sylow subgroup for $p$ in the current quotient. The residual $p$-groups in Section 2 act through subgroups of these images. A trivial point stabilizer in the image is contained in any prescribed one, and pulling back preserves containment. The argument works also over extension fields when the actions are linear over the indicated larger field. This gives another sufficient condition for the prescription property.
