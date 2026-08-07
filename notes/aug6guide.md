# Guide for the `aug6.tex` rewrite

## Purpose

The architecture of `sec/aug5.tex` can be completed after replacing its provisional dual-splice object by the projection and period diagrams determined by the iterated extensions.
Alexander duality identifies the period diagram with the explicitly suspended linear dual of the projection diagram.
The self-dual cyclic twist must still be restored, and the sign-sensitive predual construction must be stated in a form that determines its differential unambiguously.

The rewrite should focus first on correct statements and well-typed maps.
Proofs and safe expansions come only after the statement layer is stable.
Existing notation should be reused whenever possible.
If a genuinely new piece of notation is needed, it should be discussed with Anibal before being introduced.

The approved statement-level construction is
\[
\operatorname{pNat}_N(p)\longrightarrow\operatorname*{colim}_{\Delta_{\mathrm{inj}}}\mathcal J^\bullet\longrightarrow\operatorname*{colim}_{r}\Sigma^{-(r-1)(p-1)}\bigl(\mathbb F_p\oplus\Sigma R_r\bigr)\longrightarrow\Sigma^{p-1}W^\vee\longrightarrow\Sigma^{p-1}\widehat W^\vee\xrightarrow{\ \cong\ }\widehat W^\vee.
\]
Its transpose has source $\widehat W$.
Whether it factors through the connective quotient $\widehat W\to W$ is a separate open question.

## Fixed conventions

Linear duality always means
\[
C^\vee
=
\operatorname{Hom}_{\mathbb F_p}(C,\mathbb F_p),
\qquad
(C^\vee)_q
=
\operatorname{Hom}_{\mathbb F_p}(C_{-q},\mathbb F_p),
\]
where \(\mathbb F_p\) is concentrated in degree zero.
The differential on $C^\vee$ will be stated explicitly once the homological sign convention is fixed in `aug6.tex`.

Every suspension or desuspension must be displayed explicitly.
A complementary regrading must never be absorbed into notation such as $C^\vee$, $C^\#$, or a verbal use of “dual.”
If a primal combinatorial-dual cellular complex is identified with a suspended linear dual, the suspension and the duality isomorphism must both be written.

No object should be called a stabilization until the structure maps and the mathematical meaning of its colimit have been established.

The notation $W$ is reserved for the ordinary free resolution
\[
\dots \longrightarrow W_1 \longrightarrow W_0 \longrightarrow \mathbb F_p \longrightarrow 0,
\qquad
W_0=\mathbb F_p[G],
\]
where the augmentation $W_0\to\mathbb F_p$ is external to the chain complex $W$.
The augmented acyclic extension obtained by adjoining the augmentation target is a different complex and must not share the symbol $W$.
The notation $\widehat W$ is approved for the complete two-sided minimal resolution.

The following notational distinctions are approved constraints on the rewrite.

- A superscript $(-)^\vee$ means only the linear dual defined above.
- A combinatorial or Alexander-dual cell complex is a primal complex and should be named as such, not denoted by decorating the original complex with $\vee$.
- The period stages should be written explicitly unless notation for the diagram is later approved.
- Their colimit is identified with $\Sigma^{p-1}R^\vee$ through Alexander duality with the suspension displayed.
- The notations $R^{\mathrm{cd}}$ and $\mathrm{St}^{\vee}_{\mathrm{sp}}(G)$ are not to be used in `aug6.tex`.

## Parts of `aug5.tex` to preserve

The following parts are structurally sound and should constrain the rewrite.

1. Natural transformations are described by evaluation on top simplices and form a product totalization.

2. The Alexander pairing produces a direct-sum predual of the complex of natural operations.

3. Grid transposition exchanges the $p$ tensor factors and the $n+1$ simplex positions.
The ordinary-chain condition becomes the empty-total-intersection condition defining the transposed model.

4. Projection from the full simplex to its boundary has rank-one boundary defect
\[
\pi\partial-\partial\pi=z\omega.
\]
This defect converts the horizontal differential of the predual totalization into insertion of the fundamental cycle in a representation-sphere diagram.

5. The representation-sphere diagram is an intermediary used to assemble a cocone.
Its all-coface colimit is not being asserted to be another geometric model of $E G$.

6. The comparison passes through finite joins, the period diagram of the finite splices, its Alexander-duality identification with the suspended dual projection diagram, the dual minimal resolution, and the complete resolution.

