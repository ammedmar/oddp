# Degeneracies (question 2 of `open_questions.md`)

> **Frozen on 5 December 2026** (tag `notes-2026-12-05`, commit `a7c7688`). The live version, reviewed against the paper, is the Claude artifact https://claude.ai/artifact/PjFF3h1wSQ2bqvScYm5uBA; edit that, not this file.

Scope: the new construction (Theorem 15, `st:predual-complete-comparison`), non-augmented, odd $p$, over $\mathbb F_p$, as in `main.tex` at commit `32c3964`.
The old construction is treated only in §8.
Labels are cited instead of numbers.

**Summary.**
The descent to normalized cochains of simplicial sets reduces to a local identity (L) for $\xi_1$, stated in §3.
(L) is proved for $p=3,5$ and every choice of representatives (§4).
For $p\ge7$ it depends on the choice in `eq:representatives`: for $p=7$ it fails for 1024 of the 9216 admissible choices, and for these the descent itself fails, also after $\phi$ (§5).
It is proved for every odd $p$ when each representative has the vertex $1$ at the start of one of its longest runs, for example for the lexicographically minimal representatives; then every term of (L) vanishes (§6).
So, with this choice of representatives, Theorem 15 gives operations on normalized cochains of simplicial sets, with formulas of surjection type.

## 1. What has to be shown

Since $x^2=0$ in $A$, the functor $\N\colon\simplex\to\Ch$ is the normalized chains of $\Delta^n$, and $\N^\vee$ is the simplicial object of normalized cochains.
The operations in $\Nat(p)$ are natural for injections only; an operation descends to normalized cochains of simplicial sets exactly when it lies in
$$
\Hom_{\simplex^\op}\bigl((\N^\vee)^{\ot p},\N^\vee\bigr)\subseteq\Hom_{\simplex_{\mathrm{inj}}^\op}\bigl((\N^\vee)^{\ot p},\N^\vee\bigr)=\Nat(p).
$$
Dually, $L^p\ot_{\simplex}\N$ is the quotient of $L^p\ot_{\simplex_{\mathrm{inj}}}\N$ (`eq:transposed-predual-models`) by the span of the images of the degeneracies $L^p(s^j)\colon L^p_{[n-1]}\to L^p_{[n]}$, $0\le j<n$, placed in the summand $\susp^nL^p_{[n]}$ (the Dold–Kan normalization of §2.2.3).
So the question is whether the map $\Nat^{\mathrm c}(p)\to\widehat W^\vee$ of `eq:predual-complete-comparison` vanishes on these images.

A sufficient, termwise, condition is that it vanishes on every basis element $a_0\ot\dots\ot a_n$, $a_i=S_i$, with $S_j\cup S_{j+1}=\overline G$ for some $j$.
Dually this says that every term $\sigma_1\ot\dots\ot\sigma_p$ of the operation on $\Delta^n$ has each edge $\{j,j+1\}$ inside some $\sigma_k$, which is the property of the surjection operad.
§5 shows that this stronger condition depends on the choice of representatives, and that for $p\ge7$ so does the descent itself; §6 proves it for the longest-run representatives.

**The augmented setting does not change the picture.**
By `aug_vs_non_aug.md`, the ordinary predual is the subcomplex of the augmented one spanned by the tensors with $S_0\cap\dots\cap S_n=\varnothing$, the ordinary map is the restriction of the augmented one, and $L^p$ is a simplicial subobject of $j^*L^p_a$.
So ordinary degenerate elements are augmented degenerate elements, and augmented descent implies ordinary descent.
The reduction of §2 and §3 does not use the empty-intersection condition, and a pair of columns $S\ot y$ with no condition is an augmented generator in column $r=2$, on whose degenerate image $c_3$ is the left side of (L).
Hence, before $\phi$, augmented descent is equivalent to (L) for all $S$ and $y$.
The pairs on which (L) can fail have $S\cap y\neq\varnothing$ (§4), but this does not help the ordinary case: $y$ arises as a product of later columns with empty total intersection, as in the counterexample of §5, which is the augmented failure at $r=3$ seen at $n=3$.
For $p=7$, at the level of $c_r$, ordinary and augmented descent fail for the same 1024 choices.
This uses only that the augmented map is $\kappa$, $c_r$, $\phi^{\circ r}$ column by column; it is not written out with signs (`aug_vs_non_aug.md`, "To check").

