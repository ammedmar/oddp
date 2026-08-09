# Review of the current draft — 7 August

## Verdict

The first half (through *Passage to ordinary chains*) is correct, and I verified the sign conventions
rather than taking them on trust: the pair
\(\partial_{\Sigma V}=-\partial_V\), \(\partial_{V^\vee}(f)=(-1)^{|f|+1}f\partial\)
is exactly the pair that makes \(\rD_n^a\) a chain map, and the apparently asymmetric placement of signs
(\((-1)^{q-n}\) in \(\partial_{\mathrm h}\) on the \(C\) side, \((-1)^n\) in \(\partial_{\mathrm v}^\circ\) on the
\(C^\circ\) side) is *forced* and *consistent*. Lemma `natural_operations_predual` is true; only its proof
misdescribes what is being transposed.

The second half is structurally sound and, as far as I can check, internally consistent. But it never states
what the constructed map **does**, and the degree bookkeeping produces something I do not think is the intended
object: the composite factors through \(\widehat W/\widehat W_{<-d}\cong\susp^{-d}W\), not through \(W\), and
consequently \(\Psi(e_0)\) is a degree-zero element that is **not a cycle** — hence not a chain-level diagonal.
This is §3 below and is the one thing I would resolve before anything else.

---

## 1. Verified correct

Checked in detail, sign by sign where signs occur.

**Algebraic and simplicial setup.** \(\partial^2=0\) on \(V^\vee\); \((\susp^aV)^\vee=\susp^{-a}V^\vee\) on the nose
with the stated conventions. \(\rD_n^a\) is a chain map: writing \(\partial_{\susp V}=s\partial_V\) and
\(\partial_{V^\vee}f=(-1)^{|f|+\epsilon}f\partial\), the requirement is \(s^{n+1}(-1)^{n+\epsilon}=1\) for all \(n\),
forcing \(s=-1,\epsilon=1\). The draft's conventions are precisely these — worth one sentence saying so, since a
reader will otherwise wonder why \(\epsilon=1\) rather than \(0\).

**Lemma `natural_operations_totalization`.** Correct including the \((-1)^{q-n}\), which is not a free bicomplex
convention: on total degree \(m\) it equals \(-(-1)^m\), the Koszul sign in \(\partial u=\partial u-(-1)^mu\partial\).
The bicomplex identities: \(\partial_{\mathrm h}^2=0\) from \(\delta_{n+1}\delta_n=0\), and
\([(-1)^{q-n}+(-1)^{q-n-1}]\delta_n\partial_{\mathrm v}=0\).

**Pairing.** Degree \(n+1\), non-degeneracy, \(\rD_n^a(x)([\varnothing])=\omega_n(x)\) so the kernel is exactly
\(N_a\rS(n)\), and the shift arithmetic \(\susp^{n+1}(\susp N[n])^\vee\cong\susp^nN[n]^\vee\) dualizing to
\(N[n]\cong\susp^nN_a^\vee\rS(n)\). Homology check passes:
\(H_*(\susp^n(N_a\rS(n))^\vee)=\Fp\) in degree \(0\).
The Leibniz identity holds *for degree reasons alone* — \(x*y\) would sit in degree \(n+2\) and \(N_a[n]_{n+2}=0\) —
which makes it independent of the join's sign conventions. One clause, and worth it.

**Lemma `natural_operations_predual` — the statement is true.** I checked the two compatibilities separately.
Let \(\Xi_n\) be \(\rD_n^{\ot p}\) followed by the interchange, so \(\Xi_n\) is a chain map
\(C_{n,\bullet}\to (C^\circ_{n,-\bullet})^\vee\); write \(\angles{\!\angles{a,b}\!}\) for the induced pairing, so
\(\angles{\!\angles{\partial_{\mathrm v}a,b}\!}=(-1)^{q+1}\angles{\!\angles{a,\partial^{(n)}b}\!}\) with \(q=|a|\).

