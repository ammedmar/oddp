# Suspension (question 5 of `open_questions.md`)

> **Frozen on 5 December 2026** (tag `notes-2026-12-05`, commit `a7c7688`). The live version, reviewed against the paper, is the Claude artifact https://claude.ai/artifact/1UwQH32UrgN89UkVroA3cc; edit that, not this file.

Scope: the construction of Theorem 15 (`st:predual-complete-comparison`), non-augmented, odd $p$, over $\mathbb F_p$, as in `main.tex` at commit `84026f0`, for any choice of representatives.
Labels are cited instead of numbers.
Write $\mu\colon\widehat W\to\Nat(p)$ for the linear dual of `eq:predual-complete-comparison` and $\Psi\colon\Nat^{\mathrm c}(p)\to\widehat W^\vee$ for that map itself.

**Summary.**
The left and right cones of $\Delta^n$ are, in the Frobenius coordinates `eq:predual-frobenius-columns`, the insertion of the empty face $\varnothing$ as a new first, respectively last, column (§2).
Since $\varnothing$ is the unit of $\Na^{\overline G}$ and $\xi_1$ is the product in low degrees, an inserted $\varnothing$ passes through $c_r$ as the inclusion of $(A_{\langle p\rangle}^{\circ r})_L$ as the lower $r$ blocks of $(A_{\langle p\rangle}^{\circ(r+1)})_L$, with the twist $\rho^{-1}$ on the left and none on the right (§3).
This block shift multiplies the weights of $\phi^{\circ r}$ by $m!$, and through `st:polygon-stabilization-dual` it is $e_q^\vee\mapsto\rho^{-m}e_{q+d}^\vee$ (§4).
The result (§5): for every $q\in\Z$, with $S_L$ and $S_R$ the suspensions of operations along the left and right cones,
$$
S_R\,\mu(e_{q+d})=\pm m!\,\rho^{m}\mu(e_q),\qquad S_L\,\mu(e_{q+d})=\pm m!\,\rho^{-m}\mu(e_q),
$$
with one global sign each, fixed by the normalization of $S_L$, $S_R$.
Since $2m\equiv-1\pmod p$, the twists are $\rho^{\mp1/2}$.
The constant $m!$ and the ratio $\rho$ between left and right are invariants; the common twist $\rho^m$ is removed by a chain automorphism of $\widehat W$, which gives the form of old Theorem 4.7 with $c=m!$ (§6).
A by-product (§7): $\mu(e_q)=0$ for $q<0$, for every choice of representatives, so Theorem 15 factors through the quotient $\widehat W\to W$ and the Tate part of $\widehat W$ gives nothing.
The constant $m!$ per suspension is the factor $(m!)^n$ of the classical normalization of the Steenrod operations (§8).

## 1. Suspension of operations

For a semisimplicial set $Y$, let $C_LY$ ($C_RY$) be the join of a new vertex with $Y$ on the left (right); these are functorial for semisimplicial maps.
The faces containing the new vertex span the relative chains, and removing the new vertex identifies them with $\susp\Na(Y)$, the augmented chains suspended, the empty face going to the new vertex.
With the conventions of the old paper, the left cone gives the left suspension (differential $-\partial$) and the right cone the right one.
An operation $\theta\in\Nat(p)$ preserves the relative cochains, by naturality for $Y\subset C_LY$, so it induces an operation on augmented cochains, natural for augmented semisimplicial maps.
Composing with $q$ of `eq:augmented-ordinary-chains` gives an ordinary operation, well defined because $\theta$ sends a vertex to a multiple of the $p$-fold tensor power of that vertex, which goes to $\varnothing^{\ot p}$ and is killed by $q^{\ot p}$.
This defines graded maps $S_L,S_R\colon\Nat(p)\to\Nat(p)$ lowering the degree by $d$, commuting with the action of $G$, which permutes the inputs.

On $\Delta^n$, $S_L\theta$ is obtained from $\theta$ on $\Delta^{n+1}=C_L\Delta^n$ by keeping the terms $\sigma_1\ot\dots\ot\sigma_p$ in which every $\sigma_k$ contains the vertex $0$ and has another vertex, and removing the vertex $0$.
Dually, on the predual, $S_L$ is the map sending $\tau_1^\vee\ot\dots\ot\tau_p^\vee$ on $\Delta^n$ to $\pm(0*\tau_1)^\vee\ot\dots\ot(0*\tau_p)^\vee$ on $\Delta^{n+1}$, and similarly for $S_R$ with the new last vertex.

