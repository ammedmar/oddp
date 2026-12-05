# The even prime (question 4 of `open_questions.md`)

> **Frozen on 5 December 2026** (tag `notes-2026-12-05`, commit `a7c7688`). The live version, reviewed against the paper, is the Claude artifact https://claude.ai/artifact/G7YKEjj21eE88MBWt1x5PR; edit that, not this file.

Scope: the new construction (Theorem 15, `st:predual-complete-comparison`), non-augmented, for $p=2$, over $\mathbb F_2$, as in `main.tex` at commit `84026f0`.
Labels are cited instead of numbers.

**Summary.**
For $p=2$ every step of the construction goes through over $\mathbb F_2$, with $W_{\langle 1\rangle}$ in place of $W_{\langle 2\rangle}^{\circ m}$ (§1).
The comparisons $\gamma$ and $\phi$ become the identity of $W_{\langle1\rangle}=A_{\langle2\rangle}$, the representatives of `eq:representatives` are unique, and $\xi_1$ and $c_r$ have closed formulas with at most one term (§2, §3).
The resulting map $\widehat W\to\Nat(2)$ sends $e_i$, for $i\ge0$, to the surjection element $(\rho,1,\rho,1,\dots)$ of length $i+2$, that is, to Steenrod's cup-$i$ coproduct with its factors exchanged, and $e_i$, for $i<0$, to $0$ (§4).
In Frobenius coordinates the columns of the predual are the data $U=U^0\sqcup U^1$ of the formulas of `medina2023fast_sq`, and $c_r$ is their parity rule; this replaces the comparison with fast Sq in old §8.3 (§5).
The operations descend termwise to normalized cochains (§4).
All statements of §3–§5 are checked by computer for $n\le7$ (§7); §2 and §3 are also proved by hand.

## 1. What changes for $p=2$

Put $G=\langle\rho\rangle$ of order $2$, $\k=\mathbb F_2$, $R=\k[G]$, $d=p-1=1$.
Then $T=\rho-1=\rho+1=N$, and $\Ext_R(\k)\cong\k[x]$ with $|x|=1$; there is no exterior factor and $y=x^2$.

- **The minimal extension.** $m=d/2$ is not an integer, so $W_{\langle d\rangle}=W_{\langle2\rangle}^{\circ m}$ is not defined. Since $T^2=\rho^2-1=0$, $R/(T^2)=R$ and
$$
W_{\langle1\rangle}=\bigl(0\leftarrow\k\xleftarrow{\ \epsilon\ }R\xleftarrow{\ N\ }\k\leftarrow0\bigr)
$$
represents $x$. Its right splice stabilization is the minimal resolution $W$, with $W_q=R\{e_q\}$ and $\partial e_q=Ne_{q-1}$. So the appendix should set $W_{\langle d\rangle}\defeq W_{\langle1\rangle}$ for $p=2$, as the question anticipated.
- **The simplex extension.** $A^{\ot2}=\Na^{\overline G}$ has the faces $\varnothing,\{1\},\{\rho\},\overline G$, and $z=\partial\overline G=\{1\}+\{\rho\}=N\{1\}$. The $1$-extension $A_{\langle2\rangle}=(0\leftarrow\k\leftarrow(A^{\ot2})_1\xleftarrow{z}\k\leftarrow0)$ is $W_{\langle1\rangle}$ itself, under $\{1\}\mapsto e_0$.
- **Uniform notation.** With $m\defeq\lfloor d/2\rfloor$, so $m=0$ and $m!=1$ for $p=2$, the statements $a_\gamma=m!$ (`st:factorial-comparison`), $\phi(z)=(m!)^{-1}Ne_{d-1}$ (`st:inverse-factorial-comparison`) and the weights $(m!)^j$ of `st:weighted-splice-comparison` hold verbatim for $p=2$, and `eq:simplex-extension-class` reads $[A_{\langle p\rangle}]=(m!)^{-1}[W_{\langle d\rangle}]$ for every prime.
- **Signs.** All signs disappear over $\mathbb F_2$. The places where the body uses that $p$ is odd only for signs are: "since $d$ is even, no signs arise" (§5), "since $nd$ is even" and "$\rho$ preserves the top orientation" (§6), and "since $d$ is even, block translation" (§4, complete resolution). Over $\mathbb F_2$ block translation $\widehat W\cong\susp^{-1}\widehat W$ exists without sign.

Places where oddness is used in an essential way, other than for signs: none were found. The freeness of the orbits of nonempty proper faces uses only that $p$ is prime.

## 2. The maps of §4 for $p=2$

