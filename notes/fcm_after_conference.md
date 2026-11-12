# Federico's notes after the conference

Source: pull request #1 "Federico's notes about extensions" on ammedmar/oddp, opened by fcmoran on 2026-11-05 from branch `fcm3` into `main`.
The text below is the pull request description, copied verbatim.

---

*Comments after the RET meeting (late october 2026). Many of them are already in the document "extensions".*
### Extensions
##### Cyclic extensions
* $P_p$ the (augmented) polygon with $p$ sides and the natural $C_p$-action. $\triangle_+^{p}$ the augmented simplex on $p$ vertices. 
* $\mathrm{Ext}^*(\mathbb{F}_p,\mathbb{F}_p)$ is generated as a ring by a class in degree $1$, given by the extension $\mathbb{F}_p\oplus \mathbb{F}_p$ with the action by $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and a class in degree $2$, given by $N(P_p)$, with the standard cyclic action. None of these generators are canonical, but these choices give a basis of the whole $\mathrm{Ext}$, that we will use. Since the minimal resolution $W(p)$ is the splicing of $N(P_p)$, this basis coincides with the basis of the minimal resolution.
* To have a well-defined vocabulary, an extension has a core, an augmentation and a coaugmentation.
##### Operations between extensions
* The splice of extensions will be denoted $\wedge$. The dual of an extension will be denoted $\vee$ and defines the same class as the original extension (at least for $R=\mathbb{F}_pC_p$). In particular, any extension is self-dual. The extensions $N(\triangle_+^{p})$ and $N(P_p)$ are self-dual through an isomorphism of chains (which is stronger).
* The tensor product of extensions will be denoted $\bar{\otimes}$. It is a new extension that is obtained as the tensor product of the chain complexes that result from erasing the coaugmentation and then adding a posteriori a new coaugmentation. The bar there is to remember that it is **not** the tensor product of the extensions seen as chain complexes.
* If $E\in \mathrm{Ext}(\mathbb{F}_p, \mathbb{F}_p)$ is an extension, then we can form a cosemi-simplicial object $\Omega^\bar{\otimes}(E)$ of extensions as follows: In dimension $n$, it is $E\bar{\otimes} \overset{n}{\dots}\bar{\otimes} E$, and the coface maps are given by tensoring the coaugmentation of $E$ in $i$'th position with a bunch of identities. Similarly, we can form a cosemi-simplicial object $\Omega^{\wedge}(E)$ as follows: In dimension $n$, it is $E\wedge \overset{n}{\dots}\wedge E$, and the coface maps are all equal to the shift by the length of the extension.
### The Eilenberg--Zilber and extensions
* The diagonal $\Delta$ on sets gives a distinguished element in $\mathrm{Hom}(N(\triangle_+^{n}), N\left(\triangle_+^n)^{\otimes p}\right)$ for each $p$: the map $\sigma \mapsto \sigma\otimes \dots \otimes \sigma$, where $\sigma$ is the top simplex.  Via Poincaré duality, we have an action of $\Sigma^{rn}N^\vee(\triangle_+^n)^{\otimes p}$ on the target, and evaluating this action on the distiguished element we obtain a map $$\Sigma^{(p-1)
 n}N^\vee(\triangle_+^n)^{\otimes p} \longrightarrow \mathrm{Hom}(N(\triangle_+^{n}), N\left(\triangle_+^n)^{\otimes p}\right)$$that preserves the cosimplicial structure on both sides (the left hand-side can be replaced, using Poincaré duality by $N(\triangle_+^{n})^{\otimes p}$, which has a more familiar cosimplicial structure). **Question (nn):** *Is this map an isomorphism of cosimplicial chain complexes?*
	* Actually, there are four distinguished maps, another is $\sigma\mapsto \emptyset\otimes \dots \otimes \emptyset$.