- *Vertical.* With \(a=x_n\in C_{n,n+m}\): the required identity is
  \(\angles{\!\angles{\partial_{\mathrm v}x_n,y_n}\!}=(-1)^{m+1}\angles{\!\angles{x_n,\partial^\circ_{\mathrm v}y_n}\!}\).
  LHS \(=(-1)^{n+m+1}\angles{\!\angles{x_n,\partial^{(n)}y_n}\!}\), RHS \(=(-1)^{m+1}(-1)^n(\cdots)\). Equal. The
  \((-1)^n\) is exactly right.
- *Horizontal.* On \(C_{n-1,q}\) with \(q=n+m-1\) the sign \((-1)^{q-n}\) equals \((-1)^{m+1}\), which is also the
  global sign coming out of the dual differential. The two \((-1)^{m+1}\) cancel, leaving the requirement that
  \(\partial^\circ_{\mathrm h}\) be the **plain** transpose of the unsigned \(\delta_n=\sum(-1)^i N(\delta^i)^{\ot p}\).
  That is what the draft defines.

So the conclusion holds, \(\Sigma_p\)-equivariantly (\(\rD_n^{\ot p}\) is a tensor power of a degree-zero map, and
the interchange is equivariant). **But the proof as written is wrong in its description:**
\(\partial^\circ_{\mathrm h}\) is the transpose of \(\delta_n\), *not* of \(\partial_{\mathrm h}\); and
\(\partial^\circ_{\mathrm v}\) is not the transpose of \(\partial_{\mathrm v}\) — the transpose is \(\partial^{(n)}\),
and the \((-1)^n\) is the totalization/suspension sign. One sentence fixes it, and it is worth fixing because the
whole point of the subsection is that the signs are not interchangeable.

**Transposition.** \(N_a[n]\cong N_a[0]^{\ot(n+1)}\) (the Koszul-complex description), the formula
\(S_i=\{j\mid i\in T_j\}\), and the identification of the Alexander adjoint with
\(\id^{\ot i}\ot\omega_{p-1}\ot\id^{\ot(n-i)}\) — this last is a genuinely nice observation and it is correct:
"\(i\in T_j\) for every \(j\), then delete \(i\)" transposes to "\(S_i\) is full, then delete the \(i\)-th slot".
Degree zero after the shift \(\susp^{-np}\to\susp^{-(n-1)p}\). Also \(T_j\subsetneq[n]\ \forall j
\iff\bigcap_iS_i=\varnothing\), and \(L_\bullet\) is closed under the faces (if \(S_i=G\) then deleting it does not
change the intersection).

**Resolutions and extensions.** \(\widehat W_{<0}\) is a subcomplex and the quotient is \(W\) (the point being
\(\partial e_0=\mathcal Ne_{-1}\in\widehat W_{<0}\)). Block translation is a chain iso because \(d\) is even.
\((N_a\rS(G))_k\) is \(\Fp[G]\)-free for \(1\le k\le d\) (\(p\) prime, so no proper nonempty subset is invariant), and
the displayed sequence is exact because \(\rS(G)\simeq S^{p-2}\). The minimal \(d\)-extension is exact because
\(d-1\) is odd, so the last map is \(T\) and \(\ker T=\Fp\{\mathcal N\}\). The simplex extension is self-dual under
\([S]\mapsto[G\setminus S]\), which is what licenses "the Alexander isomorphism … and its compatibility with
splicing"; degrees match (\([-(r-1)d,\,d]\) on both sides).

**Projections and comparisons.** The projection is a chain map: at the top, \(\varepsilon\partial=0\); one step down,
\(\pi\partial x=\varepsilon(x)z=\partial\pi x\). The iterated comparison commutes with the projections *including
the scalars*: the \(r\)-fold splice of a comparison with terminal scalar \(a\) has terminal scalar \(a^r\), and in
degree \(rd\) both composites give \(a^r\varepsilon\). This is cleaner than rescaling by \(a^{-n}\) at each stage,
as an earlier draft did. The dual minimal diagram is degreewise eventually constant with colimit \(\susp^dW^\vee\).

**Cosemisimplicial structure on \(\mathcal J^\bullet\).** \(z\) is invariant (\((-1)^{p-1}=1\)) and even, so the
\(\zeta_i\) are degree-zero chain maps and satisfy \(\zeta_j\zeta_i=\zeta_i\zeta_{j-1}\). Degree count confirms
\(\susp^{-nd}\), not \(\susp^{-np}\).

