# The recursive paper versus the old paper

> **Frozen on 5 December 2026** (tag `notes-2026-12-05`, commit `a7c7688`). The live version, reviewed against the paper, is the Claude artifact https://claude.ai/artifact/WgopNbyeZfxX1PJeE2joa5; edit that, not this file.

Comparison of `main.tex` on the `recursive` branch (commit `32c3964`) with `old/oddp.tex` (recoverable from commit `8bbd782`).
Old section numbers refer to `old/sec/`; new statement and equation numbers to the PDF of `main.tex` on 17 November 2026.

## The two pipelines

Old (§§4–7), written in the direction of the dual map $\Psi$:

$$
\chains(\asimplex^{n})^{\ot r}_{\interior}\xrightarrow{\beta\circ\alpha}\chains(\partial\asimplex^{r})^{\ot n}\xrightarrow{\psi}\Per{r}\xrightarrow{\phi}\Waug{r}
$$

New (§§4–6):

$$
\Nat^{\mathrm c}(p)\xrightarrow{\kappa}\operatorname{colim}\mathcal J^n\xrightarrow{\Sigma^d\bar c}\Sigma^d\St^\circ_L(A_{\langle p\rangle})\xrightarrow{\Sigma^d\St^\circ_L(\phi)}\Sigma^d\St^\circ_L(W_{\langle d\rangle})\cong\Sigma^dW^\vee\to\widehat W^\vee
$$

## Correspondence

| Old | New | Comment |
|---|---|---|
| $\chains(\partial\asimplex^r)$, augmentation $\varnothing$ | $\Sigma^d(A_{\langle p\rangle})_L\cong N_a\mathrm S(G)$ | same complex; $\partial\sigma$ becomes $z=\partial\overline G$ |
| $\Per{r}$ (§6, after Brown) with all cofaces equal | $\St^\circ_L(A_{\langle p\rangle})$ with the splice inclusions $\eta^\circ_r$ | the periodic resolution is the splice stabilization of the simplex extension |
| $\Waug{r}$ with $\theta$, $e_0\mapsto Ne_{r-1}$ | $(W_{\langle d\rangle}^{\circ r})_L$ with $\eta^\circ_r$ | old $e_q$ is new $e_{q-1}$; old $R$ is new $\k$ |
| directed system $\Sigma^{\bullet(r-1)}\Wdualaug{r}$ with $\theta^\vee$ (connected diagonals, §3.3) | $\St^\circ_L(W_{\langle d\rangle})\cong W^\vee$ (Lemma 6) | explicit units $\rho^{-\lceil q/2\rceil}$ fix the sign marked "needs revision" in the old text |
| $\Wst(r)$ and the quotient $\Wst(r)\ot C\to\Sigma^{\bullet(r-1)}\Wdualaug{r}\ot C$ | $\widehat W$ and the dual of $\widehat W\to W$ | factoring through $\Sigma^dW^\vee$ is the old vanishing of negative operations (incorrect, see `aug_vs_non_aug.md`) |
| $\Phi$ and $\phi_n=(\tilde r!)^n\Phi$ (Props. 7.1, 7.4) | $\phi$ (Lemma 4) and $\phi^{\circ r}$ with weights $(m!)^j$ (Prop. 5) | same weighting, per block; $\tilde r=m$ |
| direct check $\Phi(\partial\sigma)=(\tilde r!)^{-1}Ne_{r-1}$ | $\gamma$, $a_\gamma=m!$, $[A_{\langle p\rangle}]=(m!)^{-1}y^m$ (Lemma 3, (6)) | terminal scalar from the Ext class |
| weak codegeneracy $\xi$ (Def. 6.3) | $\xi_1$ (Def. 7) | |
| axiom (1): join in low degrees | Prop. 8: product of $N_a^{\overline G}$ in degrees $\le d$ | |
| axiom (3): $\xi(\tau\ot\partial\sigma)=\tau$ | (20) | |
| axiom (2): $\xi(\partial\sigma\ot\rho^{-1}\tau)=\tau$ | (21), Lemma 10, via the support Lemma 9 | |
| $r$-cyclic straightening with duality | representatives (19): $1\in F$, $\rho^{-1}\notin F$ | bijective: $x_\tau=\rho^k$ corresponds to the representative $\rho^{-k}\tau$ |
| $\psi\circ\beta$, $\beta=\rho^0\ot\rho^{-1}\ot\cdots$ | $c_r$, $c_{r+1}=\xi_r(\id\ot\rho^{-1}c_r)$ | equal by equivariance, e.g. $c_3=\xi(a_0\ot\xi(\rho^{-1}a_1\ot\rho^{-2}a_2))$ |
| cofaces $\d^i$: insert $\partial\sigma$, twist later factors by $\rho^{-1}$ | $\delta^\eta_i$: insert $z$, no twist | the twist moved into $c_r$ |
| $\alpha$: relabelling $\simplex^n*\cdots*\simplex^n\cong\simplex^{r}*\cdots$ | grid transposition $\tau^r$ (12) | now an isomorphism of monoidal functors |
| Alexander duality $\alex$ | Frobenius duality $\mathrm D_A$ from $\tr_A$ | used only for the coordinates (22), no longer inside $\xi$ |
| quotient by non-interior generators; faces of degree $r-1$ on interior simplices | projection $\pi$ killing $\overline G$; defect (24) absorbed by the horizontal differential | |
| Lemma 4.6 (proof TBD), Thm. 4.7 (suspension part TBD) | Lemma 14, Theorem 15 | stability built into $\St^\circ$ and $\widehat W$ |

