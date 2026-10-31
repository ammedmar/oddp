# Orientation for the conceptual rewrite

Updated: 22 October 2026.

## Purpose and scope

This is the current orientation and work plan for rewriting the original `oddp` paper conceptually. It records the route agreed in discussion, the material already available, and the next proof and exposition tasks. Update it when a milestone is completed or the construction changes.

The immediate goal is to construct the equivariant map from the predual of universal operations to the dual complete minimal resolution. The broader interpretation through Tate structures, the identification of cohomology operations, and the computational applications belong to the eventual paper, but are not prerequisites for completing this construction section.

Status here means a reading of the sources and notes, not a new verification of all their mathematics. In particular, “drafted” does not mean that the signs, endpoint maps, and descent relations have been checked. Steps 1–7 below are now written and checked in the injection-category setting; normalized simplicial descent and identification with the original operations remain separate tasks.

## The destination and the route

The construction is organized around

\[
\operatorname{pNat}(p)\longrightarrow\widehat W^\vee,
\qquad
\operatorname{pNat}(p)^\vee\cong\operatorname{Nat}(p).
\]

Dualizing recovers the original map from the complete minimal resolution to natural chain cooperations, equivalently natural cochain operations. Here `W` is the connective minimal resolution and `widehat W` its complete extension; the ordinary predual uses the suspended comparison and complete periodicity.

The route has five parts:

1. Express the predual as a coend and transpose the tensor grid of simplex factors.
2. Project full simplex factors to boundary factors. The projection's differential defect relates predual faces to insertion of the fundamental cycle.
3. Compare tensor powers of the simplex extension with its splice powers. Join handles the lower degrees; an Alexander cap construction handles the degrees beyond the splice seam.
4. Use a straightening compatible with the complementary cell structure to make every insertion of the fundamental cycle induce the same splice transition.
5. Compare the stabilized simplex splice with the dual minimal resolution, retaining the factorial normalization, and pass to the complete dual with the necessary suspension and periodicity map.

There are two distinct stabilization questions. Compatibility with final insertion gives a map between sequential tensor and splice stabilizations. Compatibility with insertion in every position gives a cosemisimplicial cocone. The agreed setting for the main construction is the injective augmented simplex category. Descent to normalized chains of simplicial objects is deferred to a separate result.

## Semisimplicial scope: findings from the original paper

The original construction is semisimplicial at its central comparison stages. In `old/sec/4tensorproducts.tex`, the definition beginning at line 133 gives the interior complex a semisimplicial structure, and line 157 does the same for the minimal-dual diagram. The comparison theorem beginning at line 170 assumes compatibility with cofaces. The Milnor and periodic comparisons in `old/sec/5inttomilnor.tex` and `old/sec/6milnortoper.tex` are likewise cosemisimplicial. The remark at `old/sec/6milnortoper.tex:87` explicitly records failure of the candidate codegeneracy identities, including the adjacent coface retraction identities.

There is a direct obstruction to extending the current representation-sphere diagram to a cosimplicial diagram on the same objects over `Fp`. This strengthens the earlier obstruction to simple factor deletion; the assembly now uses only injections.

Put `C = Na S(G)` for this obstruction; its empty face `u` has degree zero and spans a trivial module, and the fundamental cycle `z` has degree `d = p - 1`. Choose an oriented facet `b` such that `z = N b`, where `N` is the cyclic norm. The first insertion coface sends

\[
u\longmapsto\Sigma^{-d}(z\otimes u)=N\bigl(\Sigma^{-d}(b\otimes u)\bigr)
\]

from `J^0 = C` to `J^1 = Sigma^(-d)(C tensor C)`. Any equivariant degree-zero candidate codegeneracy from `J^1` to `C` sends this element to zero: its image lies in `C_0 = Fp`, where the norm acts as multiplication by `p`. But a cosimplicial codegeneracy would have to be a left inverse to this coface, taking its value back to `u`. Thus no such equivariant codegeneracy exists, even without requiring differential compatibility. A different model or a weaker structure would be needed for a full cosimplicial extension.

This obstruction does not establish that the final universal operation fails to respect simplicial degeneracies. A composite out of a normalized predual can exist without extending every intermediate diagram cosimplicially.

The original theorem nevertheless claims normalized chains of augmented simplicial coalgebras (`old/sec/1introduction.tex:76`). Its normalization bridge must be treated separately:

- `old/sec/4tensorproducts.tex:143` states the comparison between the semisimplicial interior model and the full coend; its proof is marked “TO BE WRITTEN BY ANIBAL” at line 150.
- `old/sec/2preliminaries.tex:116` asserts that quotienting degreewise by degenerate simplices gives a semisimplicial object with induced individual face maps. This assertion is false for general simplicial modules. In standard unaugmented indexing, `d_0 s_0(v) = d_1 s_0(v) = v`; the degenerate simplex is zero in the quotient but either individual face need not be zero. Only the alternating boundary descends automatically.

The user has accepted the injective augmented simplex category as the setting for the construction. Establish normalized simplicial descent separately if retaining the original theorem's full claim. Restriction to semisimplicial inputs gives an immediate setting for the comparison, but normalized chains of a simplicial input cannot be recovered merely by forgetting its degeneracies. Changing the predual's indexing category must also be stated explicitly.

## Current source map

| Material | Current role | Assessment |
|---|---|---|
| [preduals.tex](../sec/preduals.tex) | Simplex algebra, enrichment, coends, universal operations, predual, grid transposition | Restricted ends/coends and semisimplicial totalizations implemented; the full simplex category is retained for monoidal classification |
| [extensions.tex](../sec/extensions.tex) | Extensions, two realizations, tensor and splice stabilization, duality, minimal and simplex examples | Framework in place; terminal-versus-initial scalar convention corrected, and the connective minimal resolution defined explicitly |
| [factorial.tex](../sec/factorial.tex) | Minimal-to-simplex comparison and its weighted splice powers; dual comparison | Step 6 written and checked: finite factorial formulas corrected, scalar-weighted projection diagram proved, duality and passage to the complete dual displayed separately |
| [duality.tex](../sec/duality.tex) | Frobenius coordinates, interval sequence, cubical model of pair subdivision, incidence quotient, triangulation | Step 2 written with explicit orientations, proofs, and subdivision/cap-unit identities; the join–cap comparison uses these conventions |
| [subdivisions2.tex](../sec/subdivisions2.tex) | Canonical, dual, pair, and barycentric cells | Useful geometric reference; overlaps with `duality.tex`, with different pair-cell indexing conventions |
| [tensor_splice.tex](../sec/tensor_splice.tex) | Binary comparison, blockwise extension, stable map, all-insertions factorization | Steps 3–5 proved: both binary insertion identities, gluing across splice blocks, corrected recursion, and all-insertions compatibility |
| [cap.tex](../sec/cap.tex) | Interpretation of the upper comparison as incidence cap; seam, complementary straightening, higher recursion | Earlier workbench; its binary and complementary-unit accounts are superseded by `st:binary-join-cap` and `st:complementary-insertion` in `tensor_splice.tex`; its higher recursion remains a reference for Step 5 |
| [second.tex](../sec/second.tex) | Frobenius columns, signed projection defect, finite-stage assembly, and dual construction | Step 7 proved over injections; includes the augmented analogue |
| [aug7.tex](../sec/aug7.tex) | Earlier semisimplicial predual and complete construction outline | Source of the intended global composite, not a substitute for descent in the newer coend formulation |
| [third.tex](../sec/third.tex) | Earlier stable-dual comparison | Historical reference; contains objections to its own notation and organization |
| [old/](../old/) | Original manuscript | Reference for the original results, formulas, examples, and applications |

`first.tex` was renamed to `preduals.tex` on 21 October. After Step 7, `main.tex` includes `preduals.tex`, `duality.tex`, `extensions.tex`, and `second.tex`; `extensions.tex` includes `factorial.tex` and `tensor_splice.tex`. Inclusion in the driver is not a reliable measure of mathematical progress.

## How to use the older Markdown notes

The older notes remain useful, but none should be used as the current task list.

| Note | What remains useful | What is outdated or needs qualification |
|---|---|---|
| [aug6guide.md](aug6guide.md) | The concrete goal `pNat → complete W dual`; finite-stage bookkeeping; projection defect; complementary insertion identities; explicit suspension into the complete dual | Instructions to freeze Section 1 of `aug7.tex` were local to that rewrite. Its finite-join presentation predates the current general extension formalism and cap interpretation. It does not resolve descent for the newer full coend |
| [aug7review.md](aug7review.md) | Local sign checks and requests to spell out straightening, translation, and endpoint compatibility | Read the appended response together with the review. The objection that the image of `e_0` must be a cycle was rejected for a complete-resolution source. This is an audit of an older draft, not a current list of defects |
| [improvement-analysis.md](improvement-analysis.md) | Motivation for separating universal algebra from combinatorial choices; Koszul coordinates; explanation of the factorial; original-paper editorial inventory | Its proposed architecture predates the predual/extensions/cap route. Some claims about identifying classical operations and uniqueness are stronger than the later reframing allows. Its old file references are not a current work queue |
| [conceptual-reframing.md](conceptual-reframing.md) | Broad mathematical motivation, representation-sphere interpretation, distinction between strict choices and invariant meaning, cautions concerning identification of operations | A proposal for the whole paper, not a report of completed results. Its suggested theorem package, homotopy-independence statement, and surrounding Tate discussion require their own proofs and do not determine the present construction workflow |
| [conceptual_synthesis_koszul_representation_spheres.md](conceptual_synthesis_koszul_representation_spheres.md) | Vertexwise tensor viewpoint; finite representation stages; positional insertion versus a single period map; pair subdivision as the setting for primal/dual incidence | Uses older covering/interior and stacked-resolution notation. Do not identify those objects with the current predual or splice stabilization without a precise comparison. Statements interpreting the stacked complex as a cellular telescope are conceptual proposals requiring justification |