## 2. Degeneracies in Frobenius coordinates

In the original coordinates $\tau_1^\vee\ot\dots\ot\tau_p^\vee$ the degeneracy has only $+$ signs: $\tau^\vee\mapsto\sum\sigma^\vee$ over the faces $\sigma$ of $\Delta^n$ with $s^j|_\sigma$ injective and $s^j(\sigma)=\tau$.
Under `eq:predual-frobenius-columns` (with $S_v$ the set of inputs whose face misses the vertex $v$) it becomes the coproduct of $(A^\vee)^{\ot p}$ in column $j$:
$$
L^p(s^j)(a_0\ot\dots\ot a_{n-1})=\pm\sum_{T\subseteq\overline G\setminus S_j}(-1)^{|T|}\sgn(T,\overline G\setminus T)\sgn(S_j,T)\;a_0\ot\dots\ot a_{j-1}\ot(S_j\cup T)\ot(\overline G\setminus T)\ot a_{j+1}\ot\dots\ot a_{n-1},
$$
with a global sign depending only on the element.
The two new columns are the pairs $S'\cap S''=S_j$, $S'\cup S''=\overline G$.
The relative signs were obtained, not guessed: the sign of the identification of the two coordinate systems is determined up to one global sign for each $n$ by compatibility with the vertical differentials (all basis elements with fixed $n$ are connected to $\varnothing\ot\dots\ot\varnothing$ by the differential), it was computed this way, and the displayed formula was then fitted and checked against it for $p=3$, $n\le3$ and $p=5$, $n=2$.
Under $\kappa_n$ the terms $T=\varnothing$ and $T=\overline G\setminus S_j$ are killed by $\pi$.

## 3. Reduction to a local identity