* **Theorem**: (easy) There is a $\Sigma_r$ equivariant isomorphism of simplicial chain complexes  $$\Sigma^{(p-1)n} N(\triangle_+^p)^{\otimes n}\cong \Sigma^{(p-1)n}N(\triangle_+^n)^{\otimes p}.$$ On the left-hand side, the i-th face map forgets the ith factor if that factor is $\sigma$ (the top simplex) and is zero otherwise (*taking $n$ to infinity, the left-hand sidechain complex of the Milnor construction on the free CW-complex $\triangle^{p}$, removing the top simplex gives a free action*)
* **Question:** *read the original paper of Eilenberg--Zilber*.
* **Theorem:**  (to be understood) There is a cosemi-simplicial structure on $\Sigma^{(p-1)n}N( \partial\triangle_+^n)^{\otimes p}$ whose realization is isomorphic to the realization of  $\Sigma^{(r-1)n}N( \triangle_+^n)^{\otimes r}$ as a simplicial chain complex (the top simplices are the non-interior simplices). *I think this is a good place to move from (co)simplicial objects in chain complexes to (co)semi-simplicial objects in extensions.*
* **Theorem**: (easy) There is a $\Sigma_p$-equivariant isomorphism of cosemi-simplicial chain complexes $$\Omega^{\bar{\otimes}}(N(\triangle_+^p))\cong \Sigma^{(r-1)n}N(\partial \triangle_+^p)^{\otimes n}$$ *I think this theorem should be phrased in terms of extensions rather than chain complexes. Removing the top simplex is completely explained if we work with extensions rather than chain complexes*.(Taking $n$ to infinity, the left-hand side is a W-construction (bar resolution) of the chains of $\partial\triangle_+^p$ as a $\mathbb{F}_pC_p$-module)
* **Remark:** If the EZ(p) can be identified with $N(\triangle^n)^{\otimes p}$, which belongs to the world of extensions, maybe we can phrase everything in terms of extensions...

### The map $\psi$
* If $\eta_0,\eta_1$ are chain contractions for two extensions, then the splice of the extensions has a chain contraction $\eta$ that is obviously defined except at the junction, where it is the composition $\eta_1\circ \eta_0$
* We want to produce a map $\Omega^{\bar{\otimes}}(N(\triangle_+^p))\to \Omega^{\wedge}(N(\triangle_+^{p}))$ via the chain contraction $\eta$ on $N(\partial \triangle_+^{p-1})$ that cones each simplex with the vertex $[0]$. It is easy to see that it is enough to construct the map in dimension $2$ (in dimension $1$ is the identity). Using the contraction $\eta$, we only need to choose representatives of the orbit of the action of $C_p$ on $N(\triangle^p_+)\bar{\otimes} N(\triangle^p_+)$. *This is the same a cyclic straightening: The representatives are those subsets whose straightening is 0*. The resulting map has one pro and one con:
	* (pro) it extends the join product, which seems nice (though I think we do not use this property)
	* (con) it does not respect the semi-simplicial structure.
	Interestingly, one can make the map semi-simplicial after two changes, that keep the pro.
	1. Apply on $\Omega^{\bar{\otimes}}(N(\triangle^p_+))$ the automorphism $\rho^0\otimes \rho^1\otimes \dots$ 
	2. Choose representatives that do not contain $p-1$ (this is equivalent to have a cyclic straightening with duality)
		**Question:** *Are there other solutions?*
		This viewpoint does not need at all the pair or the barycentric subdivisions. **Question:** Why were they there in the first place? Are they related to coning with the vertex $[0]$?
* **Why do we need primes?:** Regarding the map $\psi$, if $p$ is not a prime, then $N(\triangle^p_+)$ is not a free extension, so we cannot use the chain homotopy to build the map (before we had observed this: *straightenings == choices of representatives of free orbits*). Nonetheless, the action is not free on both sides, so it is worth checking whether the map might exist anyway. **Question:** Does this map exist? Both classes represent the same element in $\mathrm{Ext}$, so a zigzag of maps exists. The problem is whether one can produce a map and also that respects the cosemi-simplicial structure. Since $C_{pq} = C_p\times C_q$ if $p$ and $q$ are coprime, maybe it is enough to solve the problem for prime powers, and use Künneth theorem to compute extensions. 
#### The map $\phi$
* The contraction $\eta$ gives a chain map $f\colon N(P_p)^{\wedge \frac{p-1}{2}}\to N(\triangle^{p}_+)$ and shows that $N(\triangle^{p}_+)$ defines the element $\left(\frac{p-1}{2}\right)! N(P_p)^{\wedge \frac{p-1}{2}}$.  The map $\phi\colon N(\triangle_+^{p})\to N(P_p)^{\wedge \frac{p-1}{2}}$ in the paper is the dual of $f$ composed with Poincaré duality on both sides. **Question:** *What happens if one uses instead the splice of the chain contraction of the polygon $P_p$? , What happens if one does not apply Poincare duality on both sides?*
* **Remark:** The constant $\left(\left(\frac{p-1}{2}\right)!\right)^{n}$ comes thus from the relation between the splice power of the class of $N(P_p)$ and the class of $N(\triangle_+^{n})_{\mathrm{int}}$, seen as elements of $\mathrm{Ext}(\mathbb{F}_p,\mathbb{F}_p)$.
*  The map $\phi$ was originally constructed only for odd $p$ with general coefficients. The reason is now clear: If $p$ is even, the chain complex of the polygon $P_p$ is an extension of a rank 1 module by a rank 1 module both with trivial action. On the other hand, the chain complex of $\triangle_+^p$ is now an extension of a rank 1 module by a rank 1 module with the sign action. So, in order to compare them we need to splice two copies of the latter (one of them dualized) and $p-1$ copies of $P_p$.  
#### The $W_{st}$
* Finally, there is a map $W_{st}\to \Sigma^{(p-1)n}\Omega^{\wedge}(N(P_p)^{\wedge \frac{p-1}{2}})$ (the suspension may be incorrectly placed). The composition of all these maps is the desired map. Notice that we get something *more structured*: The Eilenberg-Zilber can be regarded as a cosimplicial chain complex and via the theorem as a semi-simplicial extension, while de  $W_+^\vee$ has also this structure and the map we build respects the structure.