**$\gamma$.** The recursion has $n=d-1=0$, so $\gamma(e_0)=\{1\}$ is the whole map, and $N\gamma(e_0)=z$ gives $a_\gamma=1$. Hence $[A_{\langle2\rangle}]=x$.

**$h_W$.** On $(W_{\langle1\rangle})_{\mathrm L}=(\k\leftarrow Re_0)$, in degrees $-1,0$, it is $h_W(1)=e_0$ and $0$ on $Re_0$. Its projection is $0$ in degree $-1$, and in degree $0$ it sends $e_0\mapsto0$ and $\rho e_0\mapsto\rho e_0-e_0=Ne_0$, the projection onto $\k\{Ne_0\}$, as in the odd case. The formulas of the paper for $h_W(\rho^je_{2q})$ refer to $e_1$, which does not exist in $W_{\langle1\rangle}$; the appendix should state $h_W$ separately.

**$\phi$.** The only orbit of nonempty proper faces is $\{\{1\},\{\rho\}\}$, and the recursion gives $\phi(\{1\})=h_W(\phi(\varnothing))=h_W(1)=e_0$ for the representative $\{1\}$, and $\phi(\{\rho\})=\rho e_0$ by equivariance. So $\phi$ is the identification $A_{\langle2\rangle}=W_{\langle1\rangle}$, with terminal scalar $1$, independently of the choice of representative. This is the old remark of §8.3 that $\Per{2}$ and $\Waug{2}$ are isomorphic.

**`st:polygon-stabilization-dual`.** It holds with any units in place of $\rho^{-\lceil q/2\rceil}$, since $uN=N$ for $u\in G$; for $p=2$ the identity $\overline T=-\rho^{-1}T$ is $T=T$.

## 3. The maps of §5 for $p=2$

In $\susp^{2}$-coordinates the source of $\xi_1$ is $(\Na\rS(G))^{\ot2}$, where $\Na\rS(G)=\k\{\varnothing,\{1\},\{\rho\}\}$ is the augmented chains of $\partial\Delta^1=S^0$, and the target has the blocks $\Na\rS(G)$ in degrees $0,1$ and $\susp(\Na\rS(G)/\k)$ in degree $2$.

**Contraction.** $h(\varnothing)=\{1\}$, $h(\{1\})=0$, $h(\{\rho\})=\tr(\{1\}\{\rho\})\,\susp\{1\}=\susp\{1\}$, and $h=0$ in degree $2$. One checks $h^2=0$, $h\partial h=h$, and that $p_h$ vanishes in degrees $0,1$ (in degree $1$: $\{\rho\}-\partial\susp\{1\}-h(\varnothing)=\{\rho\}-z-\{1\}=0$).

**Representatives.** `eq:representatives` asks $1\in F$, $\rho^{-1}=\rho\notin F$, so $F=\{1\}$ is the only choice. It also satisfies the longest-run condition of Appendix A. So for $p=2$ the construction involves no choices at all.

**$\xi_1$.** The basis is $\{1\}\ot\varnothing$, $\{1\}\ot\{1\}$, $\{1\}\ot\{\rho\}$, $\varnothing\ot\{1\}$, and the recursion gives
$$
\xi_1(\varnothing\ot\varnothing)=\varnothing,\quad \xi_1(u\ot\varnothing)=\xi_1(\varnothing\ot u)=u,\quad \xi_1(u\ot u)=0,\quad \xi_1(u\ot\rho u)=\susp u,
$$
for $u\in\{\{1\},\{\rho\}\}$. In degrees $\le1$ this is the product of $\Na^{\overline G}$, as `st:binary-join-cap` says; in degree $2$ it is the projection to the first factor on pairs of distinct vertices.

