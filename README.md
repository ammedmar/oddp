# oddp

Standalone manuscript in which every comparison map is produced by one recursion, following Federico's notes (`notes/fcm_after_conference.md` at commit `8bbd782`) and the note on recursive uniqueness (Brumfiel–Morgan, Prop. 6.2).
On 17 November 2026 it replaced, on the `recursive` branch, the earlier layout (`main.tex` with `sec/mvp/`, the previous paper in `old/`, the earlier developments in `sec/` and `notes/`); all of it is recoverable from commit `8bbd782` and the other branches.

Compile from the repository root with `latexmk -pdf main.tex` (biblatex with biber).
Conventions are in [LaTeX.md](LaTeX.md).
Section, statement and equation numbers below refer to the PDF compiled on the migration date.

## Layout

The layout is that of `template/`.

| File | Section | Content |
|---|---|---|
| `sec/abstract.tex`, `sec/introduction.tex`, `sec/acknowledgment.tex` | §1 | stubs |
| `sec/simplex-algebra.tex` | §2 Universal simplex algebra | sign convention of the internal hom; $\triangle_a$; augmented chains $N_a$; Frobenius duality ($\mathrm{tr}_A$, $D_A^{\otimes n}$); ordinary chains; enriched functor categories and totalizations; $\mathrm{Nat}(r)$ and the predual $\mathrm{Nat}^{\mathrm{co}}(r)$; transposed models $L_a^r$, $L^r$ |
| `sec/extensions.tex` | §3 Extensions | Ext; realizations $(-)_R$, $(-)_L$; terminal scalar; splicing and $\mathrm{St}^\circ$; tensor product and $\mathrm{St}^\otimes$; linear duality; §3.9 the recursion lemma |
| `sec/minimal-and-simplex.tex` | §4 Minimal and simplex extensions | $W_{\langle 2\rangle}$, $W_{\langle d\rangle}$, $W$; $A_{\langle p\rangle}$ and the notation $\overline G$; $\gamma$ and $[A_{\langle p\rangle}] = (m!)^{-1}y^m$; $\phi$; $\phi^{\circ r}$ and $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$; $\widehat W$ |
| `sec/tensor-and-splice.tex` | §5 Tensor and splice powers of $A_{\langle p\rangle}$ | $\xi_1$, support lemma, insertion identities (20) and (21); $\xi_r$; the stable comparison $c$ |
| `sec/predual-to-resolution.tex` | §6 From the predual to the complete minimal resolution | Frobenius coordinates; projection defect and $\kappa$; assembly (Theorem 15) |
| `sec/degeneracies.tex` | Appendix A Degeneracies | for longest-run representatives (each representative has $1$ at the start of one of its longest runs) the map of Theorem 15 vanishes on degenerate elements, so the operations act on normalized cochains of simplicial sets; added after the migration from `notes/degeneracies.md` |

Infrastructure: `aux/style.tex`, `aux/packages.tex`, `aux/usualcmds.tex` and `aux/usualpapers.bib` are the template's; `aux/commands.tex` holds the commands specific to this manuscript; `aux/bibliography.bib` is the complete bibliography of the earlier layout.
`latexdiff/` and `referee/` are the template's scaffolding.

Not migrated: the supergeometric remark, the augmented operations $\mathrm{Nat}_a$, the Eilenberg–Zilber cooperad subsection, the isomorphism $D^{[n]}$, the remark on the augmented predual, and all earlier developments, which are in commit `8bbd782`.

## The main theorem

Theorem 15 constructs a $G$-equivariant chain map, whose linear dual is a $G$-equivariant chain map $\widehat W \to \mathrm{Nat}(p)$:

$$
\mathrm{Nat}^{\mathrm{co}}(p) \xrightarrow{\kappa} \operatorname{colim}\mathcal J^n \cong \Sigma^d\operatorname{colim}(A_{\langle p\rangle})_L^{\otimes r} \xrightarrow{\Sigma^d\bar c} \Sigma^d\mathrm{St}^\circ_L(A_{\langle p\rangle}) \xrightarrow{\Sigma^d\mathrm{St}^\circ_L(\phi)} \Sigma^d\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong \Sigma^dW^\vee \to \widehat W^\vee
$$

| Factor | Where | Status |
|---|---|---|
| $\kappa$ | §6, Lemma 14 | proved |
| colimit identification | §6 | proved |
| $\bar c$ from $\xi_1$, $\xi_r$, $c_r$ | §5, Proposition 8, Lemmas 9–12, Proposition 13 | proved, including (20) and (21) |
| $\mathrm{St}^\circ_L(\phi)$ | §4, Lemma 4, Proposition 5 | proved; some proofs brief (below) |
| $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$ | §4, Lemma 6 | proved, explicit units $\rho^{-\lceil q/2\rceil}$ |
| $W^\vee \to \widehat W^\vee$ | §4 | proved |

All maps come from the recursion lemma (Lemma 1, §3.9).
The straightening is the choice of representatives (19): $1 \in F$, $\rho^{-1} \notin F$.
The condition $\rho^{-1} \notin F$ is used only in the support lemma (Lemma 9) and fixes the twist $\rho^{-1}$.
Pair subdivision, the cap map, Alexander duality and the old Proposition 7 are not used; they can be recovered from commit `1607164`.