7. The scalar comparing representation suspension with the minimal period is governed by the Euler class and is nonzero over \(\mathbb F_p\).

## Superseded investigation of the dual-splice placeholder

This section records the questions that led to the projection and period diagrams.
It is retained as investigative history and does not describe the current architecture.
The approved conclusions are stated in the purpose, the endpoint audit, and the current next steps below.

### The dual of the splice model is unresolved

The notation $R_r^\vee$ can only denote the linear dual fixed above.
It cannot silently denote a complementary regrading or a primal dual-cell complex.

The hope in `aug5.tex` is that the object provisionally called $R^{\mathrm{cd}}$ is constructed from combinatorial/Alexander duality on the finite splice model.
At a finite stage, the desired situation would involve a primal cellular complex, provisionally denoted here only in prose, and an explicit isomorphism
\[
\text{finite combinatorial-dual complex}
\xrightarrow{\ \cong\ }
\Sigma^{m_r}R_r^\vee.
\]
The integer $m_r$, the direction of the isomorphism, and even the correct finite splice object to which it applies remain to be determined.

The maps between finite combinatorial-dual stages should be either functorially induced by the dual cell constructions or transported through these explicit duality isomorphisms from identified maps of linear duals.
They must not be postulated merely because a forward direct system is desired.

It is also unresolved whether the resulting unshifted colimit is another cellular chain model of $E G$, its linear dual, a shifted version of one of these, or a periodic object obtained only after additional explicit stage-dependent suspensions.
The word “stabilization” and the notation $R^{\mathrm{cd}}$ must not appear as settled terminology in `aug6.tex` until this has been decided and approved.

The following questions are open and must not be marked resolved without Anibal's approval.

1. Is the finite object being dualized the truncated splice
\[
R_r
=
\mathbb F_p
\oplus
\bigoplus_{k=0}^{r-1}\Sigma^{k(p-1)}C^+,
\]
whose last fundamental cycle represents top homology, or the full finite extension including its terminal trivial module?

2. Is the intended combinatorial-dual complex the dual cellular decomposition of the stacked splice itself, or the product-ball complex used previously in the Alexander-dual representation system?

3. Which maps generate the proposed direct system: duals of canonical truncations or projections, cellular inclusions of dual cell complexes, or maps transported from the splice inclusion or period map through Alexander duality?

4. What does the unshifted colimit model?
In particular, is it another augmented free resolution and hence another chain model of $E G$?

5. Should the combinatorial-dual complexes and their structure maps be canonical, with the self-dual straightening entering only in the comparison from representation spheres?

6. Which explicit suspensions turn the finite duality maps and the fundamental-cycle insertion maps into degree-zero maps in the diagram used by the predual construction?

### Provisional evidence toward the open questions

Everything in this subsection is provisional.
It records the current investigation and must not be treated as an approved resolution of the questions above.

Put $d=p-1$.
The stages already defined in `sec/aug4b.tex` are
\[
\mathcal Q^n
=
\Sigma^{-nd}R_{n+1},
\]
and their structure maps are induced by the degree-$d$ splice-period map before the displayed desuspensions.
Thus the desuspensions, rather than a decorated dual symbol, make the structure maps degree zero.

Writing a face in summand $k$ of $R_{n+1}$, the desuspension places it in relative summand $k-n$.
The structure map carries relative summand $k-n$ to the same relative summand at the next stage.
Consequently, the colimit has summands indexed by the nonpositive integers and a fixed upper degree $d$.
At the bottom of each summand, the vertex differential lands on the fundamental cycle in the preceding summand.

Assuming that the final coefficient object is the ordinary free resolution with an external augmentation, the ordinary free splice resolution is obtained by removing the augmentation target and shifting the free degrees down by one.
It has a face $S$ in summand $k$ in degree
\[
kd+|S|-1.
\]
Its linear-dual basis element has degree
\[
-kd-|S|+1.
\]
After the explicit suspension \(\Sigma^d\), this becomes
\[
-kd+d+1-|S|.
\]
If $T=G\setminus S$, then $|T|=d+1-|S|$, and a face $T$ in relative summand $-k$ of the colimit of the $\mathcal Q^n$ has exactly this degree.
This gives strong degreewise evidence for a blockwise Alexander-duality isomorphism
\[
\operatorname*{colim}_n\mathcal Q^n
\xrightarrow{\ \cong\ }
\Sigma^d
\bigl(
\text{ordinary free splice resolution}
\bigr)^\vee.
\]
The signs and the differential at the splice boundaries remain to be verified.

