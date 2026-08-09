# Guide for the aug7.tex rewrite

## Scope

Section 1 of sec/aug7.tex is fixed and must not be changed.
It supplies the predual
\[
\operatorname{pNat}_N(p)\cong\operatorname{Tot}^{\oplus}(L_\bullet)
\]
and the identification
\[
\operatorname{Nat}_N(p)\cong\bigl(\operatorname{pNat}_N(p)\bigr)^\vee.
\]
The work in dk.tex is independent and must be ignored.

The only objective of Sections 2 and 3 is to construct an equivariant chain map
\[
\operatorname{pNat}_N(p)\longrightarrow\widehat W^\vee
\]
where \(\widehat W\) is the complete minimal resolution of \(\mathbb F_p\) over \(\mathbb F_p[C_p]\).
Its linear dual is the corresponding map
\[
\widehat W\longrightarrow\operatorname{Nat}_N(p).
\]
A factorization through the connective resolution is outside the scope of this rewrite.
In particular, the image of \(e_0\in\widehat W\) is not required to be a cycle: the chain-map identity at \(e_0\) is the image of \(\partial e_0=Ne_{-1}\).

The proof of the predual lemma in fixed Section 1 should eventually distinguish the transpose of the unsigned semisimplicial differential from the totalization signs.
This correction is deferred until Section 1 is reopened.

## Fixed conventions

Linear duality means
\[
C^\vee=\operatorname{Hom}_{\mathbb F_p}(C,\mathbb F_p), \qquad (C^\vee)_q=\operatorname{Hom}_{\mathbb F_p}(C_{-q},\mathbb F_p).
\]
Every suspension is written explicitly.

The notation \(W\) denotes the connective minimal free resolution with external augmentation.
The notation \(\widehat W\) denotes the complete two-sided minimal resolution.
The quotient \(\widehat W\to W\) induces \(W^\vee\to\widehat W^\vee\).

Write \(d=p-1\).
Block translation and its linear dual are displayed as
\[
\widehat W\xrightarrow{\ \cong\ }\Sigma^{-d}\widehat W, \qquad \Sigma^d\widehat W^\vee\xrightarrow{\ \cong\ }\widehat W^\vee.
\]

The splice \(E\circ F\) places \(E\) to the left of \(F\).
All extension diagrams use left-pointing arrows.
Ordinary maps of chain complexes use the usual right-pointing arrows.

The symbol \(R_r\) denotes only the free middle complex of the \(r\)-fold simplex extension.
There is no infinite splice complex \(R\) in the main construction.
No notation for a dual-splice object or for the period colimit is introduced.

## The construction

For each \(n\geq0\), the map on the summand \(\Sigma^nL_n\) is the finite composite
\[
\Sigma^nL_n\xrightarrow{\ \kappa_n\ }\mathcal J^n\longrightarrow\Sigma^{-nd}\bigl(\mathbb F_p\oplus\Sigma R_{n+1}\bigr)\longrightarrow\widehat W^\vee.
\]
Here
\[
\mathcal J^n=\Sigma^{-nd}N_a\bigl(\mathrm S(G)^{*(n+1)}\bigr).
\]

The last arrow is obtained from the following explicit factorization:
\[
\Sigma^{-nd}\bigl(\mathbb F_p\oplus\Sigma R_{n+1}\bigr)\longrightarrow\operatorname*{colim}_{r}\Sigma^{-(r-1)d}\bigl(\mathbb F_p\oplus\Sigma R_r\bigr)\longrightarrow\Sigma^dW^\vee\longrightarrow\Sigma^d\widehat W^\vee\xrightarrow{\ \cong\ }\widehat W^\vee.
\]

The construction uses four pieces of data.

### 1. Projection defect

Projection from the full simplex to its boundary satisfies
\[
\pi\partial-\partial\pi=z\omega_{p-1}.
\]
The cochain \(\omega_{p-1}\) defines the semisimplicial faces of \(L_\bullet\), while the fundamental cycle \(z\) defines the cofaces of \(\mathcal J^\bullet\).
After the totalization signs are included, this identity makes the maps
\[
\kappa_n\colon\Sigma^nL_n\longrightarrow\mathcal J^n
\]
compatible with the differential of \(\operatorname{Tot}^{\oplus}(L_\bullet)\).

### 2. Finite join maps

A self-dual equivariant straightening gives maps
\[
c_r\colon N_a\bigl(\mathrm S(G)^{*r}\bigr)\longrightarrow\mathbb F_p\oplus\Sigma R_r.
\]
After the required factorwise cyclic correction, insertion of the fundamental cycle in any join factor is carried to the structure map of the period diagram.
The required straightening statement must include existence, the two complementary fundamental-cycle identities, and compatibility with translation by one splice block.
The regraded maps therefore form a cocone on \(\mathcal J^\bullet\).

Only these finite join maps are needed.
The infinite join and its comparison with an infinite splice resolution are not part of the construction.

### 3. Alexander duality

The \(r\)-th period stage is identified with the suspended linear dual of the \(r\)-th terminally completed splice:
\[
\Sigma^{-(r-1)d}\bigl(\mathbb F_p\oplus\Sigma R_r\bigr)\xrightarrow{\ \cong\ }\Sigma^d\bigl(R_r\oplus\Sigma^{rd}\mathbb F_p\bigr)^\vee.
\]
Under this identification, the period structure map corresponds to the linear dual of the canonical projection from stage \(r+1\) to stage \(r\).

The suspension \(\Sigma^d\) is forced by the finite-stage grading.
It must not be suppressed.

### 4. Comparison with the minimal extension

Choose a comparison from the minimal \(d\)-extension to the simplex \(d\)-extension which is the identity at the initial endpoint.
Its terminal scalar is nonzero and is governed by the Euler class of the reduced regular representation.
Iterated splicing gives a map of projection diagrams.
After linear duality and the explicit suspension \(\Sigma^d\), its colimit is
\[
\operatorname*{colim}_{r}\Sigma^d\bigl(R_r\oplus\Sigma^{rd}\mathbb F_p\bigr)^\vee\longrightarrow\Sigma^dW^\vee.
\]
The quotient \(\widehat W\to W\) and complete periodicity then give
\[
\Sigma^dW^\vee\longrightarrow\Sigma^d\widehat W^\vee\xrightarrow{\ \cong\ }\widehat W^\vee.
\]

## Proof obligations

The construction is complete once the following three claims are proved with the chosen signs.

1. The tensor-power expansion of
\[
\pi\partial-\partial\pi=z\omega_{p-1}
\]
identifies the internal boundary defect of the \(\kappa_n\) with the horizontal differential of the predual.
The term from the \(i\)-th tensor factor must carry exactly the sign of the \(i\)-th semisimplicial face after totalization.

2. The self-dual straightening, including the factorwise cyclic correction, carries insertion of \(z\) in every position to the period structure map.
This must follow from the two complementary fundamental-cycle identities together with compatibility with translation by one splice block.

3. Alexander duality respects the differentials at the splice seams and identifies the period maps with the linear duals of the projections.
The comparison of the minimal and simplex extensions must commute with these projections.

No assertion about a connective factorization is required.

## Writing constraints

- Preserve Section 1 of sec/aug7.tex exactly.
- Establish well-typed statements before expanding proofs.
- Do not introduce new mathematical notation without Anibal's approval.
- Keep all suspensions explicit.
- Use LaTeX.md conventions.
- Do not break the content of a display equation across source lines.
- Keep finite joins, finite splices, projection maps, period maps, and linear duality visibly distinct.
- Treat every sign-dependent formula as a proof obligation.
