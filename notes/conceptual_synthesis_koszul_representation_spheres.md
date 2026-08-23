# Conceptual synthesis: Koszul models, covering complexes, representation spheres, and stabilization

## Purpose

This note records the main structural observations developed from the two shared manuscripts:

- *Connective Tate Power Operations from the Regular Representation*;
- *An Axiomatic Characterization of Steenrod’s Cup-\(i\) Products*.

It assumes full familiarity with their notation and results. The goal is not to restate the constructions, but to isolate the conceptual architecture that should guide any rewrite, explanation, or further development.

---

## 1. The primary object is the covering/interior complex, not the resolution

For a simplex with \(n\) vertices, a natural \(p\)-fold chain operation is determined by a universal combination of \(p\)-tuples of faces.

The relevant output support is the covering condition
\[
F_0\cup\cdots\cup F_{p-1}=[n].
\]

It is better to regard this as the Alexander-dual form of the interior condition
\[
A_0\cap\cdots\cap A_{p-1}=\varnothing.
\]

The interior complex is
\[
I_p(n)\subset J(\Delta^{n-1})^{\otimes p},
\]
and the covering complex is
\[
\operatorname{Cov}_p(n)=\Sigma^{n(p-1)}I_p(n)^\vee.
\]

The central question is therefore:

> Why do the complexes \(I_p(n)\), or equivalently \(\operatorname{Cov}_p(n)\), naturally assemble into a cyclic resolution?

Everything else should be presented as answering this question.

---

## 2. The one-vertex Koszul model explains the shift before representation theory appears

Let
\[
K=J(\Delta^0_+)=\mathbb F_p\langle 1,x\rangle,
\qquad |x|=1,\qquad \partial x=1,\qquad x^2=0.
\]

For a simplex with \(n\) vertices,
\[
J(\Delta^{n-1}_+)\cong K^{\otimes n}
\cong \Lambda(x_0,\dots,x_{n-1}).
\]

Taking the \(p\)-fold tensor power gives
\[
\bigl(K^{\otimes n}\bigr)^{\otimes p}
\cong
\bigl(K^{\otimes p}\bigr)^{\otimes n}.
\]

Per input vertex, the source has one degree-one generator and the target has \(p\). Hence the relative degree is
\[
p-1.
\]

For \(n\) vertices, the degree of a map from the top class of \(K^{\otimes n}\) to the top class of its \(p\)-fold tensor product is
\[
pn-n=n(p-1).
\]

Thus the suspension \(\Sigma^{n(p-1)}\) is intrinsic to the tensor-Hom grading. It is not first discovered from the dimension of a representation sphere.

The representation-theoretic calculation
\[
\dim(n\bar\rho_p)=n(p-1)
\]
is the geometric realization of the same relative tensor degree.

A useful slogan is:

> The reduced regular representation is the normal representation to the \(p\)-fold diagonal in the one-vertex Koszul model.

Indeed,
\[
\rho_p\cong \mathbf 1\oplus\bar\rho_p,
\]
so the \(p\) output directions decompose into the original diagonal direction plus \(p-1\) relative directions.

---

## 3. Vertexwise transposition is the decisive change of coordinates

A \(p\)-tuple of faces can be represented by a \(p\times n\) incidence matrix.

The symmetry of chain complexes gives
\[
\bigl(K^{\otimes n}\bigr)^{\otimes p}
\cong
\bigl(K^{\otimes p}\bigr)^{\otimes n}.
\]

Before transposition, rows correspond to output faces. After transposition, each column records the incidence pattern of one input vertex across the \(p\) outputs.

For a fixed input vertex \(i\), the column determines a subset
\[
S_i\subseteq C_p.
\]

The interior condition says exactly that no column is the full subset:
\[
S_i\neq C_p
\quad\text{for every }i.
\]

Therefore each column is a proper face of \(\Delta(C_p)\), and
\[
I_p(n)\cong J(\partial\Delta(C_p))^{\otimes n}.
\]

This is the correct local-to-global decomposition:
\[
I_p(n)=B^{\otimes n},
\qquad
B=J(\partial\Delta(C_p)).
\]

The covering complex is then the shifted Frobenius dual of this tensor power.

---

## 4. The correct “top-cell” interpretation

The interior complex is not the inverse image of the top exterior monomial under the global \(p\)-fold multiplication
\[
J(\Delta^{n-1})^{\otimes p}\to J(\Delta^{n-1}).
\]

That multiplication is nonzero only for pairwise disjoint supports, which is much stronger than empty total intersection when \(p>2\).