**Projection defect.** \(\pi\partial-\partial\pi=z\omega_G\) is correct on both \([G]\) and proper faces, and has
degree \(-1\) as it must.

---

## 2. The two sign checks the draft leaves to the reader (both pass)

These are the places where "after the totalization suspensions and signs" is doing real work. I checked them;
they work, but for non-obvious reasons that deserve a line each.

**(a) The alternating sign in the face maps is a Koszul artifact.** Take the *naive* Koszul face
\(d_i=\id^{\ot i}\ot\omega_G\ot\id^{\ot(n-i)}\), which carries the sign \((-1)^{\sum_{k<i}|a_k|}\) because
\(|\omega_G|=-p\) is odd. These satisfy \(d_id_j=-d_{j-1}d_i\) for \(i<j\) — not the semisimplicial identities —
because \(\omega_G(a_i)\ne0\) forces \(|a_i|=p\) odd. Writing the honest faces as \(D_i=\eta_id_i\), the identity
\(D_iD_j=D_{j-1}D_i\) forces \(\eta_j=-\eta_{j-1}\), i.e. \(\eta_i=(-1)^i\eta_0\). So the \((-1)^i\) in the
semisimplicial differential is not an extra convention: it is what the transposition signs already supply.

**(b) The defect matches on the nose.** Expanding \(\pi^{\ot(n+1)}\partial-\partial\pi^{\ot(n+1)}\) by Leibniz
gives slot \(i\) the prefactor \((-1)^{\sum_{k<i}|a_k|}\) — the *same* Koszul sign that \(d_i\) carries — while
\(\zeta_i\) contributes nothing (\(|z|=d\) even). Hence

\[
\kappa_n\partial_{\mathrm{int}}-\partial_{\mathrm{int}}\kappa_n=\sum_{i=0}^n\zeta_i\kappa_{n-1}d_i ,
\]

with the *unsigned* sum over the naive \(d_i\), which by (a) is the alternating sum over the honest faces. So the
defect really is the horizontal differential, and the assembly
\(\Tot^\oplus(L_\bullet)\to\operatorname{colim}\mathcal J^\bullet\) goes through (in the colimit
\(j_n\zeta_i=j_{n-1}\) collapses the \(i\)-sum). This is the single most delicate point in the paper and currently
gets half a sentence.

---

## 3. The main issue: what does the map do?

The draft constructs an equivariant chain map \(\widehat W\to\Nat_N(p)\) and stops. There is no statement of what
\(e_0\) maps to, and I think the answer is not the intended one.

**Degree bookkeeping.** The colimit of the dual minimal diagram is \(\susp^dW^\vee\), concentrated in degrees
\(\le d\). Dualizing, \(\Psi\) factors as

\[
\widehat W\twoheadrightarrow\widehat W/\widehat W_{<-d}\cong\susp^{-d}W\longrightarrow\Nat_N(p),
\qquad e_q\longmapsto\bar e_{q+d}.
\]

**Consequence.** \(\partial e_0=\mathcal Ne_{-1}\) and \(e_{-1}\) is *not* killed (\(-1\ge-d\)), so
\(\partial\Psi(e_0)=\mathcal N\Psi(e_{-1})\), which vanishes only if \(\Phi\) annihilates \(\pNat_{\ge1}\). It does
not: \(\kappa_n\) is visibly nonzero on \(\pNat_1\) (e.g. \(p=3\), \(n=1\), \([\{1\}]\ot[\{\rho,\rho^2\}]\), degree
\(1\), all \(S_i\) proper). So \(\Psi(e_0)\) is a degree-zero element that is not a cycle, hence not a natural chain
map \(N\to N^{\ot p}\).

