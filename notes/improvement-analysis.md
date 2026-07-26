# Improving *Power operations and augmented simplicial sets* via the Tate and Koszul frames

Analysis of the current draft (`oddp.tex` + `sec/`), using `tate/` ("The algebraic Tate diagonal and Steenrod operations") as the source of model-independent meaning and `axiomatic/` ("An axiomatic characterization of Steenrod's cup-i products") as the source of the Koszul/Frobenius combinatorics and of the classification philosophy.

---

## 0. TL;DR

The paper is a long chain of explicit constructions — φ ∘ ψ ∘ β ∘ α, straightenings, weak codegeneracies, assemblage maps, directed systems of complexes — presented with no separation between **what is forced** (the same in every model, by a universal property) and **what is chosen** (genuine combinatorial content). The reader must absorb ~40 pages of indexed maps before learning that the target of all this work is a single canonical object. The two companion papers supply exactly the two missing frames:

- **`tate/` is the semantics — but mind the variance (see §2.0).** The power operations live on the cohomology of the **cochains** $C^\vee$, and `tate/` is written on that (dual) side. What oddp constructs is therefore, after linear dual, a **Tate multiplication** $\widehat\mu \colon T_p(C^\vee) \to C^\vee$ in the sense of `tate/mod2.tex` — *not* a representative of the Tate diagonal. The Tate diagonal $\Delta^t_p$ is the **universal, forced, un-constructed** ingredient (`$u^k\Delta^t_*$`, the "universal $k$-th Steenrod square"); by corepresentability ($\mathrm{Map}(\mathrm{id}, T_p) \simeq \mathbb F_p\{\hat e_0\}$) it is unique and requires no combinatorics. The **multiplication** is the chosen datum, and it is where every straightening, φ, ψ, and the whole reduction lives. In this dictionary: "connected" = the *connectivity property* of the multiplication; "$P^0 = \mathrm{id}$" = its *identity property*; the operations are $\widehat\mu_* \circ u^k \circ \Delta^t_*$. The paper's main theorem is then: *an effective, natural, chain-level formula for a connective Tate multiplication on the cochains of augmented simplicial $\Delta_p$-coalgebras, one for each p-cyclic straightening with duality.*
- **`axiomatic/` is the syntax.** The combinatorial engine of Sections 4–5 is the Koszul/Frobenius structure of the augmented simplex: $\widehat{\mathcal P}(\Delta^n) \cong (\Lambda_n, \omega\cdot-)$ **splits as a tensor product of $n{+}1$ two-term complexes** ($\Lambda_n = \bigotimes_u \Lambda(x_u)$). In the oddp conventions this is $\mathrm{N}_*(\Delta^n_a) \cong \mathrm{N}_*(\Delta^1_a)^{\otimes n}$ via the join. The Milnor isomorphism α is then literally transposition of an $n \times r$ grid of tensor factors; interiority is a per-vertex condition; Alexander duality is the Frobenius self-duality of the exterior algebra; and the paper's construction is, by design, the **odd-p irreducible construction** in the sense of the axiomatic paper.

