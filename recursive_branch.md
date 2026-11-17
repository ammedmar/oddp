# The `recursive` branch

Status record for the reorganization of the manuscript in which every comparison map is produced by one recursion (Option A of `notes/fcm_after_conference_analysis.md`), following Federico's notes in `notes/fcm_after_conference.md` and the note on recursive uniqueness (Brumfiel–Morgan, Prop. 6.2).
The reading draft that preceded the migration is `notes/recursive_route.tex`.

Last updated: 17 November 2026. Numbers below refer to the PDF compiled from `main.tex` on this date.

## What `main.tex` compiles

`main.tex` loads exactly five section files, all in `sec/mvp/`:

| File | Section | Content |
|---|---|---|
| `sec/mvp/1-simplex-algebra.tex` | §1 Universal simplex algebra | sign convention of the internal hom; $\triangle_a$; augmented chains $N_a$; Frobenius duality ($\mathrm{tr}_A$, $D_A^{\otimes n}$); ordinary chains; enriched functor categories and totalizations; $\mathrm{Nat}(r)$ and the predual $\mathrm{Nat}^{\mathrm{co}}(r)$; transposed models $L_a^r$, $L^r$ |
| `sec/mvp/2-extensions.tex` | §2 Extensions | Ext; realizations $(-)_R$, $(-)_L$; terminal scalar; splicing and $\mathrm{St}^\circ$; tensor product and $\mathrm{St}^\otimes$; linear duality; §2.9 the recursion lemma |
| `sec/mvp/3-minimal-and-simplex.tex` | §3 Minimal and simplex extensions | $W_{\langle 2\rangle}$, $W_{\langle d\rangle}$, $W$; $A_{\langle p\rangle}$ and the notation $\overline G$; §3.4 $\gamma$ and $[A_{\langle p\rangle}] = (m!)^{-1}y^m$; §3.5 $\phi$; §3.6 $\phi^{\circ r}$ and $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$; §3.7 $\widehat W$ |
| `sec/mvp/4-tensor-and-splice.tex` | §4 Tensor and splice powers of $A_{\langle p\rangle}$ | §4.1 $\xi_1$, support lemma, insertion identities (19) and (20); §4.2 $\xi_r$; §4.3 the stable comparison $c$ |
| `sec/mvp/5-predual-to-resolution.tex` | §5 From the predual to the complete minimal resolution | Frobenius coordinates; projection defect and $\kappa$; assembly (Theorem 15) |

Infrastructure: `aux/packages.tex`, `aux/style.tex`, `aux/usualcmds.tex`, `aux/commands.tex`, `aux/usualpapers.bib`, `aux/bibliography.bib`.

The five files were extracted on 17 November from `sec/preduals.tex`, `sec/duality.tex`, `sec/extensions.tex`, `sec/recursion.tex`, `sec/factorial.tex`, `sec/tensor_splice.tex` and `sec/second.tex`, keeping only what the main theorem uses and removing commented-out material.
Left out: the supergeometric remark, the augmented operations $\mathrm{Nat}_a$, the Eilenberg–Zilber cooperad subsection, the isomorphism $D^{[n]}$, the remark on the augmented predual at the end of §3 of the old layout, and the "Ignore below" tails.
**Every other `.tex` file in `sec/`, including those seven sources, is not loaded and is superseded for this branch.** Edit `sec/mvp/` only.

## The main theorem

Theorem 15 constructs a $G$-equivariant chain map, whose linear dual is a $G$-equivariant chain map $\widehat W \to \mathrm{Nat}(p)$:

$$
\mathrm{Nat}^{\mathrm{co}}(p) \xrightarrow{\kappa} \operatorname{colim}\mathcal J^n \cong \Sigma^d\operatorname{colim}(A_{\langle p\rangle})_L^{\otimes r} \xrightarrow{\Sigma^d\bar c} \Sigma^d\mathrm{St}^\circ_L(A_{\langle p\rangle}) \xrightarrow{\Sigma^d\mathrm{St}^\circ_L(\phi)} \Sigma^d\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong \Sigma^dW^\vee \to \widehat W^\vee
$$

