# Open questions

> **Frozen on 5 December 2026** (tag `notes-2026-12-05`, commit `a7c7688`). The live version, reviewed against the paper, is the Claude artifact https://claude.ai/artifact/J5gZXeZ1u9MuTJEcGRdxxK; edit that, not this file.

Each is meant to be explored separately.
Questions 1 to 5 have been explored, in `aug_vs_non_aug.md`, `degeneracies.md`, `coefficients.md`, `even_prime.md` and `suspension.md`; the status is recorded under each.

1. **Augmented first, then restrict.** If the construction works for the augmented predual, giving $W\to\Nat_a(p)$, should the paper be built in the augmented setting and the ordinary map $\widehat W\to\Nat(p)$ obtained by restriction along $j\colon\simplex\to\simplex_a$? Points to settle: how $\Nat_a(p)$ and $\Nat(p)$ are related through the short exact sequence `eq:augmented-ordinary-chains` (§2.1), why the augmented map lands in $W^\vee$ while the ordinary one needs $\Sigma^dW^\vee\subset\widehat W^\vee$, and whether the old connected stable diagonal $\Sigma^{\bullet(r-1)}\Wdualaug{r}\ot\chains(X)_\bullet\to\chains(X)^{\ot r}$ is exactly $W\to\Nat_a(p)$ read with the level shift $n(r-1)$ (unchecked).
	*Status* (`aug_vs_non_aug.md`): the ordinary predual is a subcomplex of the augmented one, via $\iota\colon\susp^{-d}\Nat^{\mathrm c}(p)\to\Nat_a^{\mathrm c}(p)$, and $\widehat W\to\Nat(p)$ is $-1$ times block translation, the quotient $\widehat W\to W$, the augmented map $W\to\Nat_a(p)$ and restriction.
	In $D(G)$ restriction is $d$-periodicity, which accounts for the $\susp^d$ and for $\widehat W$.
	The old connected diagonal corresponds to $\widehat W\to\Nat(p)$, not to $W\to\Nat_a(p)$.
	Open: the signs in the proposition, the expected value $[\iota]=\pm(m!)^{-1}y^m$ (the list "To check" there), and the decision whether to build the paper in the augmented setting.
2. **Degeneracies.** Is either construction, old or new, compatible with degeneracies, so that it descends to normalized cochains of simplicial sets? Neither paper proves it; for the new one this means extending $\simplex_{\mathrm{inj}}$ to $\simplex$ (Dold–Kan normalizations, §2.2.3).
	*Status* (`degeneracies.md`, scripts in `degeneracies/`): for the new construction the descent reduces to a local identity (L) for $\xi_1$, which is proved for $p=3,5$ and every choice of representatives.
	For $p\ge7$ the answer depends on the representatives: for $p=7$, (L) and the descent itself fail for 1024 of the 9216 admissible choices.
	For every odd $p$, (L) is proved, with every term vanishing, when each representative has the vertex $1$ at the start of one of its longest runs (for example the lexicographically minimal representatives); this gives the descent and the surjection-like form of the formulas.
	The paper would need this condition added to `eq:representatives`.
	A Dold–Kan retraction gives a fallback, without explicit formulas, for other choices.
	The old construction is not checked separately.
3. **Coefficients.** Does the construction work over $\Z[1/m!]$, or integrally after the rescaling $\phi^{\circ r}$? This requires the recursion lemma over $\Z[G]$ and a replacement for the Ext argument fixing the terminal scalar of $\phi$.
	*Status* (`coefficients.md`, scripts in `coefficients/`): the recursion lemma and every ingredient except $\phi$ work over any commutative ring.
	The recursive $\phi$ is integral, but $\phi(z)=\lambda Ne_{d-1}$ with $\lambda\in\Z$, $\lambda\equiv(m!)^{-1}\pmod p$, depending on the representatives; so `st:inverse-factorial-comparison` holds only mod $p$ and the weights $(m!)^j$ fail over $\Z[1/m!]$ and $\Z$; for $p\equiv1\pmod4$ no map with initial component $1$ has integral weights.
	The Frobenius transpose $\psi$ of $\gamma$ (adjoint for the trace pairings on $A_{\langle p\rangle}$ and $W_{\langle d\rangle}$) is integral, equivariant and choice-free, with initial component $m!$ and terminal component $1$ (no Ext argument); with weights $(m!)^j$ it gives Theorem 15 over every commutative ring, and mod $p$ it gives $m!$ times operations equivariantly homotopic to the current ones.
	The old $\Phi$ is $(m!)^{-1}\psi$ up to a reflection and units.
	Open: whether to replace $\phi$ by $\psi$ in the paper; the integral image of $e_0$.
4. **The even prime.** Write an appendix for $p=2$, presumably starting from $W_{\langle 1\rangle}$, and compare with fast Sq as in old §8.3.
	*Status* (`even_prime.md`, script in `even_prime/`): over $\mathbb F_2$ the construction goes through with $W_{\langle1\rangle}$, which equals $A_{\langle2\rangle}$, so $\gamma$ and $\phi$ are identities; the representative $F=\{1\}$ is forced, and $\xi_1$, $c_r$ have closed formulas with at most one term.
	$\widehat W\to\Nat(2)$ sends $e_i$, $i\ge0$, to the surjection element $(\rho,1,\rho,\dots)$ of length $i+2$ (Steenrod's cup-$i$ with factors exchanged) and $e_i$, $i<0$, to $0$; the operations descend to normalized cochains.
	The Frobenius columns are the data $U^0\sqcup U^1$ of `medina2023fast_sq`, and $c_r$ is their parity rule.
	Checked for $n\le7$. Open: the indexing of $U^0,U^1$ against the paper, the integral signs (question 3), and whether to write the body for all primes with $m=\lfloor d/2\rfloor$.
5. **Suspension.** How does $\widehat W\to\Nat(p)$ interact with the suspension of semisimplicial sets, and with the block translation $\widehat W\cong\susp^{-d}\widehat W$? Determine the constant and the twist, the old $c$ and $\rho$.
	*Status* (`suspension.md`, scripts in `suspension/`): in Frobenius coordinates the left and right cones insert $\varnothing$ as first or last column; through $c_r$ this is the shift by one block, with twist $\rho^{-1}$ on the left only.
	Result: $S_R\mu(e_{q+d})=\pm m!\,\rho^m\mu(e_q)$ and $S_L\mu(e_{q+d})=\pm m!\,\rho^{-m}\mu(e_q)$ for every choice of representatives, with $\mu$ the dual of Theorem 15.
	The constant $m!$ and the ratio $\rho$ between left and right are invariant; the common twist is removed by a chain automorphism of $\widehat W$, giving old Theorem 4.7 with $c=m!$.
	By-product: $\mu(e_q)=0$ for $q<0$ (a support lemma for the top block of $c_r$), so Theorem 15 factors through $W$.
	Open: the global signs.
6. **Material from old §8.** Should the paper include:
	- Kan spectra (old §8.4)?
	- the map from the Milgram resolution (old §8.2)?
	- the homotopy-retraction viewpoint on $\phi$ (old §8.1), now largely realized by $h_W$?
	- the comparison with the May–Steenrod structure of `medina2021may_st` (old §8.5), which must be redone for the new $\phi$?
	- timings of the implementation (old §8.6), related to the `fastop` part of the title?