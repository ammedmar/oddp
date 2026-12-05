# Coefficients (question 3 of `open_questions.md`)

> **Frozen on 5 December 2026** (tag `notes-2026-12-05`, commit `a7c7688`). The live version, reviewed against the paper, is the Claude artifact https://claude.ai/artifact/MDkjs1JLiVquhEWTwjjbM1; edit that, not this file.

Scope: Theorem 15 (`st:predual-complete-comparison`), as in `main.tex` at commit `84026f0`, over $\Z$, $\Z[1/m!]$ and $\mathbb F_p$.
Labels are cited instead of numbers.
Scripts are in `coefficients/` (table at the end); they work over $\Z$ unless stated otherwise.

**Summary.**
Every ingredient of Theorem 15 is defined over $\Z$, and its proof is ring independent, except the $(m!)^{-1}$-map $\phi$ (§1).
The recursion for $\phi$ is integral, but its terminal scalar is an integer $\lambda\equiv(m!)^{-1}\pmod p$ which depends on the representatives, so `st:inverse-factorial-comparison` holds only modulo $p$, and `st:weighted-splice-comparison` fails over $\Z[1/m!]$ and over $\Z$ in general (§2).
For $p\equiv1\pmod4$ no map of extensions $A_{\langle p\rangle}\to W_{\langle d\rangle}$ with initial component $1$ can be used integrally.
The fix is to reverse the endpoint data: the Frobenius transpose $\psi$ of $\gamma$ is an integral, equivariant, representative-free map with initial component $m!$ and terminal component $1$ (§3), and with block weights $(m!)^j$ it gives Theorem 15 over every commutative ring, with no $\Ext$ argument and no $h_W$ (§4).
Over $\mathbb F_p$ the resulting operations are $m!$ times operations equivariantly homotopic to those of the paper.
The old $\Phi$ is, up to a reflection and units, $(m!)^{-1}\psi$ (§5).

## 1. What has to be checked

Let $\k$ be a commutative ring and $R=\k[G]$.

| Ingredient | Over $\k$ | Reason |
|---|---|---|
| `st:recursion`, `st:recursion-degreewise` | yes | the proof uses only that $C_q$ is $R$-free for $q>0$ |
| §3.1–3.8 ($\Ext$, tensor product of extensions) | not needed | Theorem 15 uses $\St^\otimes_{\mathrm L}$ only as a colimit of complexes; $\Ext$ enters only through `eq:extension-terminal-scalar` in `st:inverse-factorial-comparison` |
| $\gamma$, $a_\gamma=m!$ (`st:factorial-comparison`) | yes | the closed formulas and the count $(q+1)!$ are integral |
| $h_W$ | yes | integral contraction; $p_{h_W}(\rho^ge_{d-1})=\delta_{g,d}Ne_{d-1}$ in the top degree, zero elsewhere (`lambda.py`) |
| $\phi$ (`st:inverse-factorial-comparison`) | **no** | §2 |
| $\phi^{\circ r}$ (`st:weighted-splice-comparison`) | **no** | needs $\phi(z)=(m!)^{-1}Ne_{d-1}$ exactly |
| `st:polygon-stabilization-dual`, $\widehat W$, block translation | yes | the units $\rho^{-\lceil q/2\rceil}$; the complex with $T$ and $N$ is exact over $\Z$ |
| $\xi_1$, $\xi_r$, $c_r$ and §5 | yes | the proofs use only that faces and $z$ are basis elements; $\xi_1$ has coefficients $0,\pm1$, and (20), (21) hold over $\Z$ (`xi_integral.py`, $p=3,5,7$) |
| Frobenius coordinates, $\kappa$ (`st:predual-projection-cocone`) | yes | §2 is over $\Z$; $\mathrm D_A$ is an isomorphism over $\Z$ |
| final dualization | yes | $\widehat W$ is degreewise finite free; `eq:coend-hom-duality` |

So the question reduces to the terminal scalar of $\phi$ and to the weights of $\phi^{\circ r}$.

## 2. The recursive $\phi$ over $\Z$

**The terminal scalar is an integer.**
Over $\Z$ the recursion of `st:recursion` for $\phi$ has integral data ($h_W$, the basis of representatives, $\theta_0=\id$), so $\phi$ is integral.
The element $\phi(z)$ is a cycle in the top degree of $\susp^d(W_{\langle d\rangle})_{\mathrm L}$, and since $W_{\langle d\rangle}$ is exact over $\Z$ these cycles are $\Z\,Ne_{d-1}$.
Hence $\phi(z)=\lambda Ne_{d-1}$ with $\lambda\in\Z$.
The construction commutes with $\Z\to\mathbb F_p$, by the uniqueness in `st:recursion`, so $\lambda\equiv(m!)^{-1}\pmod p$ by `st:inverse-factorial-comparison`; over $\Z$, $\Ext^d_{\Z[G]}(\Z,\Z)\cong\Z/p$ gives only this congruence.
The value of $\lambda$ depends on the representatives (`lambda.py`; "lex" are the lexicographically minimal representatives, which satisfy `eq:representatives`; "random" are arbitrary elements of the orbits, which suffices for $\phi$):