The correct statement is local and occurs after vertexwise transposition.

For one input vertex,
\[
K^{\otimes p}=J(\Delta(C_p)).
\]

The local top monomial corresponds to the full face \(C_p\). The boundary complex is
\[
B=J(\partial\Delta(C_p))
=
\ker\!\left(
K^{\otimes p}\xrightarrow{\operatorname{tr}}\mathbb F_p[-p]
\right),
\]
where \(\operatorname{tr}\) selects the top monomial.

Hence
\[
I_p(n)=B^{\otimes n}
\]
is the simultaneous local top-cell avoidance locus.

After Alexander/Frobenius complementation, local top-cell avoidance becomes global covering:
\[
F_0\cup\cdots\cup F_{p-1}=[n].
\]

Thus:

> Covering is the Alexander dual of local top-cell avoidance.

---

## 5. Why the reduced regular representation sphere appears

The simplex \(\Delta(C_p)\) is the convex hull of the regular basis of \(\mathbb R[C_p]\). Translating its barycenter to the origin identifies its affine span with the reduced regular representation \(\bar\rho_p\). Radial projection gives
\[
\partial\Delta(C_p)\cong S(\bar\rho_p).
\]

Since joins correspond to direct sums,
\[
\partial\Delta(C_p)^{*n}\cong S(n\bar\rho_p).
\]

Therefore
\[
I_p(n)
\cong
J(\partial\Delta(C_p))^{\otimes n}
\cong
J(S(n\bar\rho_p)).
\]

This explains simultaneously:

- the cutoff \(q\le n(p-1)\);
- the free \(C_p\)-action for \(p\) prime;
- the fact that increasing \(n\) is suspension by \(\bar\rho_p\);
- the identification of the \(I_p(n)\) as finite stages of \(EC_p\).

The conceptual core is
\[
\boxed{
\operatorname{Cov}_p(n)^\vee
\;\text{is the cellular chain complex of}\;
S(n\bar\rho_p),
}
\]
up to the forced shift.

---

## 6. The three meanings of the suspension coincide

The number
\[
d=p-1
\]
should be interpreted simultaneously as:

1. the relative tensor degree per input vertex;
2. the dimension of \(\bar\rho_p\);
3. the Alexander-duality dimension of \(B=J(S(\bar\rho_p))\).

For \(n\) vertices:
\[
pn-n
=
\dim(n\bar\rho_p)
=
n(p-1).
\]

The shift in
\[
\operatorname{Cov}_p(n)=\Sigma^{n(p-1)}I_p(n)^\vee
\]
is therefore not an auxiliary convention. It is the same structural degree viewed algebraically, geometrically, and dually.

---

## 7. The semi-simplicial diagram requires objectwise desuspension

The unshifted coface maps have the form
\[
\partial_I^i\colon
I_p(n)\longrightarrow \Sigma^{-d}I_p(n+1),
\qquad d=p-1.
\]

Hence \([n]\mapsto I_p(n)\) is not literally a functor to ordinary chain complexes with degree-zero maps.

Define
\[
\widetilde I_p(n)=\Sigma^{-nd}I_p(n).
\]

Then every coface becomes a degree-zero map
\[
\widetilde\partial_I^i\colon
\widetilde I_p(n)\longrightarrow\widetilde I_p(n+1).
\]

Thus there is an honest \(C_p\)-equivariant functor
\[
\widetilde{\mathcal I}\colon
\Delta_{\mathrm{inj}}\longrightarrow
\operatorname{Ch}_{\mathbb F_p[C_p]},
\qquad
[n]\longmapsto \Sigma^{-nd}I_p(n).
\]

In the \(B^{\otimes n}\)-coordinates, a coface inserts the fundamental cycle
\[
z\in B_d
\]
in the appropriate position, together with the cyclic translations on the factors to its right.

These twists are not decorative. They are the coordinate correction required for the semi-cosimplicial identities after transposing the incidence grid.

---

## 8. The object attached to \([n]\) is a finite stage of \(EC_p\), not \(EC_p\) itself

The identification
\[
I_p(n)\cong J(S(n\bar\rho_p))
\]
assigns to the \(n\)-vertex simplex the \(n\)-th representation-sphere stage
\[
S(n\bar\rho_p).
\]

The stages form the filtration
\[
S(\bar\rho_p)\to S(2\bar\rho_p)\to\cdots\to EC_p.
\]

Thus:

> A simplex with \(n\) vertices naturally gives the \(n\)-th finite stage of a canonical model of \(EC_p\).

The colimit, or infinite join, is \(EC_p\).

---