*Example.* The $p$-fold Alexander–Whitney product $\sum[0..i_1]\ot[i_1..i_2]\ot\dots\ot[i_d..n]$ has $S_L=S_R=0$: all factors contain $0$ only if $i_1=\dots=i_d=0$, and then $d$ factors become $\varnothing$.
This is the chain-level form of the vanishing of products on suspensions.

## 2. Cones in Frobenius coordinates

In `eq:predual-frobenius-columns` the column of a vertex $v$ is $S_v$, the set of inputs whose face misses $v$.
Every face of the cone contains the new vertex, so the cones act on the Frobenius coordinates by
$$
L(\susp^{-nd}a_0\ot\dots\ot a_n)=(-1)^n\susp^{-(n+1)d}\varnothing\ot a_0\ot\dots\ot a_n,\qquad R(\susp^{-nd}a_0\ot\dots\ot a_n)=(-1)^n\susp^{-(n+1)d}a_0\ot\dots\ot a_n\ot\varnothing.
$$
The empty-intersection condition is preserved.

*$L$ and $R$ are chain maps of degree $-d$.*
The vertical differential is the tensor differential, and $\varnothing$ is a cycle of degree $0$.
In `eq:predual-trace-faces` the deleted column $\varnothing$ has trace $0$, and every other term acquires the factor $-1$, because $n$ increases by one and $|\varnothing|=0$; the sign $(-1)^n$ compensates.

*$L$ and $R$ are the cones.*
In the original coordinates the cones, with the Koszul signs $(-1)^{\sum_k(k-1)(|\tau_k|-1)}$ (left) and $(-1)^{\sum_kk(|\tau_k|-1)}$ (right), $k=1,\dots,p$, commute with the vertical differentials, and through the sign tables of `degen.py` they agree with $L$, respectively $R$, up to a sign depending only on $n$ (`check_cone.py`, $p=3$, $n\le2$; $p=5$, $n\le1$).
Since the sign tables are themselves determined only up to one sign for each $n$, this is all such a test can show.
Both the cone, normalized as a chain map, and $L$ are chain maps that agree up to sign on each basis element, and the basis elements are connected by the differentials (the argument of §2 of `degeneracies.md`, extended across $n$ by the horizontal differential), so they agree up to one global sign.
Hence $S_L=\pm L^\vee$ and $S_R=\pm R^\vee$; the sign is a matter of normalizing $S_L$ and $S_R$ and is not fixed here.

*Through $\kappa$.*
By `eq:kappa-components`, $\kappa_{n+1}L=(-1)^{\binom{n+1}2+n}\susp^{-(n+1)d}\pi^{\ot(n+2)}(\varnothing\ot-)$, and $\binom{n+1}2+n\equiv\binom n2$; since $\pi$ fixes $\varnothing$,
$$
\kappa_{n+1}L(\susp^{-nd}a)=\varnothing\ot\kappa_n(\susp^{-nd}a),\qquad\kappa_{n+1}R(\susp^{-nd}a)=\kappa_n(\susp^{-nd}a)\ot\varnothing,
$$
where $\varnothing$ is the generator of degree $-d$ of $(A_{\langle p\rangle})_L\cong\susp^{-d}\Na\mathrm S(G)$, the bottom copy of $\k$, not the coaugmentation $\susp^{-d}z$.

## 3. The empty face through $c_r$

