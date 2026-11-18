# Degeneracies (question 2 of `open_questions.md`)

Scope: the new construction (Theorem 15, `st:predual-complete-comparison`), non-augmented, odd $p$, over $\mathbb F_p$, as in `main.tex` at commit `32c3964`.
The old construction is treated only in §8.
Labels are cited instead of numbers.

**Summary.**
The descent to normalized cochains of simplicial sets reduces to a local identity (L) for $\xi_1$, stated in §3.
(L) is proved for $p=3,5$ and every choice of representatives (§4).
For $p\ge7$ it depends on the choice in `eq:representatives`: for $p=7$ it fails for 1024 of the 9216 admissible choices, and for these the descent itself fails, also after $\phi$ (§5).
For the lexicographically minimal representatives every term of (L) vanishes for $p\le13$, by computer; this is not proved (§6).
So Theorem 15 gives operations on normalized cochains of simplicial sets only under a hypothesis on the representatives.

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
§5 shows that this stronger condition depends on the choice of representatives, and that for $p\ge7$ so does the descent itself.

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

## 6. Lexicographically minimal representatives

Choose on each orbit the lexicographically smallest representative satisfying `eq:representatives`, as a sorted tuple of exponents.
Equivalently, the leading vertex of a face is the one from which its cyclic indicator word is lexicographically largest.
For $p=5$ this is $\{0,2\},\{0,1,3\}$, and for $p=7$ it contains $\{0,2,4\},\{0,1,3,5\}$.

With this choice every term of (L) vanishes, on all pairs $(S,y)$ with $1\in S$ and $S\cup\rho^{-1}y=\overline G$, for $p=5,7,11,13$ (`rules.py`; 8, 194, 39136 and 454564 pairs).
By §3 this gives the descent and the surjection-like property of §1 for these primes.
The lexicographically largest choice fails: termwise for $p=5,7$, and (L) itself for $p=11$, on 611 pairs.
Two random choices for $p=11$ fail on 3586 and 3119 pairs.

**Open.** Prove that the terms of (L) vanish for the lexicographically minimal representatives, for every odd $p$.
By (c), a nonzero term needs $W=\overline G\setminus S'$ with $W\subseteq S''$, $\rho W\subseteq Q$, $W\not\subseteq Q$, and the leading vertex of $S'$ in $Q\setminus W$, for a face $Q$ of $\xi_1(S''\ot\rho^{-1}y)$.
So what is missing is a refinement of `st:xi-support` for this choice, describing which faces $Q\subseteq S''\cap y$ occur.
A weaker goal is (L) itself, for which by (e) it suffices to treat the pairs $(*)$.

## 7. Computer checks

Scripts in `notes/degeneracies/` (Python, over $\mathbb F_p$); $\xi_1$ is computed by the recursion of `d:xi-one`, $\phi$ by that of `st:inverse-factorial-comparison`, and $\xi_1$ was first checked to be a chain map for $p=3,5,7$.
The seeds are those of `Model` in `xi.py`.

| Check | Script | Range | Result |
|---|---|---|---|
| (L), all $S$, all faces $y$ in copies 0 and 1 | `local.py` | $p=3$; $p=5$, all four choices; $p=7$, seeds 0 to 11 | holds, except for $p=7$, seeds 10 and 11 |
| (L) on the pairs $(*)$ | `enumerate.py` | $p=7$, all 9216 choices | fails for 1024 |
| chain identity of §4(d) | `theta_chain.py` | $p=3$; $p=5$, seeds 0 to 3; $p=7$, seeds 0, 1, 10, 11 | holds |
| one degenerate generator, original coordinates, with $\phi$ | `counterexample.py` | $p=7$, $n=3$, seeds 0, 1, 10, 11 | vanishes for 0, 1; nonzero for 10, 11 |
| (L) and its terms for a rule | `rules.py` | lexmin: $p=5,7,11,13$; lexmax: $p=5,7,11$ | lexmin: all terms vanish; lexmax: (L) fails for $p=11$ |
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
This loses the explicit formulas, so it is only a fallback for the choices of representatives for which (L) fails or is not proved.