## 9. The stacked resolution is the stabilized representation diagram in block coordinates

Let
\[
E_+
=
\mathbb F_p
\oplus
\bigoplus_{k\ge0}\Sigma^{kd}B_+.
\]

This should not be described as an additional resolution inserted into the construction. It is the cellular telescope of the finite representation stages.

It carries a period map
\[
s_{\mathrm{per}}\colon
E_+\longrightarrow\Sigma^{-d}E_+.
\]

Define the periodic suspension diagram
\[
\widetilde{\mathcal E}(n)=\Sigma^{-nd}E_+.
\]

Each elementary coface acts by
\[
\Sigma^{-nd}s_{\mathrm{per}}\colon
\Sigma^{-nd}E_+\to\Sigma^{-(n+1)d}E_+.
\]

This diagram is not constant. It is the suspension-orbit diagram generated by \(E_+\).

It factors through the cardinality functor
\[
\Delta_{\mathrm{inj}}\to\mathbb N,
\]
so it remembers only how many vertices are inserted, not where they are inserted.

---

## 10. The amalgamation is a strict naturality comparison

The binary map
\[
\xi_x\colon B\otimes B\to E_+
\]
combines two regimes:

- ordinary join below the top dimension;
- Alexander-duality overflow into the next block when the join crosses the top dimension.

Its right-associated iteration gives
\[
\psi_n\colon B^{\otimes n}\to E_+.
\]

After desuspension,
\[
\widetilde\psi_n\colon
\widetilde I_p(n)\to\widetilde{\mathcal E}(n).
\]

The key identity
\[
\psi_{n+1}\delta^i=s_{\mathrm{per}}\psi_n
\]
becomes an ordinary naturality square.

Hence
\[
\widetilde\psi\colon
\widetilde{\mathcal I}\Longrightarrow\widetilde{\mathcal E}
\]
is an honest natural transformation.

This is the precise categorical role of amalgamation:

> It identifies every positional vertex insertion on the representation-stage diagram with the unique representation-period map on the stabilized resolution.

The source remembers the position \(i\). The target forgets it. The amalgamation proves that all positional cofaces become the same stabilization after compression.

This is stronger than merely having inclusions
\[
S(n\bar\rho_p)\hookrightarrow EC_p.
\]

---

## 11. The selector and pair subdivision are strictification data

The selector gives a simplicial straightening
\[
g_x\colon \operatorname{sd}K\to K,
\qquad K=\partial\Delta(C_p),
\]
with
\[
(g_x)_*s=\mathrm{id}.
\]

It is best understood as an amalgamation of barycentric flags back into a single face.

The pair subdivision is the common cellular refinement in which Alexander duality and evaluation between primal and dual cells become strict chain maps.

Conceptually, the overflow is
\[
\text{face}
\otimes
\text{face}
\to
\text{face}
\otimes
\text{dual cell}
\to
\text{pair cell}
\to
\operatorname{sd}K
\to
K.
\]

Thus:

- representation-sphere duality is intrinsic;
- the overflow support is intrinsic;
- the selector chooses a sparse strict cellular representative;
- the selector is not additional invariant structure.

No associativity of \(\xi_x\) is needed. Right-associated iteration is only the chosen strict contraction for fixed arity.

---

## 12. The final comparison is a change of periodic coordinates

The stabilized geometric resolution \(E_+\) is periodic by \(\bar\rho_p\)-suspension.

The minimal cyclic resolution \(W_{\mathrm{res}}\) is periodic through the degree-two class
\[
u\in H^2(BC_p).
\]

With
\[
m=\frac{p-1}{2},
\]
the reduced regular representation decomposes into real two-planes and
\[
e(\bar\rho_p)=m!u^m.
\]

Thus one geometric representation period differs from the \((p-1)\)-fold minimal cyclic period by the unit \(m!\).

After defining
\[
s_E=m!s_{\mathrm{per}},
\]
one can choose
\[
\Phi\colon E_+\to W_{\mathrm{res}}
\]
with
\[
\Phi s_E=\theta_{\mathrm{res}}\Phi.
\]

The factorial is therefore not part of the simplicial combinatorics. It is the coordinate conversion
\[
\bar\rho_p\text{-periodicity}
\longleftrightarrow
u^m\text{-periodicity}.
\]

The complete categorical picture is
\[
\widetilde{\mathcal I}
\longrightarrow
\widetilde{\mathcal E}_E
\longrightarrow
\widetilde{\mathcal W}.
\]

After duality this gives
\[
\Sigma^{nd}W\longrightarrow\operatorname{Cov}_p(n),
\]
the universal kernel used in the higher diagonal.