There is also provisional chain-level evidence for this map.
On a basis face $T$ in relative summand $-k$, use the Alexander sign to send $T$ to the linear functional dual to $G\setminus T$ in summand $k$ of the free splice resolution.
For differentials internal to one summand, compatibility is the ordinary one-factor Alexander-duality identity.
For a vertex differential crossing between consecutive summands, the image is the fundamental cycle in the preceding summand.
After complementation, this is dual to the differential from every vertex in the next free summand onto that fundamental cycle.
The calculation already recorded in `sec/July30b.tex` shows that the coefficient of a facet in the fundamental cycle multiplied by its complementary-cell sign is uniformly $1$.
This is exactly the coefficient needed for compatibility at the splice boundary.
Equivariance and the global suspension and dual-differential signs still need to be written out.

This evidence suggests the following provisional answers.

1. The finite duality should probably involve the full finite extension consisting of the augmentation target, finitely many free splice summands, and a terminal trivial module.
The terminal module is the combinatorial complement of the empty face.

2. The product-ball complex in the earlier Alexander-dual inverse-limit construction is the combinatorial dual of a finite join stage.
The colimit of the \(\mathcal Q^n\) instead appears to be the combinatorial dual of the splice resolution.
These are related by straightening but should not be identified.

3. The maps of the \(\mathcal Q^n\) are induced by the splice-period map before desuspension.
Under the proposed Alexander-duality isomorphisms, they are expected to correspond to duals of the canonical truncation maps of the full finite extensions, rather than to duals of the splice inclusions.

4. The degree and homology calculation suggests that the colimit of the $\mathcal Q^n$ is an explicitly shifted model of the linear dual of the free splice resolution, not another connective chain model of $E G$.

5. The stages $\mathcal Q^n$, their structure maps, and their proposed Alexander-duality identification appear to be canonical.
The self-dual straightening should enter only in the maps from the representation-sphere stages to the $\mathcal Q^n$.

6. The parallel finite minimal complexes in `sec/July31.tex` are complementary-degree duals of finite truncations of $W$.
After the same stage-dependent desuspensions, their colimit appears to be \(\Sigma^dW^\vee\).
The final map to $W^\vee$ should therefore involve the explicitly displayed dual period map
\[
\theta^\vee
\colon
\Sigma^dW^\vee
\longrightarrow
W^\vee.
\]

The most important remaining verification is the chain-level Alexander-duality isomorphism for the splice-boundary differential.
Only after that verification and Anibal's approval should the colimit receive permanent notation or a geometric interpretation in `aug6.tex`.

### Self-dual straightening and the cyclic twist

An arbitrary equivariant straightening that retracts subdivision is not sufficient.
The complementary comparison requires the straightening supplied by a self-dual cyclic selector satisfying
\[
x_{\rho A}=\rho x_A,
\qquad
\rho^{-1}x_A\notin A.
\]

The binary straightening must satisfy both period identities
\[
\xi(a\otimes z)=s(a),
\qquad
\xi(z\otimes\rho^{-1}a)=s(a),
\]
as well as compatibility with the block shift.
The second identity is genuinely twisted and is false if the factor \(\rho^{-1}\) is omitted.

The representation-sphere cofaces arising from the projection defect should remain the untwisted insertions of $z$.
The conversion between those cofaces and the twisted insertions controlled by straightening must occur in the finite-stage comparison.
The required factorwise cyclic correction was denoted by \(\vartheta_n\) in earlier drafts.
That notation should be reused only after checking with Anibal whether it is to remain part of the rewrite.

### The predual differential must be determined before it is calculated

The conceptual predual is correct, but its signs depend on the conventions for suspension, linear duals, double duals, and tensor interchange.
The rewrite should first display the perfect pairing between natural operations and the proposed predual and define the predual differential by the adjunction identity
\[
\langle \partial u,x\rangle
=
(-1)^{|u|+1}\langle u,\partial^\circ x\rangle.
\]
This immediately makes the predual statement correct as a statement of chain complexes.