| Factor | Where | Status |
|---|---|---|
| $\kappa$ | §5.1–5.2, Lemma 14 | proved |
| colimit identification | §5.3 | proved |
| $\bar c$ from $\xi_1$, $\xi_r$, $c_r$ | §4, Proposition 8, Lemmas 9–12, Proposition 13 | proved, including (19) and (20) |
| $\mathrm{St}^\circ_L(\phi)$ | §3.5–3.6, Lemma 4, Proposition 5 | proved; some proofs brief (below) |
| $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$ | §3.6, Lemma 6 | proved, explicit units $\rho^{-\lceil q/2\rceil}$ |
| $W^\vee \to \widehat W^\vee$ | §3.7 | proved |

All maps come from the recursion lemma (Lemma 1, §2.9).
The straightening is the choice of representatives (18): $1 \in F$, $\rho^{-1} \notin F$.
The condition $\rho^{-1} \notin F$ is used only in the support lemma (Lemma 9) and fixes the twist $\rho^{-1}$.
Pair subdivision, the cap map, Alexander duality and the old Proposition 7 are no longer used; they can be recovered from commit `1607164`.

Computer checks (Python, over $\mathbb F_p$): $\phi$ and its terminal coefficient for $p = 3, 5, 7$; $\xi_1$, (19), (20) and Lemma 9 for $p = 3, 5, 7$, with random admissible representatives; Lemma 6 for $p = 5$; the recursive $\xi_1$ agrees with the old pair-subdivision formula for $p = 3, 5, 7$.

## Proofs that are complete but brief

1. The polygon contraction $h_W$ (§3.5): "a direct check shows"; the check should be written.
2. Proposition 5 ($\phi^{\circ r}$ commutes with the splice inclusions): three-sentence seam argument.
3. Lemma 3 (closed formulas for $\gamma$): condensed old proof. Only $a_\gamma = m!$ is needed for the theorem.

The sign convention of the internal hom, used in Lemma 6, is now stated at the start of §1 (the todo on the closed symmetric monoidal structure remains).

## Consistency check (17 November)

- Faces of the simplex extension are subsets of $\overline G$ (the object $\overline p$ of $\triangle_a$ with elements $1, \rho, \dots, \rho^d$); the product of $N_a^{\overline G}$ is juxtaposition; $h$ is left multiplication by $\{1\}$. No bracket notation for augmented faces; $\ast$ only denotes ordinal sum.
- §5.1 writes faces as subsets of $\overline G$, uses $N_a^{\overline p}$, and cites the Frobenius isomorphism of §1.1.3.
- No punctuation inside display math, no double spaces, no commented-out material in `sec/mvp/`.
- All cross-references resolve.

## Decisions needed

1. **Name clash $\pi$.** It denotes the projection $N_a^{\overline p} \to N_a S(G)$ in §5.2 and the map $\mathrm{St}^\otimes_L \to \operatorname{colim}$ in (26), §4.3. Which one is renamed, and to what?
2. **Lemma 3.** Keep the closed formulas for $\gamma$, or reduce to $a_\gamma = m!$?
3. **Identification with the Steenrod operations.** Compute the image of $e_0$ (presumably the $p$-fold product) and invoke uniqueness for maps out of $W$; say what the negative (Tate) part of $\widehat W$ gives.
4. **Explicit formulas.** The title promises new formulas for cup-$(p,i)$ products: a statement unwinding the composite (faces, signs, factors $(m!)^j$), and possibly the case $p = 3$.
5. **fastop.** A section on the implementation and complexity, or a change of title. Data so far: $\xi_1$ has at most 1 term on basis elements for $p = 3, 5$ and 2 for $p = 7$; $\phi$ has at most 1, 2, 4 terms for $p = 3, 5, 7$.
6. **Front matter.** Abstract, introduction (organized by the composite above), `\maketitle` (currently commented out), title.
7. **Reference.** Check that "Proposition 6.2" matches the arXiv version cited as `brumfiel2023explicit` (arXiv:2310.03729).
8. **Material left out.** Whether any of the material listed above (for instance $\mathrm{Nat}_a$, or the Eilenberg–Zilber cooperads) should return in a later version.

## Commits on this branch

- `62da3ff` analysis of Federico's notes and the reading draft
- `2846ca3` recursion lemma
- `5c3e4cf` $\phi$ replaces Alexander duality
- `9f9a335` $\xi_1$ by recursion, pair subdivision removed
- `fd7680f` $\overline G$ notation, $h$ as left multiplication
- `714edc9` explicit isomorphism $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$
- `d6297f4` proof of (20) via the support lemma
- `1c80dcc` consistency pass and first version of this file
- reorganization into `sec/mvp/` (next commit)

The branch is local; `anibal`, which it starts from, is not on GitHub.