**The block inclusion.**
Recall that $\susp^{rd}(A_{\langle p\rangle}^{\circ r})_L$ is made of the copies $\susp^{jd}\Na\mathrm S(G)$, $0\le j<r$, counted from the bottom, with $\susp^{jd}\varnothing=\susp^{(j-1)d}z$.
Let
$$
\beta_r\colon(A_{\langle p\rangle}^{\circ r})_L\longrightarrow(A_{\langle p\rangle}^{\circ(r+1)})_L
$$
be the map of degree $-d$ that is the identity on the copies, $\susp^{jd}\sigma\mapsto\susp^{jd}\sigma$ for $0\le j<r$, and $\beta_0\colon\k\to(A_{\langle p\rangle})_L$ the inclusion of $\varnothing$.
Its image is the subcomplex of the lower $r$ copies, so $\beta_r$ is an injective equivariant chain map, isomorphic onto its image.
It adds a block at the top, while $\eta^\circ_r$ adds one at the bottom, so
$$
\eta^\circ_{r+1}\beta_r=\beta_{r+1}\eta^\circ_r,\qquad\xi_{r+1}(\id\ot\beta_r)=\beta_{r+1}\xi_r,
$$
the second because $\xi_r$ is defined copy by copy.
In particular the $\beta_r$ induce an injective chain map of degree $-d$ of $\St^\circ_L(A_{\langle p\rangle})$.
The same definition gives $\beta^W_r\colon(W_{\langle d\rangle}^{\circ r})_L\to(W_{\langle d\rangle}^{\circ(r+1)})_L$ and an injective chain map of degree $-d$ of $\St^\circ_L(W_{\langle d\rangle})$.

**$\varnothing$ is a unit for $\xi_1$.**
For every proper face $y$, $\varnothing\ot y$ and $y\ot\varnothing$ have degree $|y|\le d$, so by `st:binary-join-cap`
$$
\xi_1(\varnothing\ot y)=y=\xi_1(y\ot\varnothing)\quad\text{in the first block},
$$
and translating, $\xi_r(\varnothing\ot-)=\beta_r$.
(Checked against the recursion of `d:xi-one`, `check_insertion.py`.)

**Proposition A.** For $r\ge1$,
$$
c_{r+1}(\varnothing\ot-)=\beta_r\rho^{-1}c_r,\qquad c_{r+1}(-\ot\varnothing)=\beta_rc_r.
$$

*Proof.*
The first is `eq:corrected-splice-recursion` and the unit property: $c_{r+1}(\varnothing\ot x)=\xi_r(\varnothing\ot\rho^{-1}c_r(x))=\beta_r\rho^{-1}c_r(x)$.
For the second, $c_2(a\ot\varnothing)=\xi_1(a\ot\varnothing)=\beta_1(a)$, and inductively, by equivariance of $\beta$ and the compatibility with $\xi$,
$$
c_{r+1}(a\ot x\ot\varnothing)=\xi_r\bigl(a\ot\rho^{-1}\beta_{r-1}c_{r-1}(x)\bigr)=\beta_r\xi_{r-1}\bigl(a\ot\rho^{-1}c_{r-1}(x)\bigr)=\beta_rc_r(a\ot x).
$$
No Koszul signs arise: $c_r$, $\rho^{-1}$ and $\beta$ have even degree, and the suspensions are by multiples of $d$.
$\square$

The asymmetry is that of `eq:xi-initial-insertion`: the twist $\rho^{-1}$, fixed by $\rho^{-1}\notin F$ (`st:twist-straightening`), appears for the insertion on the left.

## 4. Through $\phi^{\circ r}$ and `st:polygon-stabilization-dual`

**Weights.**
$\phi^{\circ r}$ is $(m!)^j\phi$ on the $j$-th block counted from degree $0$, and $(m!)^{r-1}$ on the bottom copy of $\k$.
The copy $j$ counted from the bottom is the block $r-1-j$ counted from degree $0$, and $\beta_r$ keeps $j$ while $r$ increases, so
$$
\phi^{\circ(r+1)}\beta_r=m!\,\beta^W_r\phi^{\circ r}.
$$

**Twist.**
Under `st:polygon-stabilization-dual`, the generator of degree $-q$ of $\St^\circ_L(W_{\langle d\rangle})$, $q=jd+i$, is the copy of $e_{d-1-i}$ in the block $j$ counted from degree $0$, and goes to $\rho^{-\lceil q/2\rceil}e_q^\vee$.
The block shift sends it to the same copy in the block $j+1$, of degree $-(q+d)$, and $\lceil(q+d)/2\rceil=\lceil q/2\rceil+m$ since $d$ is even.
Hence $\beta^W$ is the chain map
$$
W^\vee\longrightarrow W^\vee,\qquad e_q^\vee\longmapsto\rho^{-m}e_{q+d}^\vee,
$$
and the same formula on $\widehat W^\vee$ after `eq:splice-to-complete-dual`, which sends $\susp^de_k^\vee$ to $e_{k-d}^\vee$.