| $p$ | $(m!)^{-1}\bmod p$ | $\lambda$, lex | $\lambda$, six random choices |
|---|---|---|---|
| 3 | 1 | 1 | 1, 1, 1, 1, $-2$, 1 |
| 5 | 3 | $-2$ | 8, $-2$, $-2$, $-2$, $-2$, $-2$ |
| 7 | 6 | $-1$ | $-8$, 6, 6, $-1$, 13, 13 |
| 11 | 10 | 10 | 32, 164, 65, $-56$, 43, $-133$ |
| 13 | 8 | $-18$ | |

In all cases $\phi$ has content $1$.
So the identity $\phi(z)=(m!)^{-1}Ne_{d-1}$ holds only over $\mathbb F_p$; over $\Z[1/m!]$ it fails already for $p=5$.

**The weights.**
Let $\theta\colon(A_{\langle p\rangle})_{\mathrm L}\to(W_{\langle d\rangle})_{\mathrm L}$ be a chain map with initial component $\alpha$ (on the copy of $\k$ in degree $-d$) and terminal component $\beta$ ($\theta(z)=\beta Ne_{d-1}$), and put $w_j\theta$ on the $j$-th block.
The argument of `eq:extension-terminal-scalar` gives $\alpha[A_{\langle p\rangle}]=\beta[W_{\langle d\rangle}]$, that is, $\alpha\equiv\beta\,m!\pmod p$.
At the seam below block $j$, a vertex $v$ gives $w_{j+1}\beta\,\epsilon(v)Ne_{d-1}$ on one side and $w_j\alpha\,\epsilon(v)Ne_{d-1}$ on the other, so
$$
w_j\alpha=w_{j+1}\beta.
$$
Compatibility with $\eta^\circ_r$ forces $w_j$ to be independent of $r$.
For $\phi$ ($\alpha=1$, $\beta=\lambda$) this is $w_j=\lambda^{-j}w_0$.
The weights $(m!)^j$ of `st:weighted-splice-comparison` are correct only when $\lambda=(m!)^{-1}$, that is, over $\mathbb F_p$.

- Over $\Z[1/m!]$ the weights $\lambda^{-j}$ exist exactly when $\lambda$ is a unit there. This holds for the lex choices above ($1,-2,-1,10,-18$), and fails for others ($13$ for $p=7$; $164=2^2\cdot41$, $65$, $43$, $-133$, $-56$ for $p=11$; $-2$ for $p=3$, where $\Z[1/m!]=\Z$). There is no reason to expect it in general.
- Over $\Z$ one needs $\lambda=\pm1$. Since $(m!)^2\equiv(-1)^{m+1}\pmod p$, for $p\equiv1\pmod4$ the class $(m!)^{-1}$ is not $\pm1$, so no chain map with $\alpha=1$, recursive or not, has integral weights. For $p\equiv3\pmod4$, $\lambda=\pm1$ is allowed by the congruence and occurs for $p=3,7$ (lex), but not for $p=11$ (lex, $\lambda=10$).

The relation $w_j\alpha=w_{j+1}\beta$ shows what to do instead: take $\beta=1$, so that the weights $w_j=\alpha^j$ are integral, and then $\alpha\equiv m!$.

**A remark on the wording of the paper.**
By §3.2, a coaugmented chain map $E_{\mathrm L}\to F_{\mathrm L}$ commutes with $\eta$, so its terminal component is $1$.
The map $\phi$ has terminal component $(m!)^{-1}$, and block $0$ of $\phi^{\circ r}$ has weight $1$, so $\phi$, $\phi^{\circ r}$ and $\St^\circ_{\mathrm L}(\phi)$ are not coaugmented, contrary to `st:inverse-factorial-comparison` and `st:weighted-splice-comparison`: they multiply the coaugmentation by $(m!)^{-1}$.
Nothing in Theorem 15 uses the coaugmentation of this map, so this is a matter of wording; it disappears with $\psi$.

## 3. The Frobenius transpose of $\gamma$