**What \(e_0\) does hit.** Tracing the \(n=0\) summand: \(L_0=\Fp[\varnothing]\), \(\kappa_0[\varnothing]=[\varnothing]\),
\(c_1[\varnothing]=1\in\Fp\), which under Alexander self-duality is the dual of the terminal \(\Fp\), which under the
comparison acquires the scalar \(a\) and stabilizes to \(a\varepsilon^\vee\) on \(W_d\). After the translation
\(\susp^d\widehat W^\vee\cong\widehat W^\vee\) this pairs with \(e_0\in\widehat W\). So

\[
\Psi(e_0)_0=a\,[0]^{\ot p},
\]

i.e. \(\Psi(e_0)\) agrees with \(a\Delta\) on \(0\)-simplices. Two things follow: the normalization \(a^{-1}\) should
be inserted somewhere, and — more importantly — \(\Psi(e_0)\) *looks* like a diagonal in degree \(0\) but fails to
be one because it is not closed.

**Why this is structural, not a slip.** No nonzero cocone \(\mathcal J^\bullet\to W^\vee\) exists: \(h_0\) would
have to kill \(\mathcal J^0\) in degrees \(\ge1\), and then \(h_0([\varnothing])=\partial h_0([a])=0\). The image of
\(\kappa\) lies in degrees \(\le d\) (all \(S_i\) proper forces \(\sum|S_i|\le(n+1)d\)), and \(\kappa_0\) hits only
\([\varnothing]\), the bottom of \(\mathcal J^0\), which Alexander duality sends to the *top* of the truncation. So
the factorization through \(\operatorname{colim}\mathcal J^\bullet\) cannot produce the classical
\(\Phi\colon\pNat\to W^\vee\), which kills \(\pNat_{>0}\) outright.

**What to do.** Either (i) state and prove a normalization lemma identifying \(\Psi(e_0)\) up to homotopy and
explain why a non-closed degree-zero value is acceptable for the intended Tate-type application; or (ii) accept
that the construction gives a \(d\)-shifted structure and say so, indexing the operations accordingly; or
(iii) change the comparison so that the target is \(W^\vee\), which by the paragraph above means the factorization
through \(\mathcal J^\bullet\) has to be given up or modified. As it stands a reader cannot tell which of these is
intended, and the classical reading (\(e_0\mapsto\) diagonal, factoring through \(W\)) is not what is delivered.

---

## 4. Gaps and unstated hypotheses

1. **The straightening carries the whole technical load in two sentences.** "Choose a \(G\)-equivariant self-dual
   straightening" presupposes the selector \(x_A\in A\) with \(x_{\rho A}=\rho x_A\) and \(\rho^{-1}x_A\notin A\),
   whose existence needs the free \(G\)-action on proper nonempty subsets. This should at minimum be a lemma
   statement.

2. **An unstated hypothesis is used.** The induction \(c_{r}\zeta_i^{\mathrm{tw}}=s_{\mathcal R}c_{r-1}\) for \(i>0\)
   requires \(\xi(a\ot s_{\mathcal R}w)=s_{\mathcal R}\xi(a\ot w)\), which is not among the listed properties of
   \(\xi\). The identity \(\xi(a\ot z)=s_{\mathcal R}(a)\) is its base case \(w=1\); they belong together.

3. **The cyclic correction should be displayed.** It is the step an earlier draft got wrong. The needed identity is
   \(\Theta_n\zeta_i=\zeta_i^{\mathrm{tw}}\Theta_{n-1}\) with
   \(\Theta_n(a_0\ot\dots\ot a_n)=a_0\ot\rho^{-1}a_1\ot\dots\ot\rho^{-n}a_n\); I verified it (using \(\rho z=z\)),
   and that it gives \(c^n\zeta_i=\sigma_nc^{n-1}\) for the *untwisted* cofaces. It is also worth noting that
   \(\Theta_n\) is equivariant only because \(G\) is abelian, since the equivariance of the cocone depends on it.

4. **\(\kappa_n\) is not surjective and \(\mathcal J^\bullet\) is larger than needed.** The image is spanned by
   tensors with all \(S_i\subsetneq G\) *and* \(\bigcap_iS_i=\varnothing\); the intersection condition survives
   \(\pi^{\ot(n+1)}\). At \(n=0\) the image is just \(\Fp[\varnothing]\). This is a cosemisimplicial subobject closed
   under \(z\)-insertion, so nothing breaks, but one sentence should say the enlargement is deliberate.