Only after that should the differential be decomposed into vertical and horizontal parts and identified with the standard semisimplicial totalization differential.
The Alexander-adjoint face maps and every global sign must then be calculated from the fixed conventions rather than declared informally.

### The convention for the minimal and splice resolutions

The approved convention is that $W$ denotes the ordinary free resolution with an external augmentation
\[
W\longrightarrow\mathbb F_p.
\]
The period-map discussion there and the convention in `sec/tate.tex` instead use the augmented acyclic complex containing \(\mathbb F_p\) in degree zero and the free modules in positive degrees.

These two conventions differ by adjoining the augmentation target and shifting the free degrees.
They must not share a symbol in `aug6.tex` without an explicit dictionary.
The symbol for the augmented acyclic extension remains to be chosen, and no new symbol should be introduced without Anibal's approval.
The approved convention for $W$ must be used when fixing the Alexander-duality suspension, the period map, and the final target $W^\vee$.

The splice complex must use the matching convention.
Statements that it is a free resolution should distinguish the resolution itself from its augmented acyclic extension.

## Superseded initial work plan for `aug6.tex`

This plan records the route proposed before the projection and period diagrams were separated.
It is not the current work plan.

`sec/aug6.tex` begins as a verbatim copy of `sec/aug5.tex`.
Section 1, “Universal diagonal maps,” is accepted as the starting point and is not part of the present rewrite.
In particular, the Alexander pairing, the definition of $\operatorname{pNat}_N(p)$, and the grid-transposed model are inputs to the work below rather than tasks to redo.

The present work concerns the actual Sections 2 and 3 of `aug6.tex`.
The first pass should correct their statements and dependencies while preserving their order and wording as far as the mathematics permits.

### Section 2: Algebraic models of $E C_p$

#### 2.1 The minimal model and its dual

Use the approved convention that $W$ is the ordinary free resolution with an external augmentation.
State $W^\vee$ using the fixed linear dual, with no hidden suspension.

#### 2.2 Representation sphere

Retain the combinatorial boundary $\mathrm S(G)$ as the model for the representation sphere.
The precise geometric statement is that translation by the barycenter followed by radial projection gives a $G$-equivariant homeomorphism to $S(\bar\rho_p)$.

#### 2.3 The splice model

Define the finite splice $R_r$ explicitly in the ordinary-resolution convention.
The definition must specify its degrees, its endpoint modules, and the differential across every splice seam.
It must make clear whether the terminal trivial module used to represent the finite extension belongs to $R_r$ or lies outside it.

Define the inclusion $j_r\colon R_r\to R_{r+1}$ separately from the period map that shifts one splice block.
Then identify the colimit $R$ and prove that it is an ordinary free resolution.

This subsection concerns the ordinary splice model only.
It should not contain the combinatorial-dual construction.

#### 2.4 From the splice to the minimal model

Reformulate the comparison $R\to W$ in the ordinary-resolution convention and with explicit suspensions.
The period map at the augmentation end and the scalar contributed at each splice seam must be checked in the chosen convention.

#### 2.5 The dual splice model

This is the first substantial unresolved task.
Before retaining any target or structure-map notation from `aug5.tex`, determine:

1. the finite primal cell complex produced by combinatorial or Alexander duality from $R_r$;
2. its explicit degree-preserving identification with a displayed suspension of $R_r^\vee$;
3. the behavior of its differential at the splice seams;
4. the maps between consecutive finite stages and whether they are cellularly functorial or transported through the duality isomorphisms; and
5. the mathematical meaning of their colimit.

The existing stages $\mathcal Q^n$ from `sec/aug4b.tex` are the leading candidate, but this remains provisional.
The calculation suggesting
\[
\operatorname*{colim}_n\mathcal Q^n
\cong
\Sigma^{p-1}R^\vee
\]
must be checked at the seams, for equivariance, and against the approved convention for $R$ before it is stated in `aug6.tex`.

No permanent notation for this colimit should be introduced before this task is completed and approved.

#### 2.6 From the dual splice to the dual minimal model

After the finite combinatorial-dual stages are fixed, construct finite-stage maps to matching portions of $W^\vee$.
Derive their suspension and scalar recurrence from the one-splice comparison and the seam differential.
Only then pass to the colimit and state the map to $W^\vee$.

This replaces the unsupported assertion in `aug5.tex` that maps called $\Phi_r^\vee$ exist and become compatible after multiplication by $a^{-r}$.