## 5. The suspension identities

**Theorem B.** For every choice of representatives, on $\Nat^{\mathrm c}(p)$,
$$
\Psi\circ R=m!\,t\circ\Psi,\qquad\Psi\circ L=m!\,\rho^{-1}t\circ\Psi,\qquad t(e_q^\vee)=\rho^{-m}e_{q+d}^\vee.
$$
Dually, for every $q\in\Z$,
$$
S_R\,\mu(e_{q+d})=\pm m!\,\rho^m\mu(e_q),\qquad S_L\,\mu(e_{q+d})=\pm m!\,\rho^{-m}\mu(e_q),
$$
where $\rho$ acts on $\Nat(p)$ by permuting the inputs, and the signs are those of §2.

*Proof.*
On the summand $\susp^nL^p_{[n]}$, compose §2, Proposition A and §4, using that $\beta$ commutes with the structure maps $\eta^\circ$ and with $\rho$.
For the dual, with the action $(g\varphi)(x)=\varphi(g^{-1}x)$ of `ss:linear-duality`, the dual of $t$ is $e_{q+d}\mapsto\rho^me_q$ and the dual of $\rho^{-1}$ is $\rho$; then $S_L\mu(e_{q+d})=m!\,\mu(\rho^m\rho\,e_q)$ and $\rho^{m+1}=\rho^{-m}$.
$\square$

Equivalently, $S_L\circ\mu=S_R\circ\mu\circ\rho$, and $S_R\circ\mu=\pm m!\,\mu\circ t^\vee$ with $t^\vee$ the block translation of `eq:splice-to-complete-dual` twisted by $\rho^m$.

Theorem B was checked with all signs, for the whole composite (`check_insertion.py`: $p=3$, $n\le3$, two choices; $p=5$, $n\le2$, two choices; $p=7$, $n\le1$).
The implementation of $\Psi$ used there, with the signs of `eq:kappa-components` and the units of `st:polygon-stabilization-dual`, was first checked to be a chain map $\Nat^{\mathrm c}(p)\to\widehat W^\vee$ (`check_chain.py`: $p=3$, $n\le3$, two choices; $p=5$, $n\le2$; $p=7$, $n\le1$); this is also a check of Theorem 15 and of `st:polygon-stabilization-dual` in this range.

## 6. What is intrinsic

The automorphisms of $\widehat W$ of the form $e_q\mapsto u_qe_q$, $u_q\in R^\times$, are those with $u_{2j+1}-u_{2j}\in(N)$ and $u_{2j}-u_{2j-1}\in(T)$.
For powers of $\rho$ the second condition is empty, and the first forces $u_{2j}=u_{2j+1}$.
Since $d$ is even, $u_q=\rho^{-m\lfloor q/d\rfloor}$ is such an automorphism, and $\mu'=\mu\circ u$ satisfies
$$
S_R\,\mu'(e_{q+d})=\pm m!\,\mu'(e_q),\qquad S_L\,\mu'(e_{q+d})=\pm m!\,\rho\,\mu'(e_q),
$$
which is the form of old Theorem 4.7, $\mu\circ\mathrm S=c\cdot\mathrm S^{\ot r}\circ\mu$ and $\mu\circ\susp=c\cdot\rho(\susp^{\ot r}\circ\mu)$, with $c=m!$, as predicted there by the weights $(m!)^n$ ($\Psi_n=c^n\Psi^\infty\iota_n$).
So:

- the common twist $\rho^m$ depends on the units of `st:polygon-stabilization-dual` and can be normalized away, at the cost of units $\rho^{-\lceil q/2\rceil-m\lfloor q/d\rfloor}$ there;
- the ratio $S_L\circ\mu=S_R\circ\mu\circ\rho$ is independent of such reparametrizations, since $S_L$, $S_R$ and the automorphisms commute with $G$;
- the scalar $m!$ is invariant, since the augmentations of the $u_q$ are all equal.