**Pairings.**
On $A_{\langle p\rangle}$, pair degree $j$ of $\susp^d(A_{\langle p\rangle})_{\mathrm L}\cong\Na\mathrm S(G)$ (faces with $j$ vertices) with degree $d-j$ of $(A_{\langle p\rangle})_{\mathrm R}$ (faces with $p-j$ vertices for $j\ge1$, the top copy of $\k$ for $j=0$) by
$$
\langle\sigma,\tau\rangle=\tr_a\overline p(\sigma\tau),\qquad\langle\varnothing,1\rangle=1.
$$
On $W_{\langle d\rangle}$, pair degree $j$ of $\susp^d(W_{\langle d\rangle})_{\mathrm L}$ (generator $e_{j-1}$, or $\k$ for $j=0$) with degree $d-j$ of $(W_{\langle d\rangle})_{\mathrm R}$ (generator $e_{d-j}$, or the top $\k$) by
$$
\langle\rho^ae_{j-1},\rho^be_{d-j}\rangle=\delta_{b,\,a+\varepsilon_j},\qquad\varepsilon_j=\begin{cases}1&j\text{ even}\\0&j\text{ odd}\end{cases},\qquad\langle1,1\rangle=1.
$$
Both pairings are perfect over $\Z$ and $G$-invariant: $\rho$ acts on $\Na^{\overline G}$ by algebra automorphisms and fixes $\overline G$, a $p$-cycle being even; the second is invariant under simultaneous translation.

**Adjointness, with the same signs.**
For $x$ in degree $j\ge1$ of the L side and $y$ in degree $d-j+1$ of the R side,
$$
\langle\partial x,y\rangle=s_j\,\langle x,\partial y\rangle,\qquad s_j=-(-1)^j,
$$
for both pairings.
For $A$: if $|\sigma|+|\tau|=p+1$ then $\sigma\tau=0$, and the Leibniz rule gives $\tr(\partial\sigma\cdot\tau)=-(-1)^{|\sigma|}\tr(\sigma\,\partial\tau)$; for $j=1$, $\tau$ is the top $\k$ with $\partial1=z$, and $\langle\partial v,1\rangle=\epsilon(v)=\tr(vz)$, since $v=\rho^l$ times the $l$-th term $(-1)^l(\overline G\setminus\rho^l)$ of $z$ is $\overline G$.
For $W$: if $j$ is even, both differentials are $T$, and $\langle\partial\rho^ae_{j-1},\rho^be_{d-j+1}\rangle=\delta_{b,a+1}-\delta_{b,a}=-\langle\rho^ae_{j-1},\partial\rho^be_{d-j+1}\rangle$; if $j\ge3$ is odd, both are $N$ and both sides are $1$; for $j=1$ both sides are $1$.
Equivalently, the pairings are isomorphisms of $d$-extensions $A_{\langle p\rangle}^\vee\cong A_{\langle p\rangle}$ and $W_{\langle d\rangle}^\vee\cong W_{\langle d\rangle}$, identities at both endpoints.

**Definition and properties.**
Let $\psi\colon(A_{\langle p\rangle})_{\mathrm L}\to(W_{\langle d\rangle})_{\mathrm L}$ be the adjoint of $\gamma$, $\langle\psi x,w\rangle=\langle x,\gamma w\rangle$; explicitly, for a face $\sigma$ with $j\ge1$ vertices,
$$
\psi(\sigma)=\sum_{g=0}^{d}\tr_a\overline p\bigl(\sigma\cdot\gamma(\rho^ge_{d-j})\bigr)\,\rho^{g-\varepsilon_j}e_{j-1},\qquad\psi(\varnothing)=a_\gamma=m!.
$$

> **Proposition.** Over $\Z$, $\psi$ is a $G$-equivariant chain map, independent of any choice, with initial component $m!$ and terminal component $1$: $\psi(z)=Ne_{d-1}$. In particular it is coaugmented.

*Proof.* Chain map: $\langle\psi\partial x,w\rangle=\langle\partial x,\gamma w\rangle=s_j\langle x,\gamma\partial w\rangle=s_j\langle\psi x,\partial w\rangle=\langle\partial\psi x,w\rangle$, using that $\gamma$ is a chain map and that the signs agree.
Equivariance follows from that of $\gamma$ and the invariance of the pairings.
The initial component is the terminal component $a_\gamma$ of $\gamma$, which is $m!$ by `st:factorial-comparison`.
The terminal component is dual to the initial component of $\gamma$: $\langle z,\gamma(\rho^ge_0)\rangle=\tr(z\rho^g)=1$ for every $g$, so $\psi(z)=\sum_g\rho^{g-1}e_{d-1}=Ne_{d-1}$. $\square$