Computer checks (Python, over $\mathbb F_p$; the scripts are not in the repository): $\phi$ and its terminal coefficient for $p = 3, 5, 7$; $\xi_1$, (20), (21) and Lemma 9 for $p = 3, 5, 7$, with random admissible representatives; Lemma 6 for $p = 5$; the recursive $\xi_1$ agrees with the old pair-subdivision formula for $p = 3, 5, 7$.
The scripts for the degeneracy checks are in `notes/degeneracies/` (below).

## Proofs that are complete but brief

1. The polygon contraction $h_W$ (§4): "a direct check shows"; the check should be written.
2. Proposition 5 ($\phi^{\circ r}$ commutes with the splice inclusions): three-sentence seam argument.
3. Lemma 3 (closed formulas for $\gamma$): condensed old proof. Only $a_\gamma = m!$ is needed for the theorem.

The todo on the closed symmetric monoidal structure at the start of §2 remains.

## Decisions needed

1. **Name clash $\pi$.** It denotes the projection $N_a^{\overline p} \to N_a S(G)$ in §6 and the map $\mathrm{St}^\otimes_L \to \operatorname{colim}$ in (27), §5. Which one is renamed, and to what?
2. **Lemma 3.** Keep the closed formulas for $\gamma$, or reduce to $a_\gamma = m!$?
3. **Identification with the Steenrod operations.** Compute the image of $e_0$ (presumably the $p$-fold product) and invoke uniqueness for maps out of $W$; say what the negative (Tate) part of $\widehat W$ gives.
4. **Explicit formulas.** The title promises new formulas for cup-$(p,i)$ products: a statement unwinding the composite (faces, signs, factors $(m!)^j$), and possibly the case $p = 3$.
5. **fastop.** A section on the implementation and complexity, or a change of title. Data so far: $\xi_1$ has at most 1 term on basis elements for $p = 3, 5$ and 2 for $p = 7$; $\phi$ has at most 1, 2, 4 terms for $p = 3, 5, 7$.
6. **Front matter.** Abstract, introduction (organized by the composite above), acknowledgment, MSC classes, keywords, title.
7. **Reference.** Check that "Proposition 6.2" matches the arXiv version cited as `brumfiel2023explicit` (arXiv:2310.03729).
8. **Material left out.** Whether any of the material listed under "Not migrated" should return; see also question 6 of `notes/open_questions.md`.

## Notes

Developments after the migration are in `notes/` (not the earlier `notes/` of commit `8bbd782`).
Labels there refer to `main.tex` at commit `32c3964`.
These files are frozen as of 5 December 2026 (tag `notes-2026-12-05`); the live, reviewed versions are Claude artifacts, linked from the header of each file.

| File | Content |
|---|---|
| `notes/recursive_vs_old.md` | dictionary between the old and the recursive pipelines; where the simplifications happened; the new $\phi$ differs from the old $\Phi$ for $p \ge 5$; differences in scope |
| `notes/open_questions.md` | six questions: augmented setting, degeneracies, coefficients, $p = 2$, suspension, material from old §8; questions 1 to 5 explored, with status |
| `notes/aug_vs_non_aug.md` | question 1: ordinary operations are the restriction of augmented ones along $\iota$, which is $d$-periodicity in $D(G)$; signs and $[\iota]$ to check |
| `notes/degeneracies.md`, `notes/degeneracies/` | question 2: descent to normalized cochains reduced to a local identity (L) for $\xi_1$; proved for $p = 3, 5$; for $p = 7$ it fails, with the descent, for 1024 of the 9216 choices of representatives; proved for every odd $p$, termwise, when each representative has $1$ at the start of one of its longest runs (e.g. the lexicographically minimal ones); Python scripts |
| `notes/coefficients.md`, `notes/coefficients/` | question 3: everything but $\phi$ is integral; the terminal scalar of the recursive $\phi$ is an integer $\equiv (m!)^{-1}$ mod $p$ depending on the representatives, so the weights fail outside $\mathbb F_p$; the Frobenius transpose $\psi$ of $\gamma$ (initial $m!$, terminal $1$, no choices) gives Theorem 15 over any commutative ring; the old $\Phi$ is $(m!)^{-1}\psi$ up to a reflection and units; Python scripts |
| `notes/suspension.md`, `notes/suspension/` | question 5: the cones insert $\varnothing$ as first or last Frobenius column; $S_R\mu(e_{q+d}) = \pm m!\,\rho^m\mu(e_q)$ and $S_L\mu(e_{q+d}) = \pm m!\,\rho^{-m}\mu(e_q)$ for the dual $\mu$ of Theorem 15; $\mu(e_q) = 0$ for $q < 0$, so Theorem 15 factors through $W$; global signs open; Python scripts |
| `notes/even_prime.md`, `notes/even_prime/` | question 4: for $p = 2$ over $\mathbb F_2$, with $W_{\langle 1\rangle} = A_{\langle 2\rangle}$, the map sends $e_i$ to Steenrod's cup-$i$ coproduct (surjection element $(\rho,1,\rho,\dots)$) and the negative part to $0$; the Frobenius columns are the $U^0 \sqcup U^1$ of fast Sq; Python check for $n \le 7$ |