Preserve these notes as records of the reasoning. Use this document to decide what to work on now. Broad conceptual proposals should enter the manuscript only when the relevant statement is established in the chosen conventions.

## Concrete next steps

### 1. Choose the indexing category — implemented

The construction will use the injective augmented simplex category. The obstruction is identified above; constructing genuine codegeneracies and proving normalized simplicial descent are no longer prerequisites for the main comparison.

Implemented in `preduals.tex`: ordinary operations and their predual use `Delta_inj`, and the augmented analogue uses `Delta_(a,inj)`. The coend is the unnormalized semisimplicial direct-sum totalization, with its suspension and alternating-face signs specified. The full simplex categories remain in the monoidal classification and the definition of the transposed functors. This restriction changes the operations being parameterized; normalized simplicial descent is not automatic.

### 2. Establish one oriented incidence model for pair subdivision — written and checked

Completed in `duality.tex`: `st:pair-incidence-model` identifies the signed incidence generators with oriented pair cells, `eq:pair-cell-triangulation-formula` specifies the flag signs, and `st:pair-subdivision-unit` proves the subdivision identity and the cap map's right unit. The convention is `[tau:sigma] = (-1)^(dim sigma) pi_P(tau tensor sigma dual)`, with the larger face first. Edge and quadrilateral examples are included. The ordinary-simplex duality target has also been corrected to augmented boundary chains.

In addition to the proofs, finite checks on simplices and their boundaries with up to five vertices verified the tensor/cellular differential, its square, and the triangulation chain-map identity on 545 incident pairs, and the subdivision and cap-unit identities on 109 simplices. The local manuscript build succeeds. The built-in compiler processes the TeX but cannot launch Biber in this environment; the local build supplies the checked PDF.

Use `duality.tex` as the algebraic development and `subdivisions2.tex` as the geometric reference.

- Choose one convention for ordering the two indices in a pair cell, and record its translation to the other draft.
- Derive the incidence quotient from the tensor interval model, first for one coordinate and then by tensoring.
- Give the differential of an oriented pair cell explicitly: one family removes a vertex from the larger face, the other adds a vertex to the smaller face.
- Specify the triangulation signs using the chosen cubical orientation rather than leaving them as an unspecified orientation sign.
- Distinguish ordinary simplex chains, augmented chains, and boundary chains in every duality statement. In particular, check the source and target in `eq:cosimplicial-alexander-duality` against the quotient and subcomplex actually induced by the Frobenius pairing.

**Deliverable:** one proposition identifying the incidence quotient with chains of pair subdivision, followed by a chain triangulation map with explicit conventions. Check an edge and a two-dimensional pair cell as worked examples.

### 3. State and prove the binary join–cap comparison — written and checked

Completed in `tensor_splice.tex`, Proposition `st:binary-join-cap`. The formula `eq:cap-diamond-binary` uses the signed pair generators from Step 2. The proof checks the seam on complementary faces: the join boundary has coefficient `sgn(A,C)`, while the cap term has coefficient `sgn(C,A)`; these agree since `p` is odd. The subdivision identity gives final insertion, including a separate check for the empty face, and hence preservation of the coaugmentation. The binary construction requires only an equivariant face-carried straightening; the complementary straightening condition belongs to Step 4.

Finite checks verified the chain-map and equivariance identities on every tensor generator at `p = 3,5` (1,010 generators, including 268 at the seam), and final insertion on all 38 proper faces. The local manuscript build succeeds; the built-in compiler still stops when launching Biber, after processing the TeX.

The following describes the completed milestone; `cap.tex` remains a reference for the subsequent complementary-unit argument.

The cap map is the composite

