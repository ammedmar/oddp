# The `recursive` branch

Status record for the reorganization of the manuscript in which every comparison map is produced by one recursion (Option A of `notes/fcm_after_conference_analysis.md`), following Federico's notes in `notes/fcm_after_conference.md` and the note on recursive uniqueness (Brumfiel–Morgan, Prop. 6.2).
The reading draft that preceded the migration is `notes/recursive_route.tex`.

Last updated: 17 November 2026.

## What `main.tex` compiles

The repository contains many loose attempts in `sec/`.
**Only the following files are part of the manuscript on this branch.**

| File | Loaded by | Content |
|---|---|---|
| `sec/preduals.tex` | `main.tex` | §1 Universal simplex algebra: the augmented simplex category, chains and cochains, totalizations, natural operations and their preduals, transposed models, Eilenberg–Zilber (co)operads |
| `sec/duality.tex` | `main.tex` | §2 Dualities, §2.1 Frobenius duality: the trace and the isomorphism $D_A^{\otimes n}$ |
| `sec/extensions.tex` | `main.tex` | §2.2 Extensions (Ext, realizations, splicing, stabilizations, tensor product, linear duality); frame of §2.4 (basic, minimal and simplex extensions, the notation $\overline G$) |
| `sec/recursion.tex` | `sec/extensions.tex` | §2.3 Recursive constructions: the recursion lemma |
| `sec/factorial.tex` | `sec/extensions.tex` | §2.4.4–2.4.7: $\gamma$ and the class $(m!)^{-1}y^m$; $\phi$; $\phi^{\circ r}$; $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$; the complete minimal resolution |
| `sec/tensor_splice.tex` | `sec/extensions.tex` | §2.5: $\xi_1$ by recursion, support lemma, the two insertion identities; $\xi_r$; the stable comparison $c$ |
| `sec/second.tex` | `main.tex` | §3: Frobenius coordinates on the predual, the projection defect and $\kappa$, assembly (main theorem) |

Infrastructure: `aux/packages.tex`, `aux/style.tex`, `aux/usualcmds.tex`, `aux/commands.tex`, `aux/usualpapers.bib`, `aux/bibliography.bib`.

Every other file in `sec/` (`July30b.tex`, `aug*.tex`, `cap.tex`, `subdivisions*.tex`, `explicit.tex`, `first_claude.tex`, `temporary.tex`, ...) is **not** loaded and is not part of the manuscript.

## The main theorem

Theorem 3.4 constructs a $G$-equivariant chain map, whose linear dual is a $G$-equivariant chain map $\widehat W \to \mathrm{Nat}(p)$:

$$
\mathrm{Nat}^{\mathrm{co}}(p) \xrightarrow{\kappa} \operatorname{colim}\mathcal J^n \cong \Sigma^d\operatorname{colim}(A_{\langle p\rangle})_L^{\otimes r} \xrightarrow{\Sigma^d\bar c} \Sigma^d\mathrm{St}^\circ_L(A_{\langle p\rangle}) \xrightarrow{\Sigma^d\mathrm{St}^\circ_L(\phi)} \Sigma^d\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong \Sigma^dW^\vee \to \widehat W^\vee
$$

| Factor | Where | Status |
|---|---|---|
| $\kappa$ | §3.1–3.2, Lemma 3.1 | proved |
| colimit identification | §3.3 | proved |
| $\bar c$ from $\xi_1$, $\xi_r$, $c_r$ | §2.5 | proved; insertion identities (21) and (22) proved |
| $\mathrm{St}^\circ_L(\phi)$ | §2.4.5–2.4.6 | proved; some proofs brief (below) |
| $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$ | §2.4.6, Lemma 6 | proved with explicit units $\rho^{-\lceil q/2\rceil}$ |
| $W^\vee \to \widehat W^\vee$ | §2.4.7 | proved |

All maps come from the recursion lemma (§2.3).
The straightening is the choice of representatives (20): $1 \in F$, $\rho^{-1} \notin F$.
The condition $\rho^{-1} \notin F$ is used only in the support lemma (Lemma 9) and fixes the twist $\rho^{-1}$.
Pair subdivision, the cap map, Alexander duality and the old Proposition 7 are no longer used; they can be recovered from commit `1607164`.