By `eq:corrected-splice-recursion`, $c_{n+1}(a_0\ot\dots\ot a_n)=\xi_n(a_0\ot\rho^{-1}\xi_{n-1}(a_1\ot\rho^{-1}\cdots))$.
The columns $j$ and $j+1$ enter only through $\xi(S'\ot\rho^{-1}\xi(S''\ot\rho^{-1}u))$, where $u$ is the image of the columns after $j+1$ and does not depend on $T$, and everything outside is linear.
Since $\xi_1(x\ot\varnothing)=x$ in low degrees, the innermost pair $j=n-1$ is the case $u=\varnothing$ in copy $0$.
Hence the descent follows from:

**(L)** For every $S\subseteq\overline G$, every $r$ and every face $y$ of a copy in $(A_{\langle p\rangle}^{\circ r})_{\mathrm L}$,
$$
\sum_T(-1)^{|T|}\sgn(T,\overline G\setminus T)\sgn(S,T)\;\xi_{r+1}\Bigl((S\cup T)\ot\rho^{-1}\xi_r\bigl((\overline G\setminus T)\ot\rho^{-1}y\bigr)\Bigr)=0,
$$
the sum over $T\subseteq\overline G\setminus S$ with $S\cup T$ and $\overline G\setminus T$ proper.

(L) is sufficient, and it does not involve the later maps $\phi^{\circ r}$, the isomorphism with $W^\vee$ and the inclusion into $\widehat W^\vee$.

## 4. What is proved

Write $\Theta(S\ot y)$ for the left side of (L), with $y$ a face of copy $0$; the other copies follow by translation, and the empty face of copy $j$ is $z$ in copy $j-1$.

**(a) A corollary of `st:xi-support`.**
If $|\sigma|+|\sigma'|>d$ and $\sigma\cup\rho\sigma'=\overline G$, then $\xi_1(\sigma\ot\sigma')=0$.
Indeed, by the lemma $\xi_1(\sigma\ot\sigma')$ is a combination of $\susp^dS$ with $S\subseteq\sigma\cap\rho\sigma'$ and $|S|=|\sigma|+|\sigma'|-d$, while $|\sigma\cap\rho\sigma'|=|\sigma|+|\sigma'|-p$.

**(b) The last pair of columns.**
For $j=n-1$ each term $\xi_1\bigl((S\cup T)\ot\rho^{-1}(\overline G\setminus T)\bigr)$ has degree $|S|+p>d$ and satisfies the hypothesis of (a), so it vanishes.
Hence the images of $L^p(s^{n-1})$ are killed termwise, for every choice of representatives; this includes $n=1$, that is, all degeneracies of $L^p_{[0]}$.

**(c) Three of the four parts of (L), and the support of the fourth.**
Split each $\xi$ into its part in the same copy (the product of $\Na^{\overline G}$, degree $\le d$) and its part in the next copy (degree $>d$, described by `st:xi-support`).
Write $S'=S\cup T$, $S''=\overline G\setminus T$, and let $Q$ be a face of the inner value.

- Inner product: $Q=S''\cup\rho^{-1}y$, and the outer term has degree $|S|+p+|y|>d$ and $S'\cup\rho\rho^{-1}Q\supseteq S'\cup S''=\overline G$, so it vanishes by (a).
- Inner next copy, outer product: the inner term is nonzero only if $S''\cup\rho^{-1}y=\overline G$, that is $T\subseteq\rho^{-1}y$, and then $Q\subseteq S''\cap y$ with $|Q|=|y|-|T|+1$. The product $S'\cdot\rho^{-1}Q$ is nonzero only if $\rho^{-1}Q\cap S'=\varnothing$, so $\rho^{-1}Q\subseteq\rho^{-1}y\setminus T$, which has $|y|-|T|$ elements. Contradiction.
- Inner next copy, outer next copy: this part survives. A term is nonzero only if $T\subseteq\rho^{-1}y$ (inner) and $S'\cup\rho^{-1}Q=\overline G$ (outer). Since $Q\subseteq y\setminus T$, the second condition gives $\rho(S^c\setminus T)\subseteq y$, and with the first, $\rho(S^c)\subseteq y$. Its faces $R$ lie in copy $2$, satisfy $R\subseteq S'\cap Q\subseteq S\cap y$, contain the leading vertex of $S\cup T$, and have $k=|S|+|y|-d+1$ vertices.

Consequently:

> **Support.** $\Theta(S\ot y)$ is a combination of faces of copy $2$ contained in $S\cap y$ with $k=|S|+|y|-d+1$ vertices, and it vanishes unless $S\cup\rho^{-1}y=\overline G$. In particular it vanishes unless $|S|+|y|\ge p$ (so $k\ge2$) and $|S\cup y|\le d-1$.

**(d) The chain identity.**
Let $\omega=\sum_{T\subseteq\overline G}(-1)^{|T|}\sgn(T,\overline G\setminus T)\,T\ot(\overline G\setminus T)$ in $\Na^{\overline G}\ot\Na^{\overline G}$.
The coproduct of §2 is $\Delta(S)=(S\ot1)\,\omega$, because $S\cup T=\sgn(S,T)\,S\cdot T$.
Moreover $\partial\omega=0$: for $A\sqcup B=\overline G\setminus\{v\}$, the coefficient of $A\ot B$ receives one contribution from $T=A\cup\{v\}$ and one from $T=A$, equal to $\sgn(A,B)$ times
$$
(-1)^{|A|+1+\#\{a<v\}+\#\{b<v\}}\qquad\text{and}\qquad(-1)^{\#\{a>v\}+\#\{b<v\}},
$$
which cancel since $\#\{a<v\}+\#\{a>v\}=|A|$.
Hence $\partial\Delta=\Delta\partial$.
Let $\overline\Delta=(\pi\ot\pi)\Delta$, the sum of (L).
By `eq:pi-defect`, and since $|S|(p-|S|)$ is even, for proper $S$
$$
\overline\Delta(\partial S)-\partial\overline\Delta(S)=(-1)^{|S|}\bigl(S\ot z-z\ot S\bigr),
$$
the two terms coming from $T=\varnothing$ and $T=\overline G\setminus S$.
Their images agree: by `eq:xi-initial-blocks` and `eq:xi-splice-translation`,
$$
\xi\bigl(S\ot\rho^{-1}\xi(z\ot\rho^{-1}y)\bigr)=\eta^\circ\xi(S\ot\rho^{-1}y)=\xi\bigl(z\ot\rho^{-1}\xi(S\ot\rho^{-1}y)\bigr).
$$
Since $a\ot b\ot y\mapsto\xi(a\ot\rho^{-1}\xi(b\ot\rho^{-1}y))$ is a chain map,
$$
\partial\Theta(S\ot y)=\Theta(\partial S\ot y)+(-1)^{|S|+1}\Theta(S\ot\partial y).
$$
This was also checked by computer (`theta_chain.py`, $p=3,5,7$, including choices for which $\Theta\neq0$).

**(e) Induction.**
Assume $\Theta$ vanishes in total degree less than $|S|+|y|$.
By (d), $\Theta(S\ot y)$ is a cycle, and by (c) it is a chain of degree $k\ge2$ of the simplex on $S\cap y$, so its boundary is the simplicial one.
If $|S\cup y|=d-1$, then $|S\cap y|=k$, so $\Theta(S\ot y)$ is a multiple of the single face $S\cap y$, which is not a cycle; hence $\Theta(S\ot y)=0$.
If $|S\cup y|\le d-2$, nonzero cycles exist and the argument stops.
So $\Theta$ is determined by the pairs with
$$
S\cup\rho^{-1}y=\overline G,\qquad|S\cup y|\le d-2.\tag{$*$}
$$
For these, $(S\cup y)^c$ has at least three elements, no two of them cyclically adjacent.

**(f) The primes $3$ and $5$.**
Condition $(*)$ forces $|S|+|y|\ge p$ and $|S|+|y|\le2(d-2)$, which is impossible for $p\le5$.
Hence (L), and the descent, hold for $p=3,5$ and every choice of representatives.

## 5. Dependence on the representatives for $p\ge7$

Faces are written by exponents, $\{0,2,4\}=\{1,\rho^2,\rho^4\}$.

**Counterexample.**
For $p=7$ the pairs $(*)$ with $1\in S$ are 11, the first being $S=\{0,2,4\}$, $y=\{0,2,4,6\}$, where $k=2$ and (e) allows $\Theta(S\ot y)=\lambda\,\partial S$.
For the representatives of `Model(7, 10)` and `Model(7, 11)` in `xi.py` one finds $\lambda=\pm1$: the three nonzero terms of (L) are the three edges of $S$, so no choice of signs cancels them.
`local.py 7 10` reports 112 failures of (L).
The descent fails as well: for the generator of $L^7_{[2]}$ with Frobenius columns $\{0,2,4\}\ot\{6\}\ot\{1,3,5\}$, the image of $L^7(s^0)$ in $\susp^3L^7_{[3]}$, computed in the original coordinates with the sign table of `degen.py` and not with the formula of §2, has $c_4\kappa\neq0$ and $\phi^{\circ4}c_4\kappa\neq0$ for four choices of representatives for $\phi$ (`counterexample.py`).

**All choices for $p=7$.**
There are 18 orbits and $2^{10}\cdot3^2=9216$ admissible choices.
(L) holds for 8192 of them and fails for 1024 (`enumerate.py`, on the 11 pairs above, which suffices by (e) and equivariance).
It fails exactly when the representatives of four orbits are one of (`enumerate_analysis.py`)

| orbit of $\{0,2,4\}$ | orbit of $\{0,1,3,5\}$ | third | fourth |
|---|---|---|---|
| $\{0,3,5\}$ | $\{0,2,3,5\}$ | $\{0,2,3,4\}$ | $\{0,1,2,4,5\}$ |
| $\{0,3,5\}$ | $\{0,2,4,5\}$ | $\{0,1,2,5\}$ | $\{0,2,3,4,5\}$ |
| $\{0,2,5\}$ | $\{0,1,3,5\}$ | $\{0,1,2,4\}$ | $\{0,2,3,4,5\}$ |
| $\{0,2,5\}$ | $\{0,2,4,5\}$ | $\{0,3,4,5\}$ | $\{0,1,2,3,5\}$ |

and the remaining orbits are irrelevant.
In particular the representative $\{0,2,4\}$ never fails.

**Termwise vanishing** depends on the representatives already for $p=5$, where the choices are $\{0,2\}$ or $\{0,3\}$, and $\{0,1,3\}$ or $\{0,2,3\}$.
For three of the four combinations, $c_r$ vanishes on every basis tuple with an adjacent pair $S_j\cup S_{j+1}=\overline G$ ($n\le3$, `check2.py`), so in this range the operations have the surjection-like property of §1.
For $\{0,3\},\{0,2,3\}$ it fails at $n=3$, e.g. on $\varnothing\ot\{0,1,3\}\ot\{0,2,3,4\}\ot\{0,2,3\}$, while the signed sums vanish by (f).

## 6. Longest-run representatives

A *run* of a nonempty proper face is a maximal cyclic interval of exponents contained in it.
Choose the representatives so that the vertex $1$ is the first vertex of a run of $F$ of maximal length; every such $F$ satisfies `eq:representatives`.
Equivalently, the leading vertex $\ell(\sigma)$ of every face is the first vertex of one of its longest runs.
Ties between longest runs are broken arbitrarily, but $\ell$ is a function of the face.
The lexicographically smallest representative of each orbit (as a sorted tuple of exponents) is one such choice; for $p=5$ it is $\{0,2\},\{0,1,3\}$, and for $p=7$ it contains $\{0,2,4\},\{0,1,3,5\}$.

> **Theorem.** For longest-run representatives and every odd $p$, every term of (L) vanishes.
> Hence the map of `eq:predual-complete-comparison` descends to normalized cochains of simplicial sets, and it vanishes on every basis element $a_0\ot\dots\ot a_n$ with $S_j\cup S_{j+1}=\overline G$ for some $j$ (the surjection-like property of §1).

The proof occupies (a) to (c).
Since the vanishing is termwise, it uses from §2 only which pairs of columns occur in a degenerate element, namely $S'\cap S''=S_j$ and $S'\cup S''=\overline G$, and not the signs.

**(a) Chain formula for $\xi_1$ above degree $d$** (any representatives).
Write $\ell(\sigma)$ for the leading vertex of a nonempty proper face $\sigma$: $\sigma=\rho^jF$ with $F$ a representative and $\ell(\sigma)=\rho^j$.
It satisfies $\ell(\sigma)\in\sigma$, $\rho^{-1}\ell(\sigma)\notin\sigma$ and $\ell(\rho\sigma)=\rho\,\ell(\sigma)$.
By the proof of `st:xi-support` and equivariance, for $|\sigma|+|\sigma'|>p$
$$
\xi_1(\sigma\ot\sigma')=\ell(\sigma)\cdot\xi_1(\partial\sigma\ot\sigma'),
$$
the terms of $\sigma\ot\partial\sigma'$ being killed because their images contain $\ell(\sigma)$; and for $|\sigma|+|\sigma'|=p$, $\xi_1(\sigma\ot\sigma')=\pm\susp^d\ell(\sigma)$ if $\sigma$ and $\sigma'$ are complementary, and $0$ otherwise.
Since the image vanishes unless $\sigma\cup\sigma'=\overline G$, only the vertices of $I=\sigma\cap\sigma'$ can be removed.
Hence, for $\sigma\cup\sigma'=\overline G$,
$$
\xi_1(\sigma\ot\sigma')=\sum_{(t_1,\dots,t_j)}\pm\,\susp^d\,\ell(\sigma_0)\,\ell(\sigma_1)\cdots\ell(\sigma_j),\qquad\sigma_i=\sigma\setminus\{t_1,\dots,t_i\},
$$
the sum over the orderings of $I$.
A *chain* is a sequence $\sigma_0\supset\sigma_1\supset\dots\supset\sigma_j$ removing one vertex at a time; it contributes only if its leads $\ell(\sigma_i)$ are pairwise distinct, and then its face is the set of its leads.
The recursive form with its signs was checked against `xi.py` (`chain_formula.py`, $p=5,7$, three rules).

**(b) Reduction.**
Let $S'\cup S''=\overline G$ and $W=\overline G\setminus S'\subseteq S''$; in (L), $W\neq\varnothing$ because $S'$ is proper.
By (a) and §4(c), a nonzero term $\xi\bigl(S'\ot\rho^{-1}\xi(S''\ot\rho^{-1}y)\bigr)$ requires

1. a chain from $S''$ with distinct leads, with set of leads $Q$;
2. $\rho W\subseteq Q$;
3. a chain with distinct leads from $S'=\overline G\setminus W$ to $\overline G\setminus\rho^{-1}Q$.

Neither $y$ nor the coefficients enter.

> **Chain statement.** For longest-run representatives there are no $S''$, $W\neq\varnothing$ and chains as in 1 to 3.

It implies the Theorem, by §3 and §4(b).

**(c) Proof of the chain statement.**
Pass to complements.
For a nonempty proper subset $D$ of $\Z/p$ and $c\in D$, the *arc* $\alpha_D(c)$ is the set of elements strictly between $c$ and the next element of $D$ in the cyclic order.
The nonempty arcs of $D$ are the runs of $\overline G\setminus D$.
Let $A(D)$ be the largest size of an arc of $D$, and $\mu(D)=\rho^{-1}\ell(\overline G\setminus D)$, the *mark* of $D$.
The hypothesis on the representatives is that $\mu(D)\in D$ and $|\alpha_D(\mu(D))|=A(D)$.
Adding to $D$ an element $x$ of the arc of $c$ replaces this arc by the arcs of $c$ and of $x$, both strictly smaller, and leaves the other arcs unchanged.

A chain with distinct leads is a sequence $D_0\subset D_1\subset\dots\subset D_j$ with $D_i=D_{i-1}\cup\{x_i\}$ whose marks $n_t=\mu(D_t)$ are pairwise distinct.
Step $i$ is *regular* if $x_i$ lies in the arc of $n_{i-1}$ in $D_{i-1}$.
Let $\alpha=A(D_j)$ and let $\Theta$ be the first $t$ with $A(D_t)=\alpha$; $A(D_t)$ is nonincreasing.
For $t\le\Theta$ call $d\in D_t$ *terminal* if the next element of $D_t$ after $d$ lies in $D_0$.

- *Lemma 1.* If step $i$ is not regular, then $A(D_t)=A(D_{i-1})$ for all $t\ge i-1$. In particular steps $1,\dots,\Theta$ are regular.
Indeed, we show that for $t\ge i$ the set $D_t$ has an arc with $A(D_{i-1})$ elements which is the arc of an earlier mark $n_u$, $u<t$.
For $t=i$ this is the arc of $n_{i-1}$, which was not cut.
If it holds for $t$, then $A(D_t)=A(D_{i-1})$; if $x_{t+1}$ is not in that arc, the arc survives, and if it is, then step $t+1$ is not regular, because $n_t\neq n_u$, so the arc of $n_t$ survives and has $A(D_t)$ elements.
- *Lemma 2.* For $t\le\Theta$: $n_t$ is terminal in $D_t$; the elements of $D_t$ that are not terminal are $n_0,\dots,n_{t-1}$; and for $u<t$ the arc of $n_u$ in $D_t$ is the interval from $n_u$ to $x_{u+1}$.
Indeed, in $D_0$ every element is terminal. If the claim holds for $t<\Theta$, then $x_{t+1}$ lies in the arc of the terminal element $n_t$, so in $D_{t+1}$ the element $x_{t+1}$ is terminal, $n_t$ is not and has arc ending at $x_{t+1}$, and nothing else changes; and $n_{t+1}$ is none of $n_0,\dots,n_t$.
- *Lemma 3.* For $t\ge\Theta$: $n_t$ is a terminal element of $D_\Theta$, and its arc in $D_t$ is its arc in $D_\Theta$, with $\alpha$ elements. In particular $N=\{n_0,\dots,n_j\}\subseteq D_\Theta$.
Indeed, if $n_t=x_i$ with $\Theta<i\le t$, its arc is a proper part of an arc of $D_{i-1}$, so it has fewer than $\alpha$ elements. So $n_t\in D_\Theta$; its arc in $D_\Theta$ contains its arc in $D_t$ and has at most $\alpha$ elements, so they agree. By Lemma 2 it is terminal, being none of $n_0,\dots,n_{\Theta-1}$.

Now suppose that 1 to 3 hold.
Let $D_0=\overline G\setminus S''\subset\dots\subset D_j$ be the chain of 1, so that $N=\rho^{-1}Q$, and $W\subseteq N\setminus D_0$ by 2.
The chain of 3 is $C_0=W\subset\dots\subset C_k=N$, with pairwise distinct marks $m_s=\mu(C_s)$.
Put $a=A(N)$ and $z=m_k=\mu(N)$.

*Step 1: the element of $N$ after $z$ is some $w\in W$, and the arc of $z$ in $N$ has $a$ elements.*
Apply Lemmas 2 and 3 to the chain $C_0\subset\dots\subset C_k$, with $\vartheta$ in the role of $\Theta$: $z$ is terminal in $C_\vartheta$, that is, followed by an element of $C_0=W$, and its arc in $C_k$ is its arc in $C_\vartheta$.

*Step 2: $z=n_u$ for some $u<\Theta$, and $a\le\alpha$.*
By Lemma 3, $w\in N\subseteq D_\Theta$, and $w\notin D_0$, so $\Theta\ge1$ and $w=x_{u+1}$ with $u<\Theta$.
By Lemma 2 the arc of $n_u$ in $D_\Theta$ ends at $w$.
Since $n_u\in N\subseteq D_\Theta$, it is the element of $N$ before $w$, so $z=n_u$, and $a=|\alpha_{D_\Theta}(n_u)|\le A(D_\Theta)=\alpha$.

*Step 3: $N=D_\Theta$.*
The elements of $D_\Theta$ that are not terminal are in $N$.
Let $c\in D_0$, let $e$ be the next element of $D_0$, and let $d$ be the terminal element of $D_\Theta$ between them, that is, the last element of $D_\Theta$ in $[c,e)$.
Suppose that $N$ meets $[c,e)$ and let $n$ be its last element there, so that the arc of $n$ in $N$ contains the interval from $n$ to $e$.
If $n\neq d$, then $n=n_u$ with $u<\Theta$, and by Lemma 2 this interval is the arc of $n_u$ in $D_u$, with $A(D_u)>\alpha$ elements; this contradicts $a\le\alpha$.
So $d=n\in N$, and by Lemma 3 the interval from $d$ to $e$ has $\alpha$ elements.
Then $\alpha\le a\le\alpha$, which forces the arc of $d$ in $N$ to end at $e$, so $e\in N$.
Thus if $N$ meets $[c,e)$, then $d\in N$ and $N$ meets the next such interval.
Going around the circle, every terminal element of $D_\Theta$ is in $N$.

*Step 4.*
By Lemma 2, $\mu(D_\Theta)=n_\Theta$ differs from $n_u=z=\mu(N)$.
This contradicts $N=D_\Theta$.

So the set $\overline G\setminus\rho^{-1}Q$ ending the chain of 3 is the set $X_\Theta$ of the chain of 1, where the longest run first reaches its final length, and the two chains would need different leading vertices for it.

**(d) Remarks.**

- The proof uses only that $\ell(\sigma)$ starts a longest run and that it is a function of $\sigma$; equivariance and the oddness of $p$ are not used in (c).
- That $\ell$ is a function is essential. If at every step any first vertex of a longest run is allowed, configurations 1 to 3 exist (4, 88 and 74154 for $p=5,7,11$), and in each of them the last set of the outer chain is $X_\Theta$ with a different lead (`longest_run.py`). For example, for $p=11$, $S''=\overline G\setminus\{10\}$ and $W=\{2,6\}$: the inner leads are $0,3,7$, the outer ones $7$ and then $3$, on the set $\{0,1,3,4,5,7,8,9\}$, which has the two longest runs $\{3,4,5\}$ and $\{7,8,9\}$.
- Checks. The chain statement for a longest-run rule with random ties: `chains.py`, $p=7,11$. Every term of (L), computed with $\xi_1$ itself, vanishes on all pairs $(S,y)$ with $1\in S$ and $S\cup\rho^{-1}y=\overline G$: for the lexicographically minimal choice, $p=5,7,11,13$ (8, 194, 39136 and 454564 pairs), and for longest-run choices with random ties, $p=5,7,11,13$ (`rules.py`).
- Other rules. The condition is not necessary for (L), which holds for 8192 of the 9216 choices for $p=7$ (§5). The lexicographically largest choice fails: termwise for $p=5,7$, and (L) itself for $p=11$, on 611 pairs. Two random choices for $p=11$ fail on 3586 and 3119 pairs.
- For the paper: `eq:representatives` would be strengthened to "$F\supseteq\{1,\rho,\dots,\rho^{L-1}\}$, $\rho^{-1}\notin F$, where $L$ is the length of the longest run of $F$".

## 7. Computer checks

Scripts in `notes/degeneracies/` (Python, over $\mathbb F_p$); $\xi_1$ is computed by the recursion of `d:xi-one`, $\phi$ by that of `st:inverse-factorial-comparison`, and $\xi_1$ was first checked to be a chain map for $p=3,5,7$.
The seeds are those of `Model` in `xi.py`.

| Check | Script | Range | Result |
|---|---|---|---|
| (L), all $S$, all faces $y$ in copies 0 and 1 | `local.py` | $p=3$; $p=5$, all four choices; $p=7$, seeds 0 to 11 | holds, except for $p=7$, seeds 10 and 11 |
| (L) on the pairs $(*)$ | `enumerate.py` | $p=7$, all 9216 choices | fails for 1024 |
| chain identity of §4(d) | `theta_chain.py` | $p=3$; $p=5$, seeds 0 to 3; $p=7$, seeds 0, 1, 10, 11 | holds |
| one degenerate generator, original coordinates, with $\phi$ | `counterexample.py` | $p=7$, $n=3$, seeds 0, 1, 10, 11 | vanishes for 0, 1; nonzero for 10, 11 |
| chain formula of §6(a) | `chain_formula.py` | $p=5,7$; lexmin, lexmax, one random | holds |
| chain statement of §6(b) | `chains.py` | lexmin: $p=5,7,11$; longest run, random ties: $p=7,11$; lexmax: $p=5,7$ | holds for lexmin and longest run; lexmax: fails |
| proof of §6(c): all configurations when ties are free | `longest_run.py` | $p=5,7,11$ | the last outer set is always $X_\Theta$, with a different lead |
| (L) and its terms for a rule | `rules.py` | lexmin: $p=5,7,11,13$; longest run, random ties: $p=5,7,11,13$; lexmax: $p=5,7,11$ | lexmin and longest run: all terms vanish; lexmax: (L) fails for $p=11$ |
| starting sets admitting a chain (an earlier attempt, lexmin only) | `chain_starts.py` | $p=7,11$ | none when all vertices are new |
| full signed test: $\phi^{\circ r}c_r\kappa$ on the images of all $L^p(s^j)$ | `degen.py` | $p=3$, $n\le4$, two choices; $p=5$, $n\le3$, the choice failing termwise, two choices for $\phi$ | vanishes |
| same at the level of $c_r$, and of the partial nest from column $j$ | `degen2.py` | $p=3$, $n\le3$; $p=5$, $n\le3$ | vanishes |
| control: same as previous row with all signs $+$ | `degen2.py` | $p=5$, $n=3$ | nonzero on 16 generators, so the test detects signs |
| sign formula of §2 | `dsign.py` | $p=3$, $n\le3$; $p=5$, $n=2$ | matches |

## 8. The old construction

Not checked separately.
According to `recursive_vs_old.md`, $c_r$ equals the old right-nested $\psi\circ\beta$, and the README records that the recursive $\xi_1$ agrees with the old pair-subdivision $\xi$ for $p=3,5,7$.
Where the vanishing happens before $\phi$ (§4 to §6), the old construction would descend as well, provided its interior-simplex quotient and $\alpha$ correspond to $\kappa$ and the grid transposition; the difference between the old $\Phi$ and the new $\phi$ is irrelevant.
This is unverified.

## 9. Fallback

The inclusion $\Hom_{\simplex}(\N,\N^{\ot p})\subseteq\Hom_{\simplex_{\mathrm{inj}}}(\N,\N^{\ot p})$ is the inclusion of the normalized product totalization of a cosimplicial chain complex into the unnormalized one.
The Dold–Kan retraction and homotopy are natural, hence $G$-equivariant, so composing with the retraction always gives an operation on normalized cochains homotopic to the given one.
This loses the explicit formulas, so it is only a fallback for the choices of representatives for which (L) fails or is not proved; it is not needed for the longest-run representatives of §6.