#### 2.7 The join model

Retain the finite join stages and their structure maps.
State what their colimit models, but keep this ordinary join colimit distinct from the representation-sphere diagram introduced in Section 3.

#### 2.8 From joins to splices

Retain the right-associated recursive comparison from finite joins to ordinary splices.
State precisely which identities of the binary self-dual straightening are required.
No associativity is needed or should be asserted.

#### 2.9 From the join model to the dual splice model

The comparison to the combinatorial-dual splice stages is a separate finite-stage construction, not the linear dual of the join-to-splice map.
It must incorporate the complementary-cell pairing, the self-dual straightening, and any required cyclic correction.
Its central compatibility is
\[
\widehat c_n\mathcal J(\delta_i)
=
\sigma_n\widehat c_{n-1}
\]
for every insertion position.
This must be proved in Section 2 rather than left as a requirement for Section 3.

### Section 3: Comparison through representation spheres

Section 3 should assemble the constructions established in Sections 1 and 2.
It should not be asked to supply the missing dual-splice construction.

#### 3.1 Representation-sphere intermediary

Define the stages $\mathcal J^n$ with their explicit desuspensions and with cofaces given by insertion of the fundamental cycle.
Call $\mathcal J^\bullet$ a representation-sphere diagram, not a stabilization or another model of $E G$.
Its colimit should remain written as a colimit unless a separate identification is proved.

#### 3.2 From the transposed predual

Retain the projection from the full simplex to its boundary and prove the rank-one defect identity.
Expand the tensor-power defect with the totalization signs and show that it is exactly cancelled by the horizontal differential of the transposed predual.
This is the justification for the first map
\[
\operatorname{pNat}_N(p)
\longrightarrow
\operatorname*{colim}_{\Delta_{\mathrm{inj}}}\mathcal J^\bullet.
\]

The statement that the maps $\kappa_n$ “assemble” is insufficient without this calculation.

#### 3.3 From representation spheres to $W^\vee$

Apply the finite-stage insertion compatibility proved in Section 2 to obtain the map from the representation-sphere colimit to the approved combinatorial-dual splice colimit.
Compose it with the Section 2 comparison to $W^\vee$.

Only after these arrows have been proved should the rewrite state the complete composite
\[
\operatorname{pNat}_N(p)
\longrightarrow
\operatorname*{colim}_{\Delta_{\mathrm{inj}}}\mathcal J^\bullet
\longrightarrow
\operatorname*{colim}_n\mathcal Q^n
\longrightarrow
W^\vee,
\]
where $\mathcal Q^n$ remains conditional on the outcome of Section 2.5.

The transpose $W\to\operatorname{Nat}_N(p)$ and its final properties belong after this construction and are not the immediate next step.

## Grading audit of the approved Tate endpoint

This audit establishes the grading of the approved complete-resolution endpoint.
It does not settle the separate connective factorization question.

Put $d=p-1$.
The augmented chains of $\mathrm S(G)$ have homology $\mathbb F_p$ in degree $d$, represented by the fundamental cycle, and no other homology.
Therefore every regraded representation-sphere stage has
\[
H_*\left(\Sigma^{-nd}N_a\bigl(\mathrm S(G)^{*(n+1)}\bigr)\right)\cong\Sigma^d\mathbb F_p.
\]
Insertion of the fundamental cycle is nonzero on this class.
In particular, the degree $d$ class is forced by the stage grading and is not caused by the later Alexander-duality identification.

The $r$-th initially completed splice has its only homology at its terminal end, in degree $rd$.
After the displayed desuspension in the period diagram, this class lies in degree $d$.
The period structure map carries it to the corresponding terminal class at the next stage.
Since the period diagram is sequential, its colimit has homology $\mathbb F_p$ in degree $d$ and no other homology.

The terminally completed projection stages have homology $\mathbb F_p$ in degree zero.
Linear duality followed by the explicit suspension $\Sigma^d$ places this class in degree $d$.
Thus the comparison
\[
\operatorname*{colim}_{r}\Sigma^{-(r-1)d}\bigl(\mathbb F_p\oplus\Sigma R_r\bigr)\cong\Sigma^dR^\vee\longrightarrow\Sigma^dW^\vee
\]
has the grading required by the finite stages.