The direction of $\rho$ in the old statement depends on its conventions for the action on duals, which differ from those of `ss:linear-duality`; only the form of the statement is compared here.

*Comparison with the surjection operad.*
By old `prop:suspensionunstable` (§8), the structure of `medina2021may_st` has right suspension constant $m!$ and left suspension $(m-1)!\sum_{i=1}^m\rho^{2i}$, which is not a unit multiple of a power of $\rho$ for $p\ge5$.
Here both suspensions are monomials, so the two structures differ at chain level for $p\ge5$; this matches the old corollary, now with a proof on the side of the new construction.
For $p=3$ both are monomials; comparing the twists requires matching the conventions for $\rho$ and the order of the inputs, which is not done here.

## 7. The negative part vanishes

**Lemma C.** For $r\ge2$ and any faces $a_0,\dots,a_{r-1}$, the component of $c_r(a_0\ot\dots\ot a_{r-1})$ in the top copy $j=r-1$ is a combination of $\susp^{(r-1)d}S$ with $S\subseteq a_0\cap\dots\cap a_{r-1}$.

*Proof.*
By `eq:corrected-splice-recursion`, $c_r=\xi_{r-1}(a_0\ot\rho^{-1}c_{r-1}(\dots))$, and the copy $r-1$ is reached only by the second block of $\xi_1(a_0\ot\rho^{-1}y)$, with $y$ a face in the copy $r-2$ of $c_{r-1}(a_1\ot\dots)$.
That block is nonzero only in degree greater than $d$, where by `st:xi-support` its faces satisfy $S\subseteq a_0\cap\rho\rho^{-1}y=a_0\cap y$.
For $r=2$, $y=a_1$; for $r>2$, $y\subseteq a_1\cap\dots\cap a_{r-1}$ by induction.
$\square$

On the ordinary predual $a_0\cap\dots\cap a_n=\varnothing$, so for $r\ge2$ the composite $c_r\kappa_n$ has no component in the top copy, which is the block $0$ counted from degree $0$ and gives exactly the generators $e_Q^\vee$, $-d\le Q<0$, of $\widehat W^\vee$.
For $r=1$, $a_0=\varnothing$, which goes to the coaugmentation of the next block, $Q=0$.
Hence:

**Corollary D.** $\Psi$ takes values in the subcomplex $W^\vee\subset\widehat W^\vee$ spanned by the $e_Q^\vee$ with $Q\ge0$, the dual of the quotient $\widehat W\to W$.
Dually, $\mu(e_q)=0$ for $q<0$, and Theorem 15 is a $G$-equivariant chain map $W\to\Nat(p)$.

Equivalently, $c_r\kappa_n$ lands in the image of $\beta_{r-1}$, so $\beta^{-1}\susp^dc\kappa$ is a degree-preserving map $\Nat^{\mathrm c}(p)\to\St^\circ_L(A_{\langle p\rangle})$ and the $\susp^d$ of `eq:predual-complete-comparison` disappears.
(Checked: no $Q<0$ occurs, $p=3$, $n\le3$; $p=5$, $n\le2$, two choices; $p=7$, $n\le1$, two choices; Lemma C on all tuples in the same range, `top_block.py`.)

Consequences.

- By Theorem B, $S_R\mu(e_k)=S_L\mu(e_k)=0$ for $0\le k<d$, in agreement with the example of §1; for $p=3$, $\mu(e_0)$ on $\Delta^1$ is $2\bigl([0]\ot[1]\ot[0,1]+[0]\ot[0,1]\ot[0]+[0,1]\ot[1]\ot[1]\bigr)$ up to sign (`negative.py`), a cyclic variant of the Alexander–Whitney product.
- Every $\mu(e_q)$ is, up to the unit $\pm m!\rho^{m}$, the right suspension of $\mu(e_{q+d})$, and $\lfloor q/d\rfloor+1$ suspensions kill it.
- This answers part of decision 3 of the README: the negative (Tate) part of $\widehat W$ gives nothing.
It also refines `aug_vs_non_aug.md`, where only $e_q$ with $q<-d$ were shown to go to zero, and the row of `recursive_vs_old.md` on the old vanishing of negative operations: that vanishing holds for the new construction, by Lemma C rather than by the factorization through $\susp^dW^\vee$.
- The role of $\widehat W$ is then only to make the block translation an isomorphism; on $W$ the statement of Theorem B uses the chain map $W\to\susp^{d}W$, $e_q\mapsto\rho^me_{q-d}$ for $q\ge d$ and $0$ otherwise.