No $\Ext$ argument is involved; the only computation is $a_\gamma=m!$.
`psi.py` confirms the proposition for $p\le13$, independently of the sign computation above: a search over signs $\pm1$ and translations $\rho^{c}$ in each degree, applied to $\sum_g\tr(\sigma\cdot\gamma(\rho^ge_{d-j}))\rho^ge_{j-1}$, finds a chain map with all signs $+1$ and translations $\rho^{-\varepsilon_j}$, the translation in degree $1$ being normalized to $1$ (it is a global translation of the positive degrees).

**Explicit formula.**
By the closed formulas in the proof of `st:factorial-comparison`, for $|\sigma|=j$ and $q=\lfloor(d-j)/2\rfloor$, $\psi(\sigma)$ is $q!$ times a signed sum of the $\rho^{g-\varepsilon_j}e_{j-1}$ over the ways to write $\overline G\setminus\sigma$ as
- for $j$ even: $\{\rho^g\}$ together with $q$ disjoint pairs of cyclically consecutive vertices inside $\{\rho^{g+1},\dots,\rho^{g+d}\}$;
- for $j$ odd: $q+1$ disjoint pairs of cyclically consecutive vertices, one of them marked as $\{\rho^g,\rho^{g+1}\}$, the others inside $\{\rho^{g+2},\dots,\rho^{g+d}\}$;

each with the sign $\tr_a\overline p(\sigma\cdot\rho^g\beta)$, where $\beta$ is the corresponding term $\{1\}B(t)$, respectively $\{1,\rho\}B(t)$, of $\gamma(e_{d-j})$.
Maximal number of terms on a face (`psi.py`, $\phi$ with lex representatives):

| $p$ | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|
| $\psi$ | 1 | 2 | 3 | 5 | 6 |
| $\phi$ | 1 | 2 | 4 | 9 | 11 |

The coefficients of $\psi$ are $\pm q!$.
$\psi$ is not normalized for $h_W$ and the representatives, so $(m!)^{-1}\psi\neq\phi$ over $\mathbb F_p$: they differ on all faces for $p=3,5$, and on $98$ of $126$ faces for $p=7$.

## 4. Theorem 15 over any commutative ring

Define $\psi^{\circ r}$ as $(m!)^j\psi$ on the $j$-th block and $(m!)^r$ on the lowest copy of $\k$.
The seam identity of §2 holds with $\alpha=m!$, $\beta=1$, $w_j=(m!)^j$, and $\eta^\circ_r$ sends the lowest copy of $\k$ to $z$ in block $r$, where both sides give $(m!)^rNe_{d-1}$.
So the proof of `st:weighted-splice-comparison` applies verbatim, over $\Z$, and the maps $\psi^{\circ r}$ are coaugmented.
With §1, this gives, over any commutative ring $\k$, a $G$-equivariant chain map
$$
\Nat^{\mathrm c}(p)\xrightarrow{\kappa}\operatorname{colim}\mathcal J^n\xrightarrow{\susp^d\bar c}\susp^d\St^\circ_{\mathrm L}(A_{\langle p\rangle})\xrightarrow{\susp^d\St^\circ_{\mathrm L}(\psi)}\susp^d\St^\circ_{\mathrm L}(W_{\langle d\rangle})\cong\susp^dW^\vee\to\widehat W^\vee,
$$
natural in $\k$, and dually integral natural operations $\widehat W_\Z\to\Nat_\Z(p)$.
It depends only on the representatives `eq:representatives` used for $\xi_1$.

- Over $\Z[1/m!]$, $(m!)^{-1}\psi$ has the endpoint data claimed for $\phi$ in `st:inverse-factorial-comparison`, and `st:weighted-splice-comparison` holds verbatim for it.
- Over $\mathbb F_p$, $\psi^{\circ r}=m!\,\bigl((m!)^{-1}\psi\bigr)^{\circ r}$, and $\St^\circ_{\mathrm L}((m!)^{-1}\psi)$ and $\St^\circ_{\mathrm L}(\phi)$ are equivariantly homotopic: both are equivariant maps from a complex with homology $\k$, generated by the coaugmentation, into $W^\vee$, a complex of injective $\mathbb F_p[G]$-modules concentrated in degrees $\le0$, hence K-injective, so their homotopy classes are maps in $D(\mathbb F_p[G])$ from $\k$ to $\k$, determined by the effect on homology, where both multiply the coaugmentation by $(m!)^{-1}$. Hence the reduction mod $p$ of the integral operations is $m!$ times a family equivariantly homotopic to that of Theorem 15.
- The degeneracy results (`degeneracies.md`, Appendix A) are statements about $c_r$ and are unaffected.

