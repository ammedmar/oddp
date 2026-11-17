# Analysis of Federico's notes after the conference

Analysis of `notes/fcm_after_conference.md` (the description of PR #1 by fcmoran, 5 November 2026, branch `fcm3`) against the compiled manuscript `main.pdf` of 3 November 2026.
Numbers in parentheses, such as (37) or Lemma 5, refer to `main.pdf`.

The recursive constructions referred to below are the two lemmas of the note on recursive uniqueness, *Strong contractions and recursive constructions* (§0.1), which presents [Brumfiel–Morgan, *Explicit acyclic models and (co)chain operations*, 2026, Prop. 6.2 and Prop. 9.0].
In this file, "Lemma 1 of the note" and "Lemma 2 of the note" refer to that note; it is not yet stored in this repository.

The reading draft of Option A is `notes/recursive_route.tex` (compiled as `notes/recursive_route.pdf`).

## 1. Dictionary

| Federico | Manuscript |
|---|---|
| $N(P_p)$, the augmented polygon | $W_{\langle 2\rangle}$ (§2.5.1) |
| $N(\triangle_+^p)$ | $A_{\langle p\rangle}$, middle terms from $A^{\otimes p}$ |
| splice $\wedge$, dual $\vee$, tensor $\bar\otimes$ | $\circ$, $(-)^\vee$, $\otimes$ of §2.4.6 |
| $\Omega^{\bar\otimes}(E)$, $\Omega^{\wedge}(E)$ | the towers $(E^{\otimes r})_L$ and $(E^{\circ r})_L$ with cofaces $\delta^\eta_i$ and $\eta^\circ_r$ (§2.4.5, §2.4.7, §2.6.3) |
| $\psi$ | $c$, built from $\xi_1$ and $\xi_r$ (§2.6) |
| $\phi$, and its dual $f$ | $\gamma$ (Lemma 5); its dual composed with $D_{\langle p\rangle}$ in (41) |
| $W_{st}$ | the complete resolution $\widehat W$ and (42) |

## 2. What the notes say, section by section

**Extensions.**
The vocabulary (core, augmentation, coaugmentation), the generators of $\mathrm{Ext}$, the minimal resolution as the splice of polygons, and the tensor product defined after erasing the coaugmentation are §2.4–2.5 of the manuscript.
Two corrections.
"Any extension is self-dual" is too strong: duality preserves at most the class, and even that needs a sign check, since $\rho \mapsto \rho^{-1}$ acts by $-1$ on $H^2(C_p;\mathbb{F}_p)$; being isomorphic to the dual as an extension is a different, stronger property, which the simplex (via $D_{\langle p\rangle}$) and the polygon both have.
In the "easy" theorems, $r$ and $p$ are used interchangeably (e.g. $\Sigma_r$ for $\Sigma_p$).

**Eilenberg–Zilber and extensions.**
- Question (nn), whether the Poincaré-duality map is an isomorphism, is answered by (7) together with (12): natural operations are the totalization of the cosemisimplicial complex $N_a^{\otimes p}$, and Frobenius duality identifies it levelwise with the dual side.
- The first "easy" theorem is the transposition (8); the description of the face maps (forget a factor if it is the top simplex, zero otherwise) is exactly the trace formula (54).
- The theorem "to be understood", removing top simplices, is the projection-defect argument (55) and Lemma 12. The manuscript proves a chain map; the claimed isomorphism of realizations is open.
- The second "easy" theorem is (56).

**The map $\psi$.**
This is the substantive part.
He contracts the splice by coning with a vertex inside each block and, at the junction, by the composite of the two block contractions through $\Bbbk$.
With that contraction, $\psi$ is determined by a choice of representatives of the free $C_p$-orbits, which is Lemma 1 of the note; he observes that choosing representatives is the same as choosing a cyclic straightening.
His two fixes for semisimpliciality correspond to the manuscript: the twist $\rho^0 \otimes \rho^1 \otimes \cdots$ is the $\rho^{-1}$ in $c_{r+1} = \xi_r(\mathrm{id} \otimes \rho^{-1} c_r)$, and "representatives avoiding $p-1$" is Lemma 9, where $g^\dagger$ is face-carried.
His question: why does the manuscript need pair subdivision and barycentric subdivision at all?

**The map $\phi$.**
His $f$ is $\gamma$, and his remark that the constant $(m!)^n$ comes from comparing classes in $\mathrm{Ext}$ is (37) and (38).
He asks what happens if one uses the contraction of the polygon instead, and whether Poincaré duality on both sides is needed.

**Topological extensions.**
CW structures on discs with a single top cell; join gives the tensor product, splice gives the splice.
The three resolutions become cellular chains of free models of $EC_p$: splicing polygons (minimal), splicing simplices (periodic), and joining copies of $S(G)$, which is $S(\infty\bar\rho)$ (Milnor type).
Whether the maps are induced by maps of spaces: up to homotopy this is automatic, since any two free $G$-CW models of $EG$ have an equivariant cellular map between them; on the nose it is a genuine question.

**Efficiency.**
All maps except $\phi$ are claimed to send basis elements to $\pm$ basis elements or zero, so there are no cancellations in composites; he is unsure for $\psi$.

**Duals (internal).**
The covariance problem is already handled in the manuscript, which works with the predual and dualizes at the end (Theorem 13).

## 3. Findings

**Euler class.**
$A_{\langle p\rangle}$ is the augmented cellular chain complex of the free $C_p$-sphere $S(\bar\rho)$, so its class should be $\pm e(\bar\rho)$.
As a complex representation $\bar\rho = \bigoplus_{j=1}^m \lambda^j$, so $e(\bar\rho) = \prod_{j=1}^m (j\,y) = m!\,y^m$.
The manuscript's (37) gives $(m!)^{-1} y^m$.
These agree up to sign by Wilson's theorem: $-1 \equiv (p-1)! \equiv (-1)^m (m!)^2$, so $(m!)^{-1} \equiv (-1)^{m+1} m!$.
This is a natural content for Remark 6.

**Computer checks** (Python implementation over $\mathbb{F}_p$, $p = 3, 5, 7$):
- The polygon cone, completed at the seams through $\Bbbk$, is a contraction of $(W_{\langle d\rangle})_L$ with projection only in the top degree. Lemma 1 of the note, in a variant for projections in the top degree, gives a direct map $\phi \colon (A_{\langle p\rangle})_L \to (W_{\langle d\rangle})_L$ with terminal coefficient $(m!)^{-1}$, for every choice of orbit representatives. This answers Federico's question on $\phi$ positively: the polygon contraction works and no Poincaré duality is needed.
- The splice cone of $(A_{\langle p\rangle} \circ A_{\langle p\rangle})_L$ gives, by the same variant, a map $\xi_1$ whose lower block is the join. Identity (44) holds whenever the representatives are fixed by their first nonempty factor and contain the vertex $1$; a proof by uniqueness is in the draft. Identity (46) holds with the twist $\rho^{-1}$ exactly when the face representatives avoid the predecessor $\rho^{-1}$ of $1$ (with "avoid $\rho$" the twist becomes $\rho$). This is Federico's rule "avoid $p-1$", and the manuscript's condition in Lemma 9.
- Efficiency: $\xi_1$ sends basis elements to $\pm$ basis elements for $p = 3, 5$, but has up to two terms for $p = 7$. $\phi$ has up to $1, 2, 4$ terms for $p = 3, 5, 7$.

## 4. Options

**The main decision is how to construct $\xi_1$.**
- **Option A, recursive throughout.** Organize the paper around the three towers of extensions and build $\gamma$, $\xi_1$ and $\phi$ by Lemma 1 of the note and its variant. Pair subdivision (§2.2–2.3), the cap map, the straightening, $D_{\langle p\rangle}$ in the assembly, and Proposition 7 disappear. Gain: a shorter, uniform paper aligned with Federico's view. Loss: the Poincaré-duality interpretation, and closed formulas above the seam.
- **Option B, geometric construction plus characterization.** Keep the manuscript's $\xi_1$ and prove that it is the normalized map of Lemma 1 for the representatives determined by $g$. Not verified.
- **Option C, recursive in the body, geometry at the end.** Option A's construction, with a final section on the geometric interpretation (cap product with the fundamental class of $S(G)$; the complementation involution exchanging (44) and (46); "capping with the unit" for Proposition 4).

**Smaller additions, compatible with all three.**
1. Present $W_{\langle 2\rangle}$ as the cellular chains of the polygon, with a short subsection on topological extensions.
2. Fill Remark 6 with the Euler class identity.
3. Add the efficiency remark, with the data above.
4. Keep the restriction to $p$ prime: freeness of the orbits is what the contraction argument needs, and non-prime orders are irrelevant for mod $p$ Steenrod operations.
5. Answer Federico's questions on the record: (nn) is (7) and (12); the "to be understood" theorem is Lemma 12, as a chain map.

## 5. Open items for Option A

1. A proof of (46) for the recursive $\xi_1$.
2. The signs in the isomorphism $\mathrm{St}^\circ_L(W_{\langle d\rangle}) \cong W^\vee$.
3. Closed formulas for $\phi$, if wanted.
4. Whether to keep pair subdivision as an interpretation (Option C).