## 8. Cohomology and normalization

For a cocycle $x$ of degree $n$, the cyclic permutation of $x^{\ot p}$ has Koszul sign $(-1)^{n^2(p-1)}=1$, so in cohomology the twists disappear and Theorem B reads
$$
\mu(e_{q+d})\bigl((\sigma x)^{\ot p}\bigr)=\pm m!\,\sigma\,\mu(e_q)(x^{\ot p}),
$$
with $\sigma$ the suspension isomorphism of the cone.
The classical normalization of the Steenrod operations divides $\mu(e_{(n-2i)d})(x^{\ot p})$ (and its Bockstein companion) by a constant $\nu(n)=\pm(m!)^n$ depending on $n=|x|$, exactly so that the operations commute with suspension.
Theorem B says that the construction has the expected factor $m!$ per suspension, so with this normalization it gives operations commuting with suspension up to sign; this is the stability input for decision 3 (identification with the Steenrod operations), together with the value of $\mu(e_0)$.
The signs of $\nu(n)$ were not compared.

## 9. For the paper

1. A proposition after Theorem 15: in Frobenius coordinates the cones are $L$ and $R$; Theorem B, with proof by Proposition A and §4, about half a page.
Proposition A needs only the unit property of $\varnothing$ (from `st:binary-join-cap`) and the block inclusion $\beta$.
2. Lemma C and Corollary D, which simplify Theorem 15 to a map $W\to\Nat(p)$; whether to keep $\widehat W$ in the statement is a decision.
3. Optionally, normalize the units of `st:polygon-stabilization-dual` as in §6 so that the right suspension has no twist.
4. The global signs of $S_L$, $S_R$ have to be fixed together with the conventions for the suspension of cochains.

## 10. Computer checks

Scripts in `notes/suspension/` (Python, over $\mathbb F_p$); they import `xi.py` and `phi.py` from `notes/degeneracies/`, with the seeds of `Model` there.

| Check | Script | Range | Result |
|---|---|---|---|
| $\Psi$ (with signs of $\kappa$ and units of Lemma 6) is a chain map to $\widehat W^\vee$ | `check_chain.py` | $p=3$, $n\le3$, seeds 0, 2; $p=5$, $n\le2$, seed 0; $p=7$, $n\le1$, seed 10 | holds |
| $\xi_1(\varnothing\ot y)=y=\xi_1(y\ot\varnothing)$; Proposition A; Theorem B for $\Psi$ | `check_insertion.py` | $p=3$, $n\le3$, seeds 0, 1 (with $\phi$ seed 2); $p=5$, $n\le2$, seed 0, and seed 3 with $\phi$ seed 1; $p=7$, $n\le1$, seed 10 | holds |
| cones in Frobenius coordinates; Koszul signs make them vertical chain maps; agreement with $L$, $R$ up to a sign depending on $n$ | `check_cone.py` | $p=3$, $n\le2$; $p=5$, $n\le1$ | holds |
| Lemma C on all tuples; no $Q<0$ in the image of $\Psi$ | `top_block.py` | $p=3$, $n\le3$; $p=5$, $n\le2$, seeds 0, 3; $p=7$, $n\le1$, seeds 0, 10 | holds |
| which $\mu(e_Q)$ are nonzero on $\Delta^n$; terms of $\mu(e_Q)$ | `negative.py` | $p=3$, $n\le3$; $p=5$, $n\le2$ | nonzero exactly for $0\le Q\le dn$ |

## 11. Open

1. The global signs in Theorem B, and their relation with the sign $(-1)^{q+\binom r2n}$ of old `prop:suspensionunstable` and with $\nu(n)$.
2. The relation between $\beta$ and the map $\iota$ of `aug_vs_non_aug.md`, which also shifts by one column; Corollary D suggests that on the image of $\iota$ the augmented map factors through $\beta$.
3. The comparison of the twists with `medina2021may_st` for $p=3$, after matching conventions (§6).
