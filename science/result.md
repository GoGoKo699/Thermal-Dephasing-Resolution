# Counting near-resonant pairs and using them coherently

Let $`s=\min(n,(n+A)/2)`$, the inverse image of n under $`f_A`$. The [model](model.md) has bounded independent contributions to S given the gaps, each with strictly positive variance bounded away from zero for fixed β. Berry–Esseen therefore makes intervals of width $`O(\log m)`$ negligible uniformly in their location. The strong law gives $`H_m/m\to h`$. We may lose logarithmic margins on both sides.

## A test that detects a small bath

Send halves of n fresh Bell pairs and retain all references and outputs. The ideal final density is uniform on the $`2^n`$-dimensional subspace where every reference bit agrees with its output. Denote that projection by P. Extend each gate by identities and multiply to get W. Telescoping shows that its commutator with bath plus all port energies has norm at most $`n\eta_m`$. On the agreement subspace each output string has precisely the input energy. For fixed starting bath label x, the part of the projected final vector with ending label y satisfying $`|E_y-E_x|\gt m^2\eta_m`$ has squared norm at most $`n^2/m^4`$, by expanding the squared commutator on the Bell input. With exact conservation this part is zero. Thus intermediate energy borrowing cannot evade the final count.

On the low-information set $`S_x\le t=s-12\log_2 m`$ the projected near-energy vectors span a space of dimension at most the number of eligible ordered pairs (x,y), one vector for each starting mixture component and ending bath coordinate. The diagonal contributes at most $`2^t`$. For nonzero tolerance take the near window to be $`m^2\eta_m`$ as above. Two independent Gibbs draws X,Y for the same gaps obey

```math
 \mathbb E_g\Pr_{X,Y}\{X\ne Y,\ |E_X-E_Y|\le b\}\le C_\beta b.
```

Indeed condition on both strings. The gaps remain conditionally independent, each with a density uniformly bounded because the four local bit-pair likelihoods are positive continuous functions on [1,2]. At a coordinate of disagreement, condition on every other gap. The remaining admissible interval has length at most 2b. Markov's inequality and summability now bound the conditional pair probability almost surely by $`C_\beta m^2 b`$ eventually, for a prescribed b sequence.

If $`\eta_m\le m^{-3}`$, each eligible partner has probability at least $`2^{-t}e^{-\beta/m}`$. Thus the off-diagonal count is at most $`C m^4\eta_m 2^{2t}`$. For exact conservation distinct strings almost surely have distinct energies, hence there are no other pairs.

Both counts are $`o(2^n)`$ since $`s\le n`$ and $`2s-A\le n`$. Test membership in P orthogonal to this span. Ideal acceptance tends to one. Actual acceptance is at most the Gibbs mass above t plus the negligible far-window probability. This gives the lower bound, with the logarithmic margin removed as above.

## A matching simulator with no fresh random seed

Retain the labels with $`S_x\ge u=s+12\log_2 m`$. We charge every excluded label as a failure, using identity gates there. For positive tolerance split the retained labels into bins of width η in energy. Within each bin partition the labels by binary expansion of the bin cardinality into blocks of distinct power-of-two sizes. There are at most $`(m+1)(2m/\eta_m+1)`$ blocks. At zero tolerance use singleton blocks. All gates below preserve each block and are controlled by the unchanged port bit. Their commutator norms are bounded by the bin width, by centering its Hamiltonian at the midpoint and applying the triangle inequality.

Replace the state in each block by the uniform state of the same mass. The Gibbs weight ratio within a bin is at most $`e^{\beta\eta_m}`$, so the change costs $`O(\beta\eta_m)`$ in half trace distance for fixed β, including after adaptive use. Write D for a block size and w for its Gibbs mass. Then $`w\le D2^{-u}`$.

A block of size $`D=2^r`$ supplies the first $`k=\min(n,2r)`$ dephasings exactly. Regard the block as r virtual qubits and apply, controlled by each arriving port bit, the next member of the list of r single-site X operators followed by r single-site Z operators. Different k-bit histories generate orthogonal Pauli words in normalized trace. For the remaining n−k positions fix a binary string attached to the block and apply the corresponding single-qubit phase flips to those ports.

This realizes a classical distribution of phase strings with uniform first k bits and fixed suffix. To check this for a coherent tester, expand the tester's interleaved isometries on computational histories on both sides of its density matrix. Tracing out the uniform block kills precisely the terms with unequal prefixes. Equal prefixes have identical bath words and retain just the prescribed suffix sign. Uniform independent phase flips on the prefix act by the very same coefficients. This comparison does not require observing any history or revealing the block.

## Balancing the suffixes

Choose suffixes independently and uniformly **at design time**. The expected subdistribution is the retained mass times the uniform law. Independent centered terms give expected squared Euclidean error at most $`\sum_{k\lt n}w^2 2^{-k}`$. By Cauchy–Schwarz a fixed choice exists with total variation error at most

```math
 \frac12\sqrt{2^n\sum_{k\lt n}w^2/D^2}.
```

For any block $`w^2/D^2\le w2^{-u}`$. Summing gives a bound of $`2^{-u}`$. For positive tolerance the block count gives the alternative bound $`O(m^2 2^{A-2u})`$. The smaller suffices since either s equals n or 2s equals n+A. The classical distribution error therefore vanishes. The user cannot amplify this error because the conditional process for a fixed phase string is the same in both experiments. The discarded mass and the initial uniformization error complete the upper bound.

No microscopic level-spacing law was assumed. The lower bound controls the weighted number of close pairs. The upper bound needs only the number of bins. At exact conservation the second use of the same thermal degrees of freedom disappears. At polynomially small mismatch, almost all the doubling available from a perfectly uniform reservoir survives.


[Assumptions and claim](model.md) · [Finite tests](../verification/README.md) · [Sources](../references/README.md)