**Top five moves, in priority order:**
1. Rewrite the introduction and Section 3 in Tate terms (dictionary in §2 below). This kills the directed-systems formalism, gives uniform proofs of the two power-operation propositions, and converts "we observed computationally that for p = 3 both structures agree" into the correct statement: the induced *cohomology operations* agree because they are the classical Steenrod powers (any construction with the right properties induces them); the real content is whether the two *Tate multiplications* agree as constructions — a chain-/isomorphism-level statement, and the one the axiomatic frame governs.
2. Insert the Koszul splitting as the opening statement of Section 4 and collapse Section 5 to ~2 pages; this also supplies the two missing proofs (Lemma `lemma:simp-cosimp`, Prop `lemma:bartomilnor`).
3. State the bridge to `axiomatic/`: factoring through the interior quotient **is** the odd-p irreducibility axiom; at p = 2 the construction **is** the canonical construction characterized there. Pose the odd-p classification as a named question.
4. Explain the constants: $\tilde r! = \left(\frac{p-1}{2}\right)!$ is the Euler-class discrepancy between the periodicity of $\Lambda_*(r)$ (sphere of the reduced regular representation) and of $W_a(r)$; $W(p)$ is the matrix factorization of $x^p$ (Tate's periodic resolutions). Currently these constants look like bookkeeping accidents.
5. Terminology consolidation + the defect list in §7 (missing proofs, r/p drift, truncated sentences, orphan files).

---

## 1. Diagnosis: why the paper reads as "too complicated"

Symptoms visible in the current draft:

1. **No invariance statement.** The main theorem (`1introduction.tex:75`) produces "a natural stable homotopy cyclic p-diagonal" — but never says which homotopy class it lands in, whether the class depends on the straightening, or why the induced operations are the standard $P^i$. The reader cannot tell whether Sections 5–7 construct something *new* or *a new formula for something known*. (They do the latter at the derived level and the former at the chain level — this is the paper's actual point, and it is currently inexpressible because the derived-level target has no name in the paper.)
2. **Machinery invented ad hoc for one purpose.** "Directed systems of $R$-modules" (`3homotopycoalgebras.tex:252–278`), semi-simplicial structures with face maps of degree $r-1$, the appendix bicomplex formalism (with Martín's warning at `Apendix.tex:22` that the "chain complex" is not one) — all exist only to say: *the quotient of $W^{st}(r)\otimes C$ by the region $q > (r-1)n$*. In the Tate frame this is one sentence: the connectivity factorization through the coefficient filtration (see §2.3).
3. **Signs verified by hand where a structure would carry them.** `remark:alex`, `lemma:diag_alex_twist` (a full page of permutation-sign bookkeeping at `6milnortoper.tex:186–244`), the sign $s$ in α, the flagged sign in φ (`3homotopycoalgebras.tex:313`). Most are instances of: Frobenius self-duality of $\Lambda_n$ is monoidal, so it commutes with the splitting and with the twist.
4. **Three repeated warnings** about nonstandard simplex-category conventions, needed because the convention is justified nowhere. In the Koszul frame it has a one-line justification: *degree = number of vertices = exterior degree; the augmentation is $1 \in \Lambda$ in degree 0*.
5. Terminology drift: "connected cyclic diagonal" (abstract) vs "stable homotopy cyclic p-diagonal" (main theorem — which actually constructs the stronger *connected* structure) vs "connected homotopy cyclic r-diagonal" (Def `def:connected_diagonal`), plus May–Steenrod variants of each. Six names for four concepts.
6. Both co-authors already point at the fix: Federico's notes ask to "Rewrite Section 3 adding what we know about the stable and the Tate resolution", "In Section 5 and 6, talk about Tate resolutions", and (Further questions, item 6) whether ψ factoring through the reduced join relates to "Anibal's properties that characterize Steenrod's cup-(2,i) products". The answer to that last question is *yes, exactly* — see §4.

---

## 2. Frame 1: the Tate frame (`tate/`)

### 2.0 Diagonal vs multiplication — the variance (read first)

This is the one place the two papers must be glued with the arrows pointing the right way, and it is easy to get wrong because both papers use the word "diagonal."

- oddp's structure is $\mu \colon W^{st}(p) \otimes C \to C^{\otimes p}$: a **coproduct on chains** $C = \mathrm N_*(X)$. By equivariance and $\widehat W = (W^{st})^\vee$ this is the same as a map $C \to \widehat W \otimes_{C_p} C^{\otimes p} = T_pC$ — a "diagonal" on chains. **This is oddp's use of the word "diagonal."**
- But the power operations live on $H^*(X) = H(C^\vee)$, the cohomology of the **cochains**, and `tate/` (its properties, its multiplication, its Steenrod squares) is written on that dual side. Dualizing $\mu$ gives
$$\widehat\mu \colon T_p(C^\vee) = \widehat W \otimes_{C_p} (C^\vee)^{\otimes p} \longrightarrow C^\vee,$$
using $(\,\widehat W \otimes_{C_p} C^{\otimes p})^\vee \cong \widehat W \otimes_{C_p} (C^\vee)^{\otimes p}$ (degreewise-finite $C$, $\widehat W$ f.g. free, self-dual up to shift). This $\widehat\mu$ is exactly a **Tate multiplication** in the sense of `tate/mod2.tex`. **This is what oddp constructs.**
- The **Tate diagonal** $\Delta^t_p \colon \mathrm{id} \to T_p$ of `tate/` is a *different* object: the universal natural transformation $V \to T_pV$, unique by corepresentability, requiring no construction. It supplies the universal factor $u^k\Delta^t_*$ ("universal $k$-th Steenrod square") in $\mathrm{Sq}_k = \widehat\mu_* \circ u^k \circ \Delta^t_*$. **oddp does not, and need not, construct it.**

So: oddp's "cyclic $p$-diagonal" (a coproduct on chains) dualizes to `tate/`'s **multiplication** (a product on cochains); do **not** conflate it with `tate/`'s **Tate diagonal**, which is the universal ingredient. Everything chosen — straightenings, φ, ψ, α, β, the connectivity/identity properties — is data of the *multiplication*. This corrects the earlier framing and is the reason the axiomatic bridge (§4) is about a *multiplication*'s uniqueness, not a diagonal's.

*(Chain-side convenience.* It remains fine to compute with $\mu$ as a coproduct on chains — that is where the explicit formulas are cleanest, and Figures 1–3 depict it. The point of §2.0 is only the **semantic** attribution: what the object *represents* on the operation-bearing side is a Tate multiplication.)*

### 2.1 Dictionary

| oddp object | tate/ object | derived meaning |
|---|---|---|
| $W(r)$, minimal resolution (`s:unstable`) | $W_p \xrightarrow{\sim} \mathbb{F}_p$ cofibrant resolution | resolution computing $(-)_{hC_p}$, $(-)^{hC_p}$ |
| $W^{st}(r)$ (`s:stable`) | $W^{st}_p = \widehat W_p[-1]$, fibre of the norm | shifted Tate complex |
| $(W^{st})^\vee \cong \widehat W$ (Remark 3.14) | $\widehat W_p = \mathrm{cone}(N_{W_p})$ | $\widehat W_p \otimes_{C_p} M$ models $M^{tC_p}$ |
| stable homotopy cyclic $p$-diagonal $\mu: W^{st}(p)\otimes C \to C^{\otimes p}$ (coproduct on **chains**) | after linear dual: **Tate multiplication** $\widehat\mu: T_p(C^\vee)\to C^\vee$ (`mod2.tex`) | the *chosen* datum; the operation-bearing structure on $H(C^\vee)$ |
| $P^0 = \mathrm{id}$ "by definition" (intro, line 48) | identity property of the Tate multiplication $\widehat\mu$ (`mod2.tex`): $\widehat\mu\circ\Delta^t \simeq \mathrm{id}$ | property of $\widehat\mu$, **not** of the (universal) diagonal |
| — (oddp never names it; it is implicit) | the **Tate diagonal** $\Delta^t_p: \mathrm{id}\to T_p$ (`algebraic_tate.tex`) | universal, unique, un-constructed ingredient $u^k\Delta^t_*$ |
| connected diagonal: $\mu$ kills $\bigoplus_{q>(r-1)n} W^{st}_q \otimes C_n$ (`s:connected`) | connectivity property: factorization through $(\mathbb F_p^{\otimes p})_{hC_p}\otimes V$ (`mod2.tex`, coefficient sequence) | $P^i = 0$ for $i<0$, structurally |
| May–Steenrod factorization through $\mathcal E^{st}$ | instability property (factorization through $(V^{\otimes p})_{hC_p}$) | $P^i = 0$ for $i > (r-1)\lvert x\rvert$ |
| Prop 3.6 / Prop 3.20 (operations, with $(\tilde r!)^m$ and $(-1)^{\binom{m}{2}\tilde r}$) | $\widehat H(C_p; C^{\otimes p}) \cong H(C)^{(p)} \otimes \widehat H(C_p;\mathbb F_p)$ (`homology.tex`) + $u^k \Delta^t_* $ | operations = components of $\widehat\mu_* \circ u^{k} \circ (\Delta^t_p)_*$ |
| Remark 3.14 (Tate diagonal, "needs review") | `algebraic_tate.tex` + `spectra.tex` (algebraic shadow) | cite for the *universal* $\Delta^t_p$; state that oddp supplies the **multiplication** $\widehat\mu$ that pairs with it, not $\Delta^t_p$ itself |
| Question at `3homotopycoalgebras.tex:361` ($\mathcal E^{st}$ vs Tate complex of $\mathcal E$) | Tate construction as a functor | now *motivated*: conjecture $\mathcal E^{st}(r) \simeq$ Tate-ification of $\mathcal E(r)$; "stable May–Steenrod = algebra over the Tate-ified operad" |

Adjunction note for the second row: equivariant maps $W^{st}(p)\otimes C \to C^{\otimes p}$ correspond to $C \to \hom_{C_p}(W^{st}(p), C^{\otimes p}) \cong \widehat W_p \otimes_{C_p} C^{\otimes p}$ using that $W^{st}$ is degreewise f.g. free; the $\hom \leftrightarrow \otimes$ exchange needs $C$ bounded below (chains of augmented simplicial objects are), since in a fixed total degree $\hom$ is a product over $i$ and $\otimes$ a sum. State this once as a lemma with the boundedness hypothesis — the current Remark 3.14 glosses over it, and Prop 3.9 already quietly assumes non-negative grading.

### 2.2 What the frame buys, section by section

**Introduction.** The driving question ("How to define a stable homotopy cyclic p-diagonal on a chain complex that is not presented as a stabilization…") becomes crisp: *power operations on $H(C^\vee)$ need a Tate multiplication $\widehat\mu\colon T_p(C^\vee)\to C^\vee$ (the Tate diagonal $\Delta^t_p$ is universal and comes for free); we give an effective, natural, connective such multiplication on the cochains of augmented simplicial $\Delta_p$-coalgebras.* Effectivity is the point — this aligns the paper with the motivation cited in `axiomatic/` (topological phases of matter, cochain-level witnesses) and with the implementation section. The main theorem should state all four properties the construction actually has: (i) natural on $\Delta_p$-coalgebras, (ii) connected ($P^i=0$, $i<0$), (iii) $P^0=\mathrm{id}$ on the nose, (iv) effective (implemented in `oddp`). Currently it claims only "stable", which is the weakest of the four.

**Section 3** shrinks to: the $C_p$-Tate calculus ($W$, $W^\vee$, $\widehat W$, norm cofibre sequence — import ~2 pages from `tate/preliminaries.tex`), the three properties (identity / instability / connectivity) as factorization statements as in `mod2.tex` (stated for odd $p$ with the cofibre convention — Martín's marginal note in `mod2.tex:49` about fibre vs cofibre for odd $p$ is exactly the right caution, and the oddp conventions already sit on the correct side), and **one** proposition deriving operations, proved via $\widehat H(C_p;C^{\otimes p}) \cong H(C)^{(p)}\otimes \widehat H(C_p;\mathbb F_p)$ (`tate/homology.tex` — finish that lemma there; its spectral sequence collapses for the trivial-action inflation part, or use the direct trivial ⊕ free decomposition argument sketched in Martín's margin). The coefficient soup $(-1)^{\binom{m}{2}\tilde r}(\tilde r!)^m$ then appears exactly once, in the standard $D_i \leftrightarrow P^i$ normalization lemma (May), instead of twice with no explanation.

**The "directed systems" block and the appendix** disappear. The object $\Sigma^{\bullet(r-1)} \widehat W_a^\vee(r) \otimes C_\bullet$ is the chain-level implementation of the coefficient filtration; introduce it as *the connective quotient* of $W^{st}(r)\otimes C$ in one definition, prove the epimorphism lemma (`3homotopycoalgebras.tex:314`, currently unproved and with a flagged sign), and move on. Martín's warning that the appendix "chain complex" is not a chain complex evaporates because the object is no longer built from a fake simplicial structure but defined as a quotient.

**Comparisons become two-level — but not via the diagonal.** The corepresentability $\mathrm{Map}_{\mathrm{Fun^{Ex}}}(\mathrm{id}, T_p) \simeq \mathbb F_p\{\hat e_0\}$ (`algebraic_tate.tex`) pins down the *diagonal*, which neither construction builds; it says nothing directly about the *multiplications*, which is where oddp and `medina2021may_st` differ. So the two levels are:
- **Cohomology operations** (bottom level): both constructions induce the classical Steenrod powers $P^i$, because each is a natural Tate multiplication with the identity + instability(/connectivity) properties, and those properties force the induced cohomology operations to be the standard ones. Hence p = 3 agreement of *operations* (`1introduction.tex:81`) is expected on general grounds; it is not the interesting statement.
- **Constructions** (top level): whether the two *Tate multiplications* are isomorphic as natural constructions is genuine content. The computational p = 3 observation is evidence at this level; the $p \ge 5$ disagreement (Cor. in `s:suspension`) is two non-isomorphic multiplications inducing the same operations. This is the exact odd-p analogue of what the axiomatic paper studies at p = 2 (§4), and it is what makes the straightening-indexed family interesting.
- The intro's observation "our formulas are simpler for small $i$, theirs for large $i$" gets a structural gloss: the two *multiplications* are normalized at the two ends of the Tate complex — connectivity-normalized (orbit side) vs instability-normalized (fixed-point side).

**Dependency management.** `tate/` is in flux, so oddp must stay self-contained on: the concrete complexes $W, W^\vee, \widehat W$, the concrete $T_pC := \widehat W \otimes_{C_p} C^{\otimes p}$, and the homology-level characterization of $\Delta^t_p$. Those are elementary and stable. Cite Nikolaus–Scholze only for the *spectral* Tate diagonal (the $\mathcal D(\mathbb F_p)$ corepresentability is NS III.1.2 transported — safe); do **not** lean on NS III.1.10 over $\mathcal D(\mathbb Z)$, which `tate/no_go.tex` disputes. Note the current draft works over $R = \mathbb Z[1/\tilde r!]$ where the Tate diagonal does *not* exist as a natural transformation — so phrase the integral statement as: the chain formulas are $\mathbb Z[1/\tilde r!]$-natural, and after reduction mod $p$ give a Tate multiplication (which, paired with the universal $\Delta^t_p$, induces the $P^i$). That is a feature (integral effectivity), and stating it sidesteps the no-go subtlety. (The universality/uniqueness is on the diagonal side; the integral obstruction and the constructed content are both on the multiplication side.)

---

## 3. Frame 2: the Koszul/Frobenius frame (`axiomatic/`)

### 3.1 The splitting ("how $\widehat{\mathcal P}$ splits as a product")

`axiomatic/sec/irreducible.tex` establishes, at p = 2:
$$\widehat{\mathcal P}(\Delta^n) \;\cong\; (\Lambda_n,\ \omega\cdot-), \qquad \omega = x_0+\dots+x_n, \qquad \Lambda_n = \bigotimes_{u=0}^{n}\big(\Lambda(x_u),\ x_u\cdot-\big),$$
with each factor exact — acyclicity for free. In the oddp conventions (where $[n]$ has $n$ vertices and chains are indexed by vertex subsets rather than deleted-vertex subsets) the same statement reads:
$$\mathrm N_*(\Delta^n_a)\;\cong\;\big(\Lambda(x_0,\dots,x_{n-1}),\ \iota_\omega\big)\;\cong\;\mathrm N_*(\Delta^1_a)^{\otimes n},$$
where the differential is *contraction* by $\omega$ (an odd derivation — so, unlike mod-2 multiplication by $\omega$, it makes the join a chain map with signs), the **join product is exterior multiplication**, and the last isomorphism is the join decomposition $\Delta^n_a = \Delta^1_a * \dots * \Delta^1_a$, i.e., $\mathrm N_*(X *_a Y) \cong \mathrm N_*(X)\otimes\mathrm N_*(Y)$ from Section 2. Consequences:

1. **Section 4's theorem** ("join gives a Poincaré duality algebra") becomes: $\mathrm N_*(\Delta^n_a)$ is the graded Frobenius algebra $\Lambda_{n}$ with its Koszul differential; Alexander duality *is* the Frobenius self-duality $x_U \mapsto \pm x_{U^c}$. Two upgrades come free:
   - *Naturality through normalization*: for an order-preserving map, $f(x_u x_v) = x_{f(u)}x_{f(v)}$, and when $f(u)=f(v)$ both sides die — on the left because the image simplex is degenerate (normalization), on the right because $x^2 = 0$. Normalization **is** the exterior relation. This one observation replaces the citation to `medina2020prop1` p.19 with something self-explanatory and justifies the convention warnings once and for all.
   - *Signs*: Frobenius duality of a tensor product is the (signed) tensor of the dualities; `remark:alex`'s two formulas and the entire proof of `lemma:diag_alex_twist` (`6milnortoper.tex:186–244`) reduce to this plus one computation of the antipode sign. Similarly the remark at `6milnortoper.tex:289` (which of the two Alexander isomorphisms to use) becomes a principled choice: the one that is a map of Frobenius algebras vs comodules.
2. **The Milnor isomorphism α** (`5inttomilnor.tex:50–69`) is the transposition of an $n\times r$ grid:
$$\mathrm N_*(\Delta^n_a)^{\otimes r} \cong \big(A^{\otimes n}\big)^{\otimes r} \xrightarrow{\ \text{transpose}\ } \big(A^{\otimes r}\big)^{\otimes n} \cong \mathrm N_*(\Delta^r_a)^{\otimes n}, \qquad A = \mathrm N_*(\Delta^1_a),$$
with $s$ = the Koszul sign of the grid transposition. The currently-TBD Prop `lemma:bartomilnor` becomes formal: per vertex $u$ of $\Delta^n$, "$u$-fullness" is exactly the top exterior class of the $u$-th block $A^{\otimes r} \cong \mathrm N_*(\Delta^r_a)$, so the interior quotient transposes to $\mathrm N_*(\partial\Delta^r_a)^{\otimes n}$ blockwise, and the cosemisimplicial structures match by inspection of one block. Bonus (Federico's Curiosity 4): the grid picture makes $\Sigma_r \times \Sigma_n$-equivariance of α *manifest*, which is the input he wants for an Adem-relations attempt.
3. **The missing proof of `lemma:simp-cosimp`** (functor tensor vs levelwise tensor, "TO BE WRITTEN BY ANIBAL", `4tensorproducts.tex:150`): in the Koszul frame the both sides are identified with the same sub-quotient of $\Lambda$-blocks; alternatively, state it as Day-convolution monoidality of $-\otimes_{\Delta_a} X$. Either way it stops being a JSTOR archaeology item.
4. **The group-ring bridge and the two Tates.** The axiomatic Remark identifies $\Lambda_n \cong \mathbb F_2[C_2^{n+1}]$ with Koszul element = sum of augmentation elements, "of the same nature" as $W$'s differentials. The odd-p counterpart: $\mathbb F_p[C_p] = \mathbb F_p[T]/(T^p)$ (with $T = \rho - 1$, and $N = T^{p-1}$ mod p), so $W(p)$ is the **matrix factorization** of $x^p$ — Tate's periodic resolution over the hypersurface $\mathbb F_p[t]/(t^p-1)$ (Tate 1957; Eisenbud 1980). This is a remark, not a restructure, but it: (a) explains *why* minimal resolutions of $C_p$ are 2-periodic, i.e., why θ exists; (b) gives the paper a memorable slogan — *both Tates appear: Tate cohomology as the target, Tate resolutions as the mechanism*; (c) situates the "weak codegeneracy" (a multiplication-like structure on $\Lambda_*(r)$) among known multiplicative structures on periodic resolutions. Related: the currently-commented question in `tate/sec/multiplications.tex:112` (does Φ carry the weak-codegeneracy product to $m_+$? — answer recorded there: no) deserves to be surfaced as a remark in oddp §7: Φ compares the resolutions but *not* these two products; the products serve different roles.
5. **The constants have a name.** $\partial\Delta^{r-1}$ with the cyclic action is the unit sphere $S(V)$ of the reduced regular representation $V$ of $C_r$ (free iff $r$ prime — exactly the paper's observation at `5inttomilnor.tex:39`). The periodicity of $\Lambda_*(r)$ is cup product with the Euler class $e(V) = \tilde r!\, \beta(a)^{\tilde r}$ (product of $e(L^j) = j\cdot y$ over $j = 1,\dots,\tilde r$), while the periodicity θ of $W_a(r)$ corresponds to $y^{\tilde r}$ itself. The factor $\tilde r!$ per period in Prop `prop:per_to_minimal` — and hence the coefficient ring $\mathbb Z[1/\tilde r!]$, and the constant $c$ in Theorem `thm:milnor_to_minimal` — is precisely this Euler-class ratio. The partial sums $\phi_e(a,b), \phi_o(a,b)$ in §7 should likewise be Euler/transfer classes of sub-representations. *Verify before asserting*, but if it checks out (I believe it does — it is the classical lens-space computation), §7 changes from "here is a formula that miraculously closes" to "here is the chain-level witness of a known cohomological identity", and Federico's "Find a nullhomotopy of $W_+(r)$ that gives rise to φ" gets a target.

### 3.2 What stays genuinely combinatorial

The frame does **not** trivialize Sections 6–7; it isolates them. The real content of the paper, after the reduction, is:

- straightenings with duality ⟺ equivariant assemblage maps compatible with duality ⟺ weak codegeneracies on $\Lambda_*(r)$ (Section 6, incl. the pair subdivision — this is the pair/cellular-diagonal technology, keep it explicit and central);
- the map φ with its Euler-class constants (Section 7);
- the resulting *explicit formulas* and their implementation.

Presenting the two frames first makes these three items visibly the theorem, rather than steps 9–11 of a 13-step composite.

---

## 4. The bridge: irreducibility, and the odd-p classification question

This is, I think, the highest-leverage *new content* suggestion, and it answers Federico's Further Question 6 affirmatively.

- In `axiomatic/`, **irreducible** means: every summand $V\otimes W$ of $\triangle_i[n]$ has $V\cap W = \emptyset$ — geometrically, supported on *transverse* pairs of faces; and partition chains (the coproduct of the exterior Hopf algebra) span the largest irreducible subcomplex.
- In oddp, the construction factors through the **interior** quotient $\mathrm N^*(\Delta^n_a)^{\otimes r}_{\mathrm{int}}$ — no vertex lies in all $r$ factors — which under Alexander duality is exactly the $r$-ary transversality condition ($\bigcap_j$ deleted-sets $= \emptyset$, i.e., the $r$ faces jointly cover). **Factoring through the interior quotient is the odd-p irreducibility axiom.** The paper should say this in the introduction: the construction is irreducible *by design*, not by verification.
- At p = 2, `ss:even` shows the construction equals `medina2021fast_sq` — which is precisely the **canonical construction** that `axiomatic/` proves is the unique non-zero, irreducible, free one (and equal to Steenrod's original and Real's). So the headline of the comparison section should be: *at p = 2 our construction is the construction singled out by the axiomatic characterization; the present paper is its odd-primary generalization.* This is a far stronger anchor than "agrees with [fast_sq]".
- **Named open question for the paper** (or a successor): define non-zero / irreducible (interiority) / free (no two summands in one $C_p$-orbit, no fixed summands off the corner degrees) for natural connected $p$-diagonals; conjecture that the isomorphism classes are exactly the ones arising from $p$-cyclic straightenings with duality, and that for $p = 3$ the class is unique. Evidence already in the draft: unique straightening for $p \in \{2,3\}$; computational agreement with May–Steenrod at $p=3$; several classes for $p \ge 5$. This dovetails with `axiomatic/`'s Related Work ("For p = 3 no axiomatic characterization exists but no examples are known that rule out this possibility") — the two papers would cite each other symmetrically.
- The reformulation technology of `axiomatic/sec/reformulation.tex` (constructions ⟺ elements $\triangle_i[n] \in \mathcal P(\Delta^n)^{\otimes 2}$, via representables) is exactly what Federico's Further Question 2 needs (the arity-$r$ Eilenberg–Zilber operad vs joins of $\partial\Delta^{r-1}$): natural transformations $\mathrm N_* \Rightarrow \mathrm N_*^{\otimes r}$ are classified by their values on standard simplices, and the interior/connected ones land in the grid-transposed complexes. Importing that half-page makes the operadic remarks precise.

---

## 5. Proposed reorganization

1. **Introduction.** Question in Tate terms; effectivity as the goal; main theorem with all four properties; the p = 2 anchor (canonical construction); the $p\ge5$ chain-level novelty; Khovanov as forward reference.
2. **Tate calculus for $C_p$** (≈ current §3, halved). $W, W^\vee, \widehat W, W^{st}$; norm cofibre sequence; $T_p$; algebraic Tate diagonal on homology; Tate multiplications; identity/instability/connectivity as factorizations; one operations proposition. Keep Figures 1–3 — they are good, and in this frame they depict the coefficient filtration.
3. **The Frobenius simplex** (≈ current §4 + the splitting). $\Lambda$-model, join, duality, splitting, naturality-through-normalization; functor-tensor description $\mathrm N_*(X) \cong \mathrm N_*(\Delta^\bullet_a)\otimes_{\Delta_a}X$; interior quotient and irreducibility.
4. **The reduction** (≈ current §5, collapsed). Grid transposition α, untwisting β, per-block boundary; arrival at Theorem `thm:milnor_to_minimal`: connected diagonals from cosemisimplicial maps $\mathrm N_*(\partial\Delta^r_a)^{\otimes\bullet} \to W_a(r)$ intertwining θ. (Complete the suspension half currently marked TBD.)
5. **Straightenings, subdivisions, weak codegeneracies** (current §6, the heart — keep explicit, now motivated).
6. **Periodic → minimal** (current §7) + Euler-class remark + Tate-resolution remark.
7. **Comparisons** (current §8.2, 8.3, 8.5): bar resolution, p = 2 = canonical, suspension, ≠ May–Steenrod for $p\ge5$, Brumfiel–Medina-Mardones–Morgan comparison.
8. **Effectivity and implementation** (current §8.6; report the fused `psi_dual` algorithm and the updated benchmarks).
9. **Kan spectra** — demote to a short subsection or appendix (Federico's own cost-benefit list is ambivalent; in the Tate frame its content is one sentence: the construction is compatible with the shift, so it passes to stable simplex categories).
10. **Questions**: odd-p axiomatic characterization; $\mathcal E^{st}$ as operadic Tate construction (the §3 Question, now motivated); Bockstein identification (Federico's Curiosity 2); Cartan for the join (Curiosity 3, cf. `medina2025odd_cartan` cited in axiomatic/).

---

## 6. What *not* to do

- **Do not ∞-categorify the paper.** Its comparative advantage is effectivity (formulas + implementation). The Tate frame should be stated in the concrete model $\widehat W\otimes_{C_p}(-)$ — one section, elementary proofs, with `tate/` cited for the abstract characterization once it stabilizes.
- **Do not fold the classification into this paper.** Pose it; prove it elsewhere (it will need its own partition-chain analysis at odd p, where the fixed-vs-free module decomposition of $\Lambda^{\otimes p}$ is more delicate).
- **Do not lean on disputed statements.** Anything routed through NS III.1.10 / $\mathcal D(\mathbb Z)$-naturality is off-limits (`no_go.tex`); the $\mathbb Z[1/\tilde r!]$ story must be phrased as chain-level naturality + mod-p representation, as in §2.2 above.
- **Keep the explicit examples** (`example:psi3`, `example:psi5`, the $r=5$ straightening tables, the $\Psi^\vee$ expansions in §8.2) — with the frames in place these become illustrations rather than load-bearing evidence, which is the right role for them.

---

## 7. Defect list (mechanical, checkable)

Missing/flagged proofs and content:
- `4tensorproducts.tex:150` — Lemma `lemma:simp-cosimp` proof "TO BE WRITTEN BY ANIBAL" (§3.1.3 above suggests the route).
- `4tensorproducts.tex:201` — suspension half of Theorem `thm:milnor_to_minimal` "TBD".
- `5inttomilnor.tex:82` — Prop `lemma:bartomilnor` proof "TBD" (becomes formal after the splitting).
- `3homotopycoalgebras.tex:313` — sign of φ "needs revision"; the epimorphism lemma below it is unproved.
- `3homotopycoalgebras.tex:135` — Tate remark "Needs review" (→ rewrite per §2, or import from `tate/`).
- `7pertominimal.tex` — Prop `prop:chain` proof ends with "one proceeds by induction" (the inductive step deserves the two lines it takes, since the whole section rests on it).
- `homology.tex` (tate/) — the inflation isomorphism is the input for the operations proposition; its convergence gap (Martín's margin) should be closed before oddp cites it, or oddp keeps May's classical route.

Consistency:
- `1introduction.tex:70–73` — definition of straightening uses $r$ inside a $p$-labelled definition; also compare with the fuller Def at `6milnortoper.tex:348` (intro version conflates straightening and duality).
- Terminology: consolidate {connected cyclic diagonal, stable homotopy cyclic p-diagonal, connected homotopy cyclic r-diagonal, (stable) May–Steenrod structure, cyclic p-diagonal (module level)}; suggested scheme: *p-diagonal* (module level), *unstable/stable/connected Tate p-diagonal* (chain level), *E∞-refined* for the May–Steenrod condition; use $r$ for arbitrary arity, $p$ only when prime, declared once.
- Abstract vs theorem: abstract promises "connected cyclic diagonal", theorem delivers "stable homotopy cyclic p-diagonal" — after renaming, both should say *connected* and mention $P^0 = \mathrm{id}$ and effectivity.
- `2preliminaries.tex:147` — sentence truncated mid-word: "Let $\bS$ be the pointed simplicial set that has a single non-degenerate If $X_\bullet$ is…".
- Degree conventions: `3homotopycoalgebras.tex` Prop 3.6 mixes $H_{-m}$ and "degree $-n$" vs "degree $m$" across the two propositions (3.6 vs 3.20 statement lines).
- $\theta^\vee$ display at `3homotopycoalgebras.tex:246–251` — both lines say θ, the second pair should be $\theta^\vee(e_i^\vee)$.

Housekeeping:
- Orphan files not `\input`: `sec/5omegatominimal.tex` (older $\Omega_*(r)$ route — decide merge/delete; note it contains the $S$/κ pivotal-piece machinery that `8comments`' admissibility description still echoes), `sec/document.tex`, `sec/document2.tex` (older suspension section; §8.5's content partially duplicates it), `sec/Apendix.tex` (commented out; superseded if §2's rewrite lands).
- Typos: "Barrat-Eccles" → "Barratt–Eccles" (multiple files), "Eilemberg" (tate/), "introduceed" (tate/), "alsi", "existece", "standart", "aand" (Apendix), "Steenrod-May" vs "May–Steenrod" inconsistency in the intro.
- Bibliography: add Tate 1957 and Eisenbud 1980 if §3.1.4–5 adopted; Brown is cited for the periodic resolution (good); fix `\cite{}` stub at `6milnortoper.tex:97` (the remark that the join induces the product on negative Tate cohomology — worth keeping and proving, it is the multiplicative bridge to `tate/multiplications.tex`).
- Title: of the four candidates in `oddp.tex`, the Tate frame argues for surfacing the Tate diagonal, e.g. "Effective Tate diagonals and power operations for augmented simplicial sets" — the current "Power operations and augmented simplicial sets" undersells the mechanism and the novelty.

---

## 8. Alignment with Federico's notes (`federico_notes.tex`)

| His item | Where this analysis lands |
|---|---|
| "Rewrite §3 adding what we know about the stable and the Tate resolution" | §2 (whole frame) |
| "In §5–6 talk about Tate resolutions" | §3.1.4–5 (matrix factorizations, Euler classes) |
| "Find a nullhomotopy of $W_+(r)$ that gives rise to φ" | §3.1.5 (Euler-class route gives the candidate) |
| Item 10 (drop Alexander duality?) — his own key insight (f): φ extends the identity on augmentations | Keep duality; the Frobenius frame explains *why* (f) works: the counit end of the Frobenius structure is where extensions start. His (a)–(c) "goods" are also delivered by the connective-quotient rewrite without losing (e)–(f). |
| Curiosity 2 (Bockstein), 3 (Cartan for join), 4 (Adem via Σ_r-equivariance of α) | §5.10 questions; grid picture makes 4 approachable |
| Further Q2 (EZ operad vs joins of $\partial\Delta^{r-1}$) | §4 last bullet (representability reformulation) |
| Further Q6 (relation to Anibal's cup-(2,i) axioms) | §4 — yes: interiority = irreducibility; p = 2 case = canonical construction |

---

## 9. Suggested statement of the reframed main theorem (draft wording)

> **Theorem.** Let $p$ be a prime, $R = \mathbb Z[1/\tilde p!]$. Every $p$-cyclic straightening with duality determines an effective construction that assigns, naturally in the augmented simplicial $\Delta_p$-coalgebra $X$, a connective Tate multiplication $\widehat\mu\colon T_p\big(\mathrm N^*(X)\big) \to \mathrm N^*(X)$ with the identity property. Paired with the universal Tate diagonal $\Delta^t_p$ of [tate], it induces on $H^*(X;\mathbb F_p)$ the classical power operations $P^i$ (and $\beta P^i$), with $P^i = 0$ for $i < 0$ (connectivity) and $P^0 = \mathrm{id}$ (identity). For $p = 2$ and $p = 3$ the construction is independent of the straightening; for $p = 2$ its multiplication coincides with the cup-$i$ construction characterized axiomatically in [axiomatic]; for $p \ge 5$ distinct straightenings yield non-isomorphic multiplications, all inducing the same $P^i$.

(The $p=3$ independence is currently only computational — either prove it via the uniqueness of the straightening, which the draft already asserts, or scope the claim.)