## 5. The old $\Phi$ is the transpose of $\gamma$

The old $\Phi$ (old Prop. 7.1, at commit `8bbd782`), on cyclic representatives of $\chains(\partial\asimplex^r)$, satisfies, in degree $j$ and modulo $p$,
$$
\Phi(A)=(m!)^{-1}u_j\,\overline{\psi(-A)},\qquad u_j=(-1)^{\binom j2}\rho^{\varepsilon_{j+1}},
$$
where $-A$ is the reflected face (with the sign of sorting), $\overline{(-)}$ is the involution $\rho\mapsto\rho^{-1}$, and old $e_j$ is new $e_{j-1}$ (`old_phi.py`, all faces, $p=3,5,7,11$).
So the old $\Phi$ is $(m!)^{-1}\psi$ in other coordinates; its dual formula (old Remark 7.3), with coefficients $\varphi(q)!/\tilde r!$, is the closed formula for $\gamma$ of `st:factorial-comparison`, and the integral old $\phi_n=(\tilde r!)^n\Phi$ (old Prop. 7.4) are the weights of §4.
The recursive $\phi$, normalized for $h_W$, is where the new paper departed from the old one (`recursive_vs_old.md`, "The new $\phi$ is not the old $\Phi$"); the integral version returns to the old map, now with a two-line proof of its endpoint data instead of the closed formulas.

## 6. Consequences for the paper

Replacing $\phi$ by $\psi$ in §4:

| | $\phi$ (current) | $\psi$ |
|---|---|---|
| definition | `st:recursion` with $h_W$ and a basis of representatives | adjoint of $\gamma$ for the two Frobenius pairings |
| depends on choices | yes | no |
| coefficients | $\mathbb F_p$ only (§2) | any commutative ring |
| terminal scalar | $\Ext$ argument, `eq:simplex-extension-class` | dual of the initial component of $\gamma$ |
| coaugmented | no (§2) | yes |
| needs | $h_W$ (brief proof 1 of the README), Lemma 4 | $a_\gamma=m!$, the two pairings |
| explicit formula | none | from Lemma 3 (relevant to decision 4) |
| terms ($p=13$) | up to 11 | up to 6 |

The statement "every comparison map comes from `st:recursion`" would become "directly or by Frobenius transposition".
`eq:simplex-extension-class` and the $\Ext$ subsections would become remarks, unless kept for the interpretation of $[A_{\langle p\rangle}]$.
The paper could then be written over $\Z$ from §3 on, with $\k$ any commutative ring, and with the coefficient change in §6 removed.

## 7. To check

1. The image of $e_0$ under the integral map $\widehat W_\Z\to\Nat_\Z(p)$ (presumably a power of $m!$ times the $p$-fold cup product), with decision 3 of the README.
2. Whether the vanishing on the negative part of $\widehat W$ (`suspension.md`, a support statement for $c_r$, written over $\mathbb F_p$) holds over $\Z$, and whether the integral operations have an interpretation beyond reduction mod $p$.
3. The signs in the explicit formula of §3, written out, if $\psi$ is adopted.
4. A conceptual reason for the reflection and the units $u_j$ in §5 (old orientation conventions; not needed).
5. Compatibility with `suspension.md`: there the constant $m!$ per suspension is the ratio $w_{j+1}/w_j$ of consecutive weights; for $\psi^{\circ r}$ this ratio is again $\alpha/\beta=m!$, so the constant should be unchanged, but the twist $\rho^{\pm m}$ was computed with $\phi$ and should be rechecked with $\psi$.

## Scripts

| Script | Content |
|---|---|
| `coefficients/common.py` | integral models of $\Na\mathrm S(G)$, $\susp^d(W_{\langle d\rangle})_{\mathrm L}$, $h_W$, $\phi$, $\gamma$; representatives (lex or random) |
| `coefficients/lambda.py p [rule] [seeds]` | contraction and projection of $h_W$ over $\Z$; $\phi$ is an integral chain map; $\lambda$, its residue, the content of $\phi$ |
| `coefficients/psi.py p [rule] [seed]` | $\psi$: search of signs and translations, equivariance, $\psi(z)$, comparison with $m!\phi$, normalization, number of terms |
| `coefficients/xi_integral.py p [seed]` | $\xi_1$ over $\Z$ (via `degeneracies/xi.py` with a large modulus): chain map, coefficients, (20), (21) |
| `coefficients/old_phi.py p` | old $\Phi$ against $(m!)^{-1}u_j\overline{\psi(-A)}$ |