## Where the simplifications happened

1. $\Per{r}$, its cosemisimplicial structure and the endomorphisms $\theta$ are $\St^\circ_L$ of two $d$-extensions; coface identities become compatibility with $\eta^\circ_r$ (Prop. 5).
2. The old $\xi$ was $g_*\circ s_*^{\Psd}\circ(\id\ot\alex)$, and axiom (2) required Lemma 6.5 and the duality condition on the assemblage map $g$. The new $\xi_1$ is the unique normalized map for the contraction given by multiplication by $\{1\}$ and the basis of representatives. The straightening survives only as the choice of basis; the duality condition is used only in Lemma 9. The README records a computer check that both agree for $p=3,5,7$.
3. $c_r$ equals the old right-nested $\psi\circ\beta$. The old $\psi$ implicitly required $\xi$ on later blocks of $\Per{r}$; this is now $\xi_r$ (Lemma 11), and the coface compatibility, a one-line proof in the old paper, is Prop. 13.
4. The closed formulas $\phi_e$, $\phi_o$, $\varphi(q)!/\tilde r!$ with coefficients in $\bZ[1/\tilde r!]$ are replaced by the recursion with the polygon contraction $h_W$ plus the Ext argument.
5. Interior simplices, Alexander duality on cochains, Lemma 4.6 and Thm. 4.7 are replaced by the universal predual $\Nat^{\mathrm c}(p)$, its transposed model and the single graded projection $\kappa$ (Lemma 14).

## The new $\phi$ is not the old $\Phi$ for $p\ge5$

For $p=5$: new $\phi(\{1\})=h_W(1)=e_0$; old $\Phi([0])=\tfrac12(1+\rho^3)e_1$ (old indexing).
For $p=3$ they agree, e.g. $\Phi([1,2])=\rho e_2$.
Both have the same endpoint scalars, so they are expected to induce the same operations in cohomology, but the chain-level formulas, and hence those of the old implementation, differ.
The README's computer checks cover $\xi$ but not $\phi$.
The old dual formula (Remark 7.3), $\Phi^\vee(e_q^\vee)=\frac{\varphi(q)!}{\tilde r!}\sum_{A\in L_q}A^\vee$, has no counterpart for the new $\phi$ yet.

## Scope

1. **Inputs.** Old: augmented simplicial $\diag_p$-coalgebras (free modules on sets, pointed sets, signed sets), normalized chains via $X^{\mathrm{nd}}$. New: semisimplicial sets, through $\Z[X]$. The restriction to sets is intentional.
2. **Augmentation.** Old: the point of the paper. New: $\Nat_a$ not migrated; at `8bbd782` the augmented predual gave $W\to\Nat_a(p)$, without suspension (`sec/second.tex`). See question 1.
3. **Degeneracies.** Old: passes to $X^{\mathrm{nd}}$ without proving compatibility. New: semisimplicial; descent explicitly not asserted at `8bbd782`. It is not clear that either construction is compatible with degeneracies. See question 2.
4. **Coefficients.** Old: commutative ring $R$, $\bZ[1/\tilde r!]$ for $\Phi$, integral $\phi_n$. New: $\k=\mathbb F_p$ from §3 on, although $h_A$, $h_W$ are integral; over $\Z$ the recursive $\phi$ is integral, but its terminal scalar is an integer congruent to $(m!)^{-1}$ only mod $p$, so the weights $(m!)^j$ fail outside $\mathbb F_p$. See question 3 and `coefficients.md`, where the Frobenius transpose of $\gamma$ replaces $\phi$ over any ring and is shown to be the old $\Phi$ up to a reflection and units.
5. **The prime 2.** Old: $p=2$ over $\bF_2$ (§8.3), recovering fast Sq. New: odd $p$ only; restricting to odd $p$ is a good simplification. See question 4.
6. **Naturality and suspension.** Naturality is not a scope difference: a map $\widehat W\to\Nat(p)$ is, by the Yoneda lemma, the same as a natural family of operations on semisimplicial cochains, so the old naturality is absorbed in the definition of $\Nat(p)$. The substantive difference is suspension: the old Thm. 4.7 asserted (proof TBD) $\mu\circ\sus{}=c\cdot\sus{\ot r}\circ\mu$ and $\mu\circ\susp{}=c\cdot\rho(\susp{\ot r}\circ\mu)$; the new paper states nothing. See question 5.
7. **Not migrated.** Kan spectra (§8.4), map from the Milgram resolution (§8.2), homotopy retractions (§8.1), comparison with May–Steenrod (§8.5), timings (§8.6). See question 6.

## Open questions

Moved to `open_questions.md`; the question numbers above refer to that file.