\[
N(S)\otimes N(S)^\vee\longrightarrow\mathsf P(N(S))\longrightarrow N(\operatorname{sd}S)\xrightarrow{N(g)}N(S),
\]

where `S` is the boundary simplex. Explain that the incidence condition becomes the covering-pair condition after Alexander complementation. Prove that the augmentation cochain is a right unit because straightening retracts subdivision.

Define the binary tensor-to-splice map by join below the seam and the shifted cap composite above it. Verify the chain-map identity at the seam directly on oriented covering pairs, and include the cases involving the empty face and the fundamental cycle. Do not use “cellular cap product” as a replacement for proving the identities required of this particular composite.

**Deliverable:** a single binary comparison proposition giving its source, target, equivariance, seam identity, and final-insertion identity. This is the immediate mathematical writing milestone.

### 4. Derive the complementary unit and the straightening condition — written and checked

Completed in `tensor_splice.tex`, Lemma `st:complementary-insertion`, immediately after the binary proposition. Its proof constructs the predecessor-outside selector and compares the coefficients of complementary reversed flags. This gives `diamond(z tensor A) = Sigma^d rho N(g dagger) s(A) = Sigma^d rho A`; replacing `A` by `rho^(-1) x` proves the initial-insertion identity. The empty face is checked using the join. The duplicate assertion later in the cosemisimplicial-factorization subsection has been removed.

Exact finite checks verified the signed flag identity before straightening for every nonempty proper face at `p = 3,5,7` (162 faces), and the corrected insertion identity for all proper faces at `p = 3,5` (38 faces). With the predecessor selector, the binary chain-map, equivariance, and final-insertion checks still pass. The built-in compiler processes the revised TeX and stops at the existing Biber launch failure.

Show how swapping the two inputs corresponds to complementing and reversing pair cells. Compute the orientation sign and the cyclic translation separately.

Then introduce the complementary straightening already used in `cap.tex`:

\[
g^\dagger(A)=\rho^{-1}g(G\setminus A).
\]

Explain why requiring both `g` and `g` dagger to be face-carried gives both subdivision retractions. Prove existence using the predecessor-outside-the-face selector on each free orbit. Derive the initial-insertion identity from the second retraction.

**Deliverable:** a lemma giving the two insertion identities with their exact cyclic correction. Describe the condition through this compatibility; do not suggest it requires literal equality between the two straightenings.

### 5. Deduce higher compatibility and the cosemisimplicial cocone — written and checked

Completed in `tensor_splice.tex`: `st:splice-block-comparison` proves that the translated binary maps glue across the relation identifying an empty face with the preceding block's fundamental cycle. The final-insertion identity supplies the gluing and bottom-face translation checks; the complementary identity supplies insertion in the first factor. Proposition `st:all-insertions` then proves every insertion identity by induction.

The exposition uses the direct corrected recursion `c_(r+1) = xi_r(id tensor rho^(-1)c_r)` from the earlier cap workbench. The auxiliary untwisted comparisons, factorwise correction maps, and twisted cofaces have been removed. The final cocone is explicitly indexed by the injective augmented simplex category.

Finite checks verified the blockwise chain maps and translation on 273 generators at `p = 3` and 5,673 at `p = 5`; the corrected comparisons on every tensor generator through arity four at `p = 3` (2,800 generators over those arities) and arity three at `p = 5` (30,783 generators); and all positional insertions from the preceding arities (1,533 and 2,945 checks, respectively). The built-in compiler processes the TeX but still cannot launch Biber.

The following records the completed milestone.

- Define the higher maps by block translation and a fixed right-associated recursion.
- Prove compatibility with translation by a splice block.
- Prove the all-insertions identity by induction, using the two binary unit identities.
- State the sequential stable comparison first, then its factorization through the colimit over all insertion cofaces.

**Deliverable:** a proposition proving that all positional insertions induce the same splice transition. No associativity or full codegeneracy structure should be assumed in this induction. Call the result cosemisimplicial until additional identities are established.

### 6. Consolidate the minimal-resolution comparison — written and checked

Completed in `factorial.tex`, using the minimal resolution now defined in `extensions.tex`. The free components of the finite comparison use the vertices `1,rho,...,rho^(p-1)` and `B(())` is the empty face. The terminal scalar is `m!`. The weighted splice comparison has component `(m!)^j gamma_i` in degree `jd+i` and terminal scalar `(m!)^r`; `st:weighted-splice-comparison` proves compatibility with the canonical projections, including their terminal degree.