### Topological extensions

There is a topological category of extensions of the point through a point:

* An n-extension is a CW-structure on the (n+1)-dimensional disc with a single (n+1)-cell.
* A map of n-extensions is a cellular map between the discs that restricts to a homeomorphism on the n+1 cells (such a map is a homotopy equivalence)

1. Taking augmented cellular chains yields a functor to the category of extensions.
2. There are two products: the join (that is sent to the tensor product of extensions) and a splice product (that is sent to the splice product of extensions). The splice product of two CW-structures A,B is obtained by taking the pushout
	$\partial B \leftarrow A\times \partial B \to A\times B$

Now, the minimal resolution is the cellular complex of the infinite splicing of a polygon with p vertices with itself. The periodic resolution is the cellular complex of the infinite splicing of the boundary of the standard (p-1)-simplex with itself. And the Milnor resolution is the cellular complex of the infinite join of the boundary of a simplex with itself.

**Question: Are our maps induced by maps of spaces?** The map between the minimal and the periodic resolution yes, because it can be described with a simplicial contraction. What about the other one? Does it matter if we can topologize all the constructions, lifting everything from chain complexes? Are the constructions of McClure--Smith, Berger--Fresse, KMM topological?

**Question: How to incorporate duality?** An algebraic extension has Poincaré duality if it is isomorphic to its dual. A topological extension has Poincaré dualiity if ... I can only place a condition if the CW-structure is regular, in which case there is a dual CW-structure, and one can ask for a cellular map between these extensions. Both the polygon and the simplex have Poincaré duality. So this upgrades fine. Duality seems to be a property of extensions, not of resolutions. *Can one incorporate that to the Eilenberg-Zilber?*

### A selling point on efficiency:

Except for the map $\phi$ when p>3, all the maps are send basis elements to basis elements or to zero (not completely sure for $\psi$). This means that there are no cancellations when computing images of their adjoints. This is important for composition: If you compose two maps without this property, there can be cancellations, which yields a less efficient algorithm (in principle).

#### What if we take duals (internal for Federico)
* $\Sigma^{-n}N(\triangle_+^n)^{\otimes p} \cong EZ(p)$ as cosimplicial chain complexes with face maps of degree 0.
* $\Sigma^{-n}N(\triangle_+^n)^{\otimes p}_{\mathrm{int}}$ is now a cosemi-simplicial chain complex with face maps of degree $-1$ (now the interior simplices are those that do not span the whole simplex).
* $\Sigma^{-n}N(\triangle^{p})^{\otimes n}$ now is not augmented and face maps degree $-1$.
* The definition of $\Omega^{\bar{\otimes}}(E)$ would use the augmentation instead of the coaugmentation, and the definition of $\Omega^{\wedge}(E)$ would forget the copy to the left (instead of including to the left).
* Finally, we need to give a map $N^{\vee}(\triangle^p)^{\otimes n}\to \Sigma^{(p-1)n} W_+(p)$. 
* It is quite annoying that we have the wrong covariance. Probably we should write on the RHS an extension instead of a resolution.