**$c_r$.** Let $a=a_1\ot\dots\ot a_r$ with $a_l\in\{\varnothing,\{1\},\{\rho\}\}$, let $l_1<\dots<l_k$ be the positions with $a_l$ a vertex, and let $e_l$ be the number of empty factors before position $l$. Put $w_l=\rho^{e_l}a_l$, the *effective vertex*. Then
$$
c_r(a)=\begin{cases}
\varnothing\ \text{(the bottom copy of }\k\text{)} & k=0,\\
\susp^{k-1}w_{l_1}\ \text{(a vertex of copy }k-1\text{)} & k\ge1\text{ and }w_{l_1}=\dots=w_{l_k},\\
0 & \text{otherwise}.
\end{cases}
$$
*Proof.* By `eq:corrected-splice-recursion`, $c_r(a_1\ot a')=\xi_{r-1}(a_1\ot\rho c_{r-1}(a'))$. If $a_1=\varnothing$, then $\xi_{r-1}(\varnothing\ot y)=y$ on every copy, so $c_r(a)=\rho\,c_{r-1}(a')$, which shifts all effective vertices of $a'$ by $\rho$ and preserves the condition. If $a_1=u$ is a vertex and $c_{r-1}(a')=\susp^{k-2}w$, then $\xi_{r-1}(u\ot\susp^{k-2}\rho w)=\susp^{k-2}\xi_1(u\ot\rho w)$, which is $\susp^{k-1}u$ if $u=w$ and $0$ otherwise; if $a'$ has no vertex, $\xi(u\ot\varnothing)=u$. $\square$

So $c_r$ sends each basis element to $0$ or to one basis element, with no cancellations.
In the old language this is $\psi$ of old §8.3: forget the empty factors, project to the normalized chains of the Milgram resolution $EC_2$, and identify with $\Per{2}$.
A sequence of vertices is a nondegenerate simplex of $EC_2$ when consecutive vertices differ; the twist $\rho^{-1}$ in $c_r$, which replaces the old twist in the cofaces, turns "consecutive vertices differ" into "all effective vertices agree".

## 4. The operations for $p=2$

**Reading off.** On $\Delta^n$ a pair of faces $(\sigma_1,\sigma_\rho)$, on the inputs $1$ and $\rho$, has the Frobenius columns $S_v=\{t\mid v\notin\sigma_t\}$, $0\le v\le n$ (`eq:predual-frobenius-columns`; as in `degeneracies.md` §2). The empty-intersection condition says that both faces are nonempty, and $\kappa$ kills the pairs that miss a vertex. Write $O=\sigma_1\cap\sigma_\rho$ and $k=n+1-|O|$ for the number of vertex columns. Following `eq:predual-finite-stage` with $r=n+1$: $c_r$ lands in degree $k-r$ of $(A_{\langle2\rangle}^{\circ r})_{\mathrm L}$, $\phi^{\circ r}$ and `st:polygon-stabilization-dual` give a multiple of $e^\vee_{r-k}$, and $\susp^dW^\vee\to\widehat W^\vee$ sends it to $e^\vee_{n-k}$. So the pair contributes to the operation of $e_i$ with $i=n-k=|O|-1$, the expected degree of a cup-$i$ product.

**Theorem (checked, and proved by §3).** The map $\widehat W\to\Nat(2)$ of Theorem 15 sends
- $e_i$, for $i\ge0$, to the surjection element $(\rho,1,\rho,1,\dots)$ of length $i+2$, and $\rho e_i$ to $(1,\rho,1,\rho,\dots)$;
- $e_i$, for $i<0$, to $0$.

In particular $e_0$ goes to the Alexander–Whitney diagonal with the front face on the input $\rho$, and $e_i$ to Steenrod's cup-$i$ coproduct composed with the transposition.

*Proof sketch.* By §3, a pair $(\sigma_1,\sigma_\rho)$ covering $[n]$ contributes to $e_i$ exactly when the effective vertices of its vertex columns all equal $\{1\}$, that is, when the vertices of $\sigma_\rho\setminus\sigma_1$ and of $\sigma_1\setminus\sigma_\rho$ alternate in blocks separated by the vertices of $O$, starting with $\sigma_\rho$, with each vertex of $O$ switching the block, two consecutive vertices of $O$ included. This is the description of the surjection element $(\rho,1,\rho,\dots)$ of length $|O|+1$ on $\Delta^n$: the cut points are the vertices of $O$, and a cut point repeated would give a repeated vertex. For $k=0$ the pair is $([n],[n])$, $c_r$ gives the bottom copy of $\k$, which maps to $Ne^\vee_n$, so $([n],[n])$ occurs once in $e_n$ and once in $\rho e_n$, as in both surjection elements. For $i=-1$, $k=n+1$ and all effective vertices agree only if one face is empty, which the empty-intersection condition excludes. The components $e_i$, $i\le-2$, vanish since the map factors through $\susp^dW^\vee$. $\square$

**Negative part.** For $p=2$ the Tate part of $\widehat W$ acts by $0$. Decision 3 of the README asks what the negative part gives for odd $p$; for $p=2$ the answer is nothing, which is consistent with $\Delta_{-1}=0$ in cup-$i$ constructions.

**Degeneracies.** No nonzero term has two consecutive vertex columns with union $\overline G$, since consecutive vertex columns have the same number of empty columns before them and so must be equal. So the termwise criterion of `degeneracies.md` §1 holds, and the operations descend to normalized cochains of simplicial sets, as expected for surjection elements.

## 5. Comparison with fast Sq (old §8.3)

Let $U=\{u_1<\dots<u_{n-i}\}=[n]\setminus O$ be the set of vertex columns, and $U^0=\{u_l\mid u_l\equiv l \bmod 2\}$, $U^1=U\setminus U^0$. Since $e_{u_l}=u_l-(l-1)$, the condition of §3 says that $u_l\notin\sigma_\rho$ exactly when $u_l\in U^0$. Hence
$$
e_i\longmapsto\sum_{U\subseteq[n],\ |U|=n-i}\ (d_{U^1}[n])_1\ot(d_{U^0}[n])_\rho,
$$
where $d_V$ deletes the vertices in $V$ and the subscripts are the inputs. This is the form of the formulas in `medina2023fast_sq` (arXiv:2105.08025); whether its $U^0$, $U^1$ are indexed as here, from $l=1$ and with these roles of the two factors, has not been checked against the paper.

So in the new construction:
- The data $U$ of the fast Sq formulas are the Frobenius columns themselves, and the parity rule is the closed formula for $c_r$. The decomposition $U=U^0\sqcup U^1$, which old §8.3 obtains through $\psi_{\mathrm{red}}$, $\beta$ and $\alpha$, needs no separate argument.
- The cancellations of pages 13–14 of the fast Sq paper (cited as `medina2021fast_sq` in old §8.3, second remark) do not occur: $c_r$ is a chain map by `st:all-insertions` and `st:predual-projection-cocone`, and has at most one term on each basis element.
- The number of terms of the operation of $e_i$ on $\Delta^n$ is $\binom{n+1}{i+1}$, one for each $U$. For the fastop decision (README, decision 5): for $p=2$, $\xi_1$ and $c_r$ have at most $1$ term and $\phi$ is the identity.

## 6. For the appendix

A possible structure, about two pages:
1. Notation for $p=2$: $W_{\langle1\rangle}$, $A_{\langle2\rangle}=W_{\langle1\rangle}$, $m=\lfloor d/2\rfloor=0$; a sentence that §§2–6 hold over $\mathbb F_2$ with these replacements, listing the four sign remarks of §1 and the separate $h_W$ of §2.
2. The table of $\xi_1$ and the closed formula for $c_r$ (§3), with the proof.
3. The theorem of §4: the map is Steenrod's cup-$i$ coproduct (surjection elements), zero on the negative part.
4. A remark identifying the Frobenius columns with $U^0\sqcup U^1$ of `medina2023fast_sq` (§5).

Alternatively, the body could be written for all primes from the start, with $m=\lfloor d/2\rfloor$ and $W_{\langle d\rangle}\defeq W_{\langle1\rangle}$ for $p=2$, and the case $p=2$ as a worked example; the cost is the remarks on signs and the separate $h_W$.

Not settled:
- Signs integrally. Over $\Z$ the recursion would need the signs suppressed above, and $T\neq N$; this belongs to question 3 (coefficients).
- The identification of $e_i$ with $(\rho,1,\dots)$ rather than $(1,\rho,\dots)$ depends on the convention $1\in F$ and on the order of the inputs; with the opposite convention one obtains Steenrod's ordering.

## 7. Computer checks

Script `notes/even_prime/check.py` (Python, over $\mathbb F_2$); it uses the model `Model(2)` of `notes/degeneracies/xi.py`, which computes $\xi_1$ by the recursion of `d:xi-one` and $c_r$ by `eq:corrected-splice-recursion`, and which runs unchanged for $p=2$.

| Check | Range | Result |
|---|---|---|
| $c_r$ against the closed formula of §3, on all tensors of faces of $\rS(G)$ | $r\le8$ | agree |
| composite of Theorem 15 on all pairs of faces of $\Delta^n$ against the surjection elements $(\rho,1,\dots)$ for $e_i$ and $(1,\rho,\dots)$ for $\rho e_i$; component $e_{-1}$ | $n\le7$ | agree; $e_{-1}\mapsto0$ |
| $\partial\Delta_i+\Delta_i\partial=(1+T)\Delta_{i-1}$, $\Delta_{-1}=0$, computed from the composite; $\Delta_0$ is Alexander–Whitney with front face on $\rho$ | $n\le7$ | holds |
| termwise degeneracy criterion of `degeneracies.md` §1 | $n\le7$ | holds |
| $U$-form of §5 | $n\le7$ | agrees |

Run with `python3 check.py 7` from `notes/even_prime/` (about 3 s).