Computer checks (Python, over $\mathbb F_p$): $\phi$ and its terminal coefficient for $p = 3, 5, 7$; $\xi_1$, (21), (22) and the support lemma for $p = 3, 5, 7$, with random admissible representatives; Lemma 6 for $p = 5$; the recursive $\xi_1$ agrees with the old pair-subdivision formula for $p = 3, 5, 7$.

## Proofs that are complete but brief

1. The polygon contraction $h_W$ (§2.4.5): "a direct check shows"; the check should be written.
2. Proposition 5 ($\phi^{\circ r}$ commutes with the splice inclusions): three-sentence seam argument.
3. Lemma 3 (closed formulas for $\gamma$): condensed old proof. Only $a_\gamma = m!$ is needed for the theorem.
4. The sign convention $\partial\varphi = -(-1)^{|\varphi|}\varphi\partial$ for the internal hom, used in Lemma 6, is not stated in §1 (§1 has a todo for the closed symmetric monoidal structure).

## Consistency check (17 November)

Done:
- Faces of the simplex extension are subsets of $\overline G$ (the object $\overline p$ of $\triangle_a$ with elements $1, \rho, \dots, \rho^d$); the product of $N_a^{\overline G}$ is juxtaposition; $h$ is left multiplication by $\{1\}$. No bracket notation for augmented faces, and $\ast$ only denotes ordinal sum.
- §3.1 writes faces as subsets of $\overline G$, uses $N_a^{\overline p}$ consistently, and cites the Frobenius isomorphism of §2.1.
- No punctuation inside display math in the loaded files, no double spaces.
- All cross-references resolve.

Not done (need a decision, see below): the two uses of $\pi$, the fate of `duality.tex`, the unused material.

## Decisions needed

1. **Name clash $\pi$.** It denotes the projection $N_a^{\overline p} \to N_a S(G)$ in §3.2 and the map $\mathrm{St}^\otimes_L \to \operatorname{colim}$ in (cosemisimplicial-factorization), §2.5.3. Which one is renamed, and to what?
2. **`duality.tex`.** Only the trace and $D_A^{\otimes n}$ are used (in §3.1). The isomorphism $D^{[n]}$ is unused. Keep §2 "Dualities" as a short section, or move the trace into §3.1 and make extensions the topic of §2?
3. **Unused material.** $\mathrm{Nat}_a$, the Eilenberg–Zilber cooperad subsection and the supergeometric remark (§1); the "Ignore below" tails in `extensions.tex` and `tensor_splice.tex`. Remove, or keep for a later version?
4. **Lemma 3.** Keep the closed formulas for $\gamma$, or reduce to $a_\gamma = m!$?
5. **Identification with the Steenrod operations.** Compute the image of $e_0$ (presumably the $p$-fold product) and invoke uniqueness for maps out of $W$; say what the negative (Tate) part of $\widehat W$ gives.
6. **Explicit formulas.** The title promises new formulas for cup-$(p,i)$ products: a statement unwinding the composite (faces, signs, factors $(m!)^j$), and possibly the case $p = 3$.
7. **fastop.** A section on the implementation and complexity, or a change of title. Data so far: $\xi_1$ has at most 1 term on basis elements for $p = 3, 5$ and 2 for $p = 7$; $\phi$ has at most 1, 2, 4 terms for $p = 3, 5, 7$.
8. **Front matter.** Abstract, introduction (organized by the composite above), `\maketitle` (currently commented out), title.
9. **Reference.** Check that "Proposition 6.2" matches the arXiv version cited as `brumfiel2023explicit` (arXiv:2310.03729).

## Commits on this branch

- `62da3ff` analysis of Federico's notes and the reading draft
- `2846ca3` recursion lemma
- `5c3e4cf` $\phi$ replaces Alexander duality
- `9f9a335` $\xi_1$ by recursion, pair subdivision removed
- `fd7680f` $\overline G$ notation, $h$ as left multiplication
- `714edc9` explicit isomorphism $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$
- `d6297f4` proof of (22) via the support lemma
- consistency check and this file (next commit)

The branch is local; `anibal`, which it starts from, is not on GitHub.