An important normalization correction is recorded in `eq:extension-terminal-scalar`: an endpoint diagram with initial scalar one and terminal scalar `lambda` gives `[E] = lambda [F]`. Thus the current comparison gives `[A_<p>] = (m!)^(-1) y^m`, rather than the earlier claim `m! y^m`. The broad Euler-class notes must be read with their own orientation conventions; the existing Euler-interpretation placeholder remains deferred.

The finite Alexander dualities reverse the splice blocks and intertwine the left transition maps with the dual right projections, as displayed in `eq:finite-dual-comparison`. Degreewise eventual constancy then gives the map from the left simplex splice stabilization to `W dual`, without an additional suspension. The separately displayed complete-resolution composite has source `Sigma^d St_L^circ(A_<p>)`, passes through `Sigma^d W dual`, and uses the dual quotient and complete periodicity isomorphism to reach `widehat W dual`. No new stable-resolution object is introduced.

Exact checks verified the finite factorial formulas, terminal scalar, and weighted splice chain maps for `p = 3,5,7,11`, with 1,614 projection checks over the first three transitions. For `p = 3,5,7`, 981 finite checks verified Alexander duality against the graded dual differential and its compatibility with the dual projections over the first three stages. The built-in compiler processes the TeX but still fails to launch Biber.

The following records the completed milestone.

Use `extensions.tex` and `factorial.tex` to make the other end of the construction self-contained.

- Record which endpoint of the finite comparison is the identity and which is multiplication by `m!`.
- Show explicitly how the scalar weights change from block to block under iterated splicing, and why the resulting maps commute with the projections.
- Dualize the finite diagrams before passing to stabilization, with the reversal of splice order visible.
- Identify the resulting minimal dual, then display separately its suspended inclusion into the complete dual and the complete periodicity isomorphism.

**Deliverable:** one comparison diagram whose arrows are all degree-zero chain maps after the displayed suspensions. The factorial formula and its Euler-class interpretation should have distinct roles: the former supplies the actual normalization; the latter explains it.

### 7. Assemble the universal map in the agreed setting — written and checked

Completed in `second.tex`, now included in `main.tex`. Frobenius complementation identifies the ordinary predual's columns with tensors of full simplex faces whose intersection is empty. With the specified suspension convention, a horizontal trace term has sign `(-1)^(n + sum of preceding face degrees)`. The projection must therefore be multiplied by `(-1)^(n choose 2)`. The expanded defect proves that these graded column maps assemble to a chain map into the cosemisimplicial colimit.

Theorem `st:predual-complete-comparison` composes this map with the all-insertions cocone, the weighted minimal-dual comparison, and complete periodicity. Its finite-stage description displays each arrow and distinguishes the graded projection from the subsequent chain maps. Degreewise finiteness of the complete resolution, together with coend–end duality, gives `widehat W -> Nat(p)` without a finiteness assumption on the entire predual.

The augmented predual includes the empty stage and has no empty-intersection restriction. Its projection scalar is `(-1)^((r+1) choose 2)` in the column with `r` factors; it maps to `W dual` without the ordinary construction's suspension, and dualizes to `W -> Nat_a(p)`.

Exact integral checks verified assembly and the square-zero total differential on 3,746 ordinary and 4,680 augmented generators for `p=3` (through four factors), and 17,051 ordinary and 33,824 augmented generators for `p=5` (through three factors). A further 5,394 checks verified the suspension/counit signs directly. These checks cover tensors containing top faces, multiple top faces, and the augmented empty stage. The built-in compiler processes the TeX and still stops when launching Biber.

Normalized simplicial descent, comparison with the original formulas, and identification of the resulting cohomology operations remain separate results.

## Proposed manuscript order

1. Preduals and the universal simplex algebra.
2. Extensions and their stabilizations, including the minimal and simplex examples.
3. Frobenius duality and the geometry of pair subdivision.
4. The binary join–cap comparison and compatible straightenings.
5. Higher comparison and cosemisimplicial stabilization.
6. Assembly from the predual and comparison with the complete minimal resolution.

The minimal-resolution comparison can be proved near the extension examples and recalled at assembly. The main exposition should make its independence from the straightening construction apparent.

The broad Tate motivation, consequences for operations, comparison with the original formulas, and `fastop` applications can frame this construction once it is complete. Claims about classical-operation identification, independence of choices, Cartan, or Adem relations need separate supporting arguments.

## Next work session

Steps 1–7 are written and checked in the semisimplicial setting. The next useful mathematical check is the normalization and comparison with the original construction: evaluate the assembled map on the first minimal-resolution generators, account for the factorial and orientation conventions, and state precisely which original formula it recovers. This should precede claims identifying the resulting classical operations. Normalized simplicial descent remains a separate theorem; it is not implied by the cosemisimplicial cocone.