---

## 13. The even case: irreducible support versus largest irreducible subcomplex

In the even-prime axiomatic paper, the Alexander-dual Koszul model is
\[
\widehat P(\Delta^n)\cong\Lambda(x_0,\dots,x_n),
\]
with differential given by multiplication by
\[
\omega=x_0+\cdots+x_n.
\]

A basis tensor
\[
x_V\otimes x_W
\]
is irreducible when
\[
V\cap W=\varnothing,
\]
equivalently when
\[
x_Vx_W\neq0.
\]

The span of irreducible basis tensors is not a subcomplex.

Its largest contained subcomplex is spanned by the partition chains
\[
\zeta_U
=
\Delta(x_U)
=
\sum_{V\sqcup W=U}x_V\otimes x_W.
\]

This distinction is essential.

The odd-prime interior complex is a genuine subcomplex because it is recognized before Alexander duality in contained-vertex coordinates:
\[
I_p(n)\cong J(\partial\Delta(C_p))^{\otimes n},
\]
and proper faces are closed under deleting vertices.

In the even axiomatic paper, omitted-vertex coordinates are used, and the differential adds omitted vertices. Disjointness is not preserved by that differential.

Thus there is no contradiction. The two papers use Alexander-dual Koszul conventions:

- contained-vertex coordinates: differential deletes;
- omitted-vertex coordinates: differential adds.

---

## 14. At \(p=2\), several notions coincide that separate for odd \(p\)

For \(p=2\),
\[
A_0\cap A_1=\varnothing
\]
is both empty total intersection and pairwise disjointness.

For \(p>2\), distinguish:

### Empty total intersection
\[
A_0\cap\cdots\cap A_{p-1}=\varnothing.
\]

This means no vertex lies in all \(p\) factors. It gives the whole boundary
\[
\partial\Delta(C_p)
\]
locally and therefore the representation sphere
\[
S(n\bar\rho_p).
\]

### Pairwise disjointness
\[
A_i\cap A_j=\varnothing
\quad(i\neq j).
\]

This means each vertex lies in at most one factor. It is the support of the iterated primitive Hopf coproduct
\[
\Delta^{(p)}(x_U)
=
\sum_{U_0\sqcup\cdots\sqcup U_{p-1}=U}
x_{U_0}\otimes\cdots\otimes x_{U_{p-1}}.
\]

This is strictly smaller than the interior complex for \(p>2\).

The important conceptual lesson is:

> At \(p=2\), transversality, partition support, and avoidance of the full regular-representation cell coincide. At odd primes they separate.

Therefore the odd-primary construction is not obtained by simply replacing the binary partition coproduct with its \(p\)-fold version.

---

## 15. Recommended motivational order for exposition

A theoretically motivated exposition should proceed in this order:

1. **Universal support:** natural operations are encoded by tuples of faces; irreducibility is covering.
2. **One-vertex Koszul model:** \(K\to K^{\otimes p}\) has relative degree \(p-1\).
3. **Vertexwise transposition:** the interior condition becomes local avoidance of the top cell of \(K^{\otimes p}\).
4. **Representation geometry:** \(J(\partial\Delta(C_p))\cong J(S(\bar\rho_p))\).
5. **Tensor product over vertices:** \(I_p(n)\cong J(S(n\bar\rho_p))\).
6. **Alexander duality:** covering is the dual form of local top-cell avoidance, with shift \(n(p-1)\).
7. **Semi-simplicial structure:** cofaces are \(\bar\rho_p\)-suspensions with positional cyclic twists.
8. **Stabilization:** the finite stages form the regular-representation filtration of \(EC_p\).
9. **Amalgamation:** a strict natural transformation compresses positional cofaces to one period map on the telescope.
10. **Euler normalization:** change from representation-periodic to minimal cyclic coordinates.
11. **Dualization and Yoneda evaluation:** obtain universal covering kernels and the higher diagonal.

---

## 16. Compact conceptual slogan

> The \(p\)-fold tensor power of the one-vertex Koszul complex has \(p-1\) relative directions, forming the reduced regular representation. Avoiding the local top cell produces its representation sphere; tensoring over the vertices gives \(S(n\bar\rho_p)\). Alexander duality turns this local avoidance condition into covering tuples. These finite spheres form the regular-representation filtration of \(EC_p\), and the amalgamation is the strict naturality map that identifies positional simplex cofaces with a single representation-period map. The Euler class then converts geometric representation periodicity into the standard periodicity of the minimal cyclic resolution.