5. **\(\ot p\) versus \(\ot G\).** The identification of the \(p\) tensor factors with \(G\), and hence the
   restriction of the \(\Sigma_p\)-action to the cyclic one, is never made. It is the hinge between the two halves.

6. **\(\Sigma_p\) versus \(G\)-equivariance of the final map.** Lemma `natural_operations_predual` is
   \(\Sigma_p\)-equivariant; everything after is only \(G\)-equivariant. Fine, but say it.

7. **\(p=2\) is excluded** and the exclusion is load-bearing: \(d\) even is used for the block translation being a
   chain map, for \(\zeta_i\) carrying no Koszul sign, and for \(\pi_n\) being a chain map. Worth one remark.

8. **\(\operatorname{colim}_{\simplex_{\mathrm{inj}}}\mathcal J^\bullet\) is not filtered** (parallel injections are
   not coequalized), so it is a genuine coequalizer and could be badly behaved. Since only the cocone property is
   used, it might be cleaner to say "cocone" and treat the colimit as notation.

---

## 5. Ambiguities

- "After the required factorwise cyclic correction" — unclear whether \(\Theta_n\) is folded into \(c_r\) or applied
  before it, and the reader cannot reconstruct \(h_n\) from the text.
- "Self-dual straightening" — self-dual with respect to what? Presumably the second selector map satisfying the same
  cancellation identity, but as written this is a term of art with no referent.
- "The internal boundary defect of the \(\kappa_n\) is exactly the image of the horizontal differential" — "image"
  under what? The precise statement is §2(b) above.
- The scalar \(a\) is introduced but never used again; whether the final map is normalized is left open (it is not —
  see §3).

---

## 6. Notation

- **\(N\) collides with itself**: the chains functor and the norm element \(1+\rho+\dots+\rho^{p-1}\). Rename the
  norm (\(\mathcal N\)).
- \(\mathcal J(\delta_i)\) should be \(\mathcal J(\delta^i)\); \(L^a(\delta_i)\) likewise. Cofaces and faces are
  currently both written with subscripts.
- \(\omega_{p-1}\) and \(\omega_G\) are the same functional; pick one.
- \(\simplex^a_{inj}\) appears once unitalicized/mis-macroed.
- \(\Theta_n\) will collide if the duality isomorphism of §*Pre-dual* is ever named.

---

## Response to the review

The local sign audit is useful, especially the correction to the proof of the predual lemma, the tensor-power defect calculation, and the compatibility checks for the straightening and the projection diagrams.
The proof correction belongs to fixed Section 1 and is therefore recorded for later rather than implemented in the present rewrite.

The objection in §3 does not apply to the stated construction.
The source of the transposed map is the complete resolution \(\widehat W\), where \(\partial e_0=Ne_{-1}\).
Consequently, the chain-map condition is
\[
\partial\Psi(e_0)=N\Psi(e_{-1}),
\]
not \(\partial\Psi(e_0)=0\).
Thus \(\Psi(e_0)\) need not be a cycle, and its failure to be one is not an obstruction.
The observed factorization through \(\widehat W/\widehat W_{<-d}\cong\susp^{-d}W\) is compatible with, and is the linear dual of, the displayed factorization through \(\susp^dW^\vee\).
It does not produce the connective factorization excluded from the scope of this rewrite.
Moreover, nonvanishing of \(\kappa_n\) does not by itself establish nonvanishing after the straightening, Alexander, and minimal-comparison maps.

The actionable points have been incorporated minimally: the tensor factors are explicitly indexed by \(G\), the final equivariance is stated as \(G\)-equivariance, the tensor-defect sign mechanism is made explicit, the straightening statement now includes existence and block-translation compatibility, and the scalar at the terminal endpoint is tracked under iterated splicing.
No description of the image of \(\kappa_n\), connective normalization, computation of \(\Psi(e_0)\), or additional notation has been added, since none is needed to construct the map \(\operatorname{pNat}_N(p)\to\widehat W^\vee\).