The homology calculation alone does not prohibit a chain map $\Sigma^dW^\vee\to W^\vee$.
It does show that every such map kills the degree $d$ homology class.
The stronger obstruction is at the bottom of the connective resolution.
Let $T=\rho-1$ and $N=1+\rho+\dots+\rho^{p-1}$, and suppose a chain map
\[
W\longrightarrow\Sigma^{-d}W
\]
agrees in positive degrees with a nonzero scalar multiple of block translation, so that $e_q$ is sent to $c e_{q+d}$ for $q\geq1$ and $c\neq0$.
If $e_0$ is sent to $x e_d$, the bottom chain condition gives $Nx=0$, hence $x\in(T)$.
The chain condition on $e_1$ then requires $Tx=cT$, which is impossible because $Tx\in(T^2)$ while $cT\notin(T^2)$.
Consequently the nonzero periodic translation does not descend to the connective resolution.

A complete two-sided minimal resolution $\widehat W$ removes this bottom obstruction.
Block translation is then a chain isomorphism
\[
\widehat W\xrightarrow{\ \cong\ }\Sigma^{-d}\widehat W,
\]
whose linear dual is the explicitly suspended isomorphism
\[
\Sigma^d\widehat W^\vee\xrightarrow{\ \cong\ }\widehat W^\vee.
\]
The connective quotient $\widehat W\to W$ therefore gives the continuation
\[
\Sigma^dW^\vee\longrightarrow\Sigma^d\widehat W^\vee\xrightarrow{\ \cong\ }\widehat W^\vee.
\]
After transposition, this produces a map with source $\widehat W$.
It does not automatically factor through the connective quotient: under block translation, the generators in degrees $-d,\dots,-1$ enter nonnegative degrees before the quotient is applied.
Recovering a map with source $W$ would require a separate factorization or connectivity statement.

The Tate-type endpoint retains the nonzero period translation.
The audit does not show that the original connective target can be recovered.

## Current next steps in `aug6.tex`

The current statement-level factorization ends at $\widehat W^\vee$ and transposes to a map with source $\widehat W$.
The passage from $\Sigma^{p-1}W^\vee$ to $\widehat W^\vee$ must display both the map induced by the connective quotient and the complete periodicity isomorphism.
No map $\Sigma^{p-1}W^\vee\to W^\vee$ should be asserted.

The next mathematical tasks are:

1. verify the finite-stage join-to-period comparison, including the two fundamental-cycle identities and the cyclic correction;
2. verify the tensor-power expansion of the projection defect with the totalization signs;
3. check that the comparison through the minimal projection diagrams has the stated scalar and equivariance; and
4. only after the complete-resolution construction is established, investigate whether its transpose has an independent connective factorization.

The fourth task must remain separate from the construction of the map with source $\widehat W$.

## Smaller corrections

Translation by the barycenter identifies the simplex boundary with the boundary of a centered simplex, not directly with the unit sphere.
The equivariant homeomorphism with $S(\bar\rho_p)$ is obtained by translation followed by radial projection.

The cyclic action on the $p$ tensor factors must be identified explicitly with the ordered vertex set of $G$ before equivariance of grid transposition is asserted.

The direct-sum/product distinction in the predual argument must remain visible.
Finite dimensionality is columnwise and does not turn the relevant infinite direct sums into products.

The final theorem should state whether its source is the augmented minimal resolution, its positive free part, or the complete periodic extension.
Those objects should not share the same symbol without an explicit convention.

## Working constraints for `aug6.tex`

1. Preserve the final factorization and the conceptual order of `aug5.tex` whenever the mathematics allows it.

2. Establish correct definitions and statements before expanding proofs.

3. Reuse existing notation from the current manuscript and earlier drafts.

4. Ask Anibal before introducing new mathematical notation.

5. Follow `LaTeX.md`: sentence-per-line source formatting, tabs for environment indentation, `\colon`, `\mid`, `\set{}`, `\cref`, and the standardized label prefixes.

6. Keep the splice inclusions, period shifts, ordinary linear duals, and combinatorial/Alexander-dual cellular complexes visibly distinct.

7. Do not hide a degree shift or a truncation inside the word “dual.”

8. Do not call the dual-splice questions resolved, or introduce permanent notation for their answer, until Anibal approves the proposed resolution.

9. Treat sign-dependent formulas as proof obligations, not conventions inferred after the fact.
