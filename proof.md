# Prescribing Sylow intersections in finite groups

PythonProgrammer77 with Codex

## 1. Statements

Take Sylow subgroups $P_i$ of a finite group $G$ for distinct primes $p_i$. Write $P^x=x^{-1}Px$ and $D_i(x)=P_i\cap P_i^x$. [Lisi and Sabatini, Conjecture A](https://arxiv.org/abs/2505.21222) ask for one $x$ making all $D_i(x)$ inclusion-minimal. We consider a stronger property. For **arbitrary** elements $y_i\in G$ we ask for $x\in G$ and $a_i\in P_i$ with
$$
 D_i(x)\le D_i(y_i)^{a_i}\quad\text{for every }i. \tag{1}
$$
Call this the prescription property when it holds for every such tuple. Choosing each $y_i$ to minimize the order of its intersection gives a common minimum by order, hence also by inclusion. The $a_i$ need not be the same.

**Theorem 1.** Every finite solvable group whose chief factors have dimension at most three over their prime fields has the prescription property. More generally, the property lifts from $G/N$ to $G$ if $N$ has a series of $G$-normal subgroups with elementary abelian factors of dimension at most three. No solvability hypothesis on $G/N$ is needed.

**Theorem 2.** Let $N$ be any nilpotent normal subgroup of a finite group $G$. Use bars for images in $G/N$. Suppose a given $\bar x$ satisfies
$$
 \bar P_i\cap\bar P_i^{\bar x}=O_{p_i}(G/N)\quad\text{for all }i.
$$
Then for every choice of the $y_i$ there is a lift $x$ of this very $\bar x$ with $D_i(x)\le D_i(y_i)$ for all $i$. Here all $a_i$ can be taken to be the identity.

The second theorem applies, in particular, to every nilpotent-by-odd-order group. More generally, it applies when $G/N$ is solvable and every quotient of **that quotient** has the property that each prime core occurs as an intersection of two Sylow subgroups. This follows by [Huang, Lisi, Rizzoli and Sabatini (HLRS), Theorem 1.1 and Corollary 1.2](https://arxiv.org/abs/2609.28403). Theorem 2 needs no such assumption inside $N$ or on $G$. For example, the group of signed permutation matrices on two letters acting on $\mathbb F_3^2$ has no free vector, and the semidirect product of the vector space by this group fails the two-Sylow condition at 2. Its quotient by the vector space is nilpotent. This example is HLRS Example 2.2. Theorem 2 also includes all metanilpotent groups, a case previously reported by aliuyar1234 in the [Left to Solve discussion](https://lefttosolve.com/p/arxiv-2505.21222).

The proof of Theorem 1 treats arbitrary systems of translated linear actions, even ones whose images together generate a nonsolvable group. The proof of Theorem 2 uses the stronger intermediate conclusion in the proof of HLRS Proposition 2.3. We give the arguments separately to make clear which parts come from that paper. The unrestricted conjecture remains open here.

## 2. An elementary abelian step

Let $V$ be a normal elementary abelian $r$-subgroup of $G$, written additively. Use bars for passage to $G/V$. Suppose first that for some $x_0$ we have
$$
 \bar P_i\cap \bar P_i^{\bar x_0}\le \bar P_i\cap\bar P_i^{\bar y_i}.
 \tag{2}
$$
If this holds only up to conjugation by elements of $\bar P_i$, lift those elements to $b_i\in P_i$ and replace $y_i$ by $y_i b_i$. Indeed $D_i(y_i b_i)=D_i(y_i)^{b_i}$.

For $p_i=r$ both Sylows contain $V$, so (2) gives actual containment for every lift $x_0v$. For $p_i\ne r$ denote by $R_i(g)$ the inverse image **inside $P_i$** of $\bar P_i\cap\bar P_i^{\bar g}$. Since $P_i$ projects injectively, this is a $p_i$-group isomorphic to the indicated intersection. In $V R_i(g)$ the groups $R_i(g)$ and $P_i^g\cap V R_i(g)$ are both Sylow $p_i$-subgroups. Thus they are conjugate by some $t_i(g)\in V$. For every $v\in V$,
$$
 D_i(gv)=R_i(g)\cap R_i(g)^{t_i(g)+v}=C_{R_i(g)}(t_i(g)+v).
 \tag{3}
$$
For the first equality, project the intersection to the quotient to see that it lies in $R_i(g)$. For the second, a member of $R_i(g)$ and its conjugate by an element of $V$ project to the same element, so if both belong to $R_i(g)$ they agree.

Put $R_i=R_i(x_0)$, so $R_i\le R_i(y_i)$. It suffices by (3) to find $v$ such that
$$
 C_{R_i}(v+t_i)\le C_{R_i}(w_i)^{c_i},\qquad c_i\in R_i,\tag{4}
$$
where $t_i=t_i(x_0)$ and $w_i=t_i(y_i)$. Indeed $C_{R_i}(w_i)\le D_i(y_i)$. We may work with the images in $\mathrm{GL}(V)$ because stabilizers pull back under the action homomorphisms and conjugating elements lift. Conditions (2) and (4) combine by multiplying the individual conjugators. In particular if both are exact containments we obtain exact containment upstairs.

This proves the lifting step without requiring the image of an intersection to equal the intersection of the images.

## 3. Nilpotent kernels

The following form of the linear tool is contained in the proof of HLRS Proposition 2.3, specifically its equation (2.1) with the arbitrary vectors retained.

**Lemma 3.** Suppose the $p_i$-groups acting on $V$ in (4) have pairwise commuting images and $p_i\ne r$. For any $t_i,w_i$ there is a $v$ satisfying (4) with every $c_i=1$.

**Proof.** We recall the determinant argument of HLRS. The images generate a direct product of coprime order to $|V|$. Split $V$ into isotypic components and work separately on each, projecting all vectors. On one component, pass to the endomorphism field $E$ of a simple constituent. The simple constituent is absolutely irreducible over $E$ by the density theorem. The component has the form
$$
 U_1\otimes_E\cdots\otimes_E U_k\otimes_E E^m
$$
after omitting trivial actions. This follows by taking the commuting matrix algebras of the direct factors. Their centers are scalar since together they generate the full endomorphism algebra on the constituent. Each is semisimple, hence a full matrix algebra over the finite field $E$. Each active $p_i$ divides $|E|-1$ by a central element of order $p_i$ acting as a scalar. Thus $k<|E|$.

Flatten a tensor along $U_i$ into a $d_i$ by $s_i$ matrix, with $d_i=\dim_E U_i$ and $s_i=m\prod_{j\ne i}d_j$. Its stabilizer in the $i$th group fixes all columns pointwise. If $d_i\le s_i$ for all $i$, require one full row minor of each translated matrix to be nonzero. Their product is a nonzero polynomial of degree at most $k$ in each coordinate. It has a nonzero value over $E$ by interpolation.

If $d_1>s_1$, the only possible large index, choose a full column rank $d_1$ by $s_1$ matrix $A$ whose column space contains that of the first flattening of $w_1$. Prescribe the first flattening of $v+t_1$ to be $AB$ with $B$ a variable square matrix of size $s_1$. Require $\det B\ne0$. For every other index the tensor with first flattening $A$ has full row rank in that index, since a nonzero annihilating functional there would give a kernel vector for $A$ by tensoring with other functionals. Select a corresponding minor in the translated tensor. Its top homogeneous part is nonzero by specializing $B$ to the identity before translation. Each entry of $B$ multiplies a pure tensor, hence contributes degree at most one to each determinant by the rank-one update formula. Including $\det B$, the product again has individual degree at most $k$. This gives the required vector, with the first column space containing the prescribed columns. Intersect stabilizers across components. $\square$

**Proof of Theorem 2.** Take a central series for $N$ with $G$-normal elementary abelian factors. Such a series follows by taking the elements of prime order together with the identity in a chosen primary component of the center of each successive quotient. Each step is characteristic in the remaining quotient of $N$.

Start with the prescribed $\bar x$ and lift down this series one factor $V$ at a time. Exact containment (2) holds at the start since every Sylow intersection contains the corresponding core. At each step the action on $V$ factors through $G/N$ by centrality. For every $i$ the group $R_i$ of Section 2 projects into $O_{p_i}(G/N)$, since its image is contained in the original quotient intersection. These cores commute pairwise. Lemma 3 supplies exact containment in (4), so the next lift still satisfies exact containment. This proves the result. $\square$

## 4. A three-dimensional linear theorem

**Lemma 4.** Let $V$ be a vector space of dimension at most three over a prime field $\mathbb F_q$. Let $R_i\le\mathrm{GL}(V)$ be arbitrary $p_i$-groups for distinct primes different from $q$. For arbitrary $w_i,t_i\in V$ there is a single $v$ satisfying (4).

**Proof.** Enlarge to dimension three by adding a trivial summand if necessary, then project the answer. For each odd prime it will suffice to give $v+t_i$ trivial stabilizer even in a Sylow subgroup of $\mathrm{GL}_3(q)$ containing $R_i$. We can choose unrelated bases at different primes. At 2 we shall allow the given stabilizer up to conjugacy. If some prime is absent, its constraint can simply be discarded.

For $q=2$ the odd primes are 3 and 7. A Sylow 3 fixes exactly two vectors and a Sylow 7 fixes only zero, so the two translates exclude at most three of eight points. Suppose from now on that $q$ is odd. Write $m_p$ for the $p$-part of an integer $m$.

### 4.1. The odd primes

Let $a=\omega(q-1)-1$, $b=\omega(q+1)-1$ and let $c$ count the prime divisors of $q^2+q+1$ that do not divide $q-1$. An upper bound for the total number of excluded vectors at odd primes is
$$
 U=a\big(q^3-(q-1)^3\big)
   +{\bf1}_{3\mid q-1}(q-1)_3^2(q-1)+bq+c. \tag{5}
$$
To see this, use the order $q^3(q-1)^3(q+1)(q^2+q+1)$.

* For odd $p\mid q-1$ the diagonal $p$-part is Sylow, except that for $p=3$ we also include a cyclic permutation of the three coordinates. Indeed $q^2+q+1$ has 3-part exactly three when $3\mid q-1$. Nonzero coordinates suffice except for that cyclic permutation. There, exclude also the vectors whose entries are all in one coset of the scalar 3-group. The first entry has $q-1$ choices, then each other entry has $(q-1)_3$ choices.
* For odd $p\mid q+1$ use the Sylow subgroup in the multiplicative group of the quadratic extension acting on a plane, fixing the remaining line. Only that line is excluded.
* Every remaining prime divides $q^2+q+1$ and acts through the multiplicative group of the cubic extension. Only the origin is excluded.

Translations preserve these counts.

### 4.2. The prime two

After translation put the origin at $-t_i$ for the prime 2. A Sylow 2-subgroup is the product of one in $\mathrm{GL}_2(q)$ and the 2-part on a line, by the group order. Take such a product containing the given 2-group $R$. Write $L$ for the projection of $R$ to the plane. We always take a nonzero line coordinate. Then any element fixing the vector is the identity on the line. It suffices to have the plane stabilizer in $L$ contained in an $L$-conjugate of the stabilizer of the prescribed plane component, since the conjugator lifts to $R$.

The number of admissible vectors is at least
$$
 B=\begin{cases}
 (q-1)^2 & q-1\text{ a power of two},\\
 (q-1)^2(q-1-(q-1)_2)& q\equiv1\pmod4,\ q-1\text{ not a power of two},\\
 (q-1)(q^2-1)/2 & q\equiv3\pmod4,\ q+1\text{ a power of two},\ q>3,\\
 (q-1)^2(q+1-(q+1)_2)&\text{otherwise}.
 \end{cases} \tag{6}
$$
The first bound just takes all nonzero multiples of the prescribed plane component, or of any nonzero vector if that component is zero.

For $q\equiv1\bmod4$ the monomial group with scalar entries in the 2-part of $\mathbb F_q^*$ is Sylow on the plane. Take both coordinates nonzero and in different scalar cosets. This gives trivial stabilizer and the second bound.

For $q\equiv3\bmod4$ identify the plane with $\mathbb F_{q^2}$. A Sylow group consists of the multiplicative 2-part and its coset times Frobenius $\sigma$, by comparison of orders. A nonzero $u$ can be fixed by only one nonidentity element, namely $u^{1-q}\sigma$. As $u$ varies the coefficient ranges uniformly over the norm-one group $T$ of size $q+1$. If $q+1$ has an odd divisor greater than one, avoid the 2-part of $T$. This gives the last bound.

Otherwise consider the set of $d\in T$ with $d\sigma\in L$. It is empty or a coset of $L\cap T$. If it misses any element then at least half the coefficients give trivial stabilizer, since $T$ is a 2-group. If it is all of $T$, then $T\le L$. Conjugation by $T$ varies the coefficient by all squares of $T$, so at least half the coefficients work for any prescribed nonzero component. A zero target adds no restriction. This proves (6). In this last case the construction allows at least half of the $q+1$ projective directions in the plane, with all nonzero multiples and every nonzero line coordinate.

### 4.3. Comparing the counts

For $q\ge53$ write $l=\log_3 q\le q/14$, by the inequality at 53 and differentiation. Then $a\le l$, $b\le l$ and $c\le3l$. When $q-1$ is a power of two, $U\le (q+3)l<(q-1)^2$. Otherwise $B\ge (q-1)^3/2$ and the extra term at 3 is at most $(q-1)^3/4$. Thus
$$
 B-U\ \ge\ (q-1)^3/4-(3q^2+2q)l>0,
$$
where the last inequality follows from $(1-1/53)^3/4>(3+2/53)/14$.

For the remaining odd primes other than seven, substitution into (5) and (6) gives the following positive differences.

| $q$ | $B-U$ | $q$ | $B-U$ |
|----:|------:|----:|------:|
| 3 | 3 | 29 | 16319 |
| 5 | 10 | 31 | 8547 |
| 11 | 456 | 37 | 34520 |
| 13 | 561 | 41 | 46196 |
| 17 | 238 | 43 | 59300 |
| 19 | 2679 | 47 | 61176 |
| 23 | 6200 |  |  |

### 4.4. Seven

In (6) we obtained at least four projective directions on the plane. Together with the remaining line each gives a distinct affine plane in the original space on which all points off two lines are admissible at 2. The only odd primes to handle besides the characteristic are 3 and 19. Work in translated Sylow 3 coordinates. At most three of our planes can be coordinate zero planes. Take another one. Two coordinate functions restrict to independent affine coordinates $x,y$ on it, and the third is $z=ax+by+c$ with $(a,b,c)\ne(0,0,0)$.

There are 18 ordered pairs $x,y$ of nonzero entries with opposite quadratic characters. For any such pair with $z\ne0$, the Sylow 3 stabilizer is trivial since the scalar 3-group consists of the squares. We must avoid the two exceptional lines from the 2-condition and possibly the line $z=0$. Each line covers at most three of these 18 pairs unless it has the form $y=mx$ with $m$ nonsquare, in which case it covers six. Indeed this is immediate for vertical lines, and for $y=mx+b'$ with $b'\ne0$ the ratios $y/x$ are distinct for distinct nonzero $x$.

Consequently at least three points survive unless the three removed lines are exactly the three nonsquare slopes. In that case $c=0$ and $a,b\ne0$. For at least one square $s$ the value $a+bs$ is nonsquare. It cannot be zero since $-a/b$ is nonsquare. If all three values were squares, the affine map would permute $1,2,4$ and summing would give $3a=0$, a contradiction. The six nonzero points with $y=sx$ now work since $z/x$ is nonsquare and they avoid all removed lines. In either case more than one point survives. The prime 19 excludes a single point. This proves the lemma. $\square$

**Proof of Theorem 1.** Starting in $G/N$ with (1) for the image targets, apply Section 2 and Lemma 4 successively down the series. For a solvable group take $N=G$ and a chief series. $\square$

The small calculations are reproducible with **check.py**. Besides the table, it checks all 342 nonzero affine expressions for the third coordinate over $\mathbb F_7$ against all 1,540 pairs of lines. The minimum number of points with nonzero coordinates of mixed quadratic character outside those lines is six.
