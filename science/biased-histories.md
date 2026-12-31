# Matching a thermal spectrum to biased phase histories

Let m bath spins have independent gaps uniform on [1,2], with known realization, and Gibbs probabilities $`p_x=e^{-\beta E_x}/Z`$ at fixed finite positive inverse temperature. Use bits for information. Given the gaps set $`S=-\log_2 p_X`$ for a Gibbs draw, $`H=\mathbb E S`$, $`A=H/2`$ and $`\eta=2^{-A}`$. Return each port immediately after one preassigned joint unitary, with no refresh, extra memory, discards or fresh randomness. The port energy is diagonal in the phase basis. Each gate must have commutator norm at most $`\eta`$ with bath plus port energy, on the whole space. The bath need not be restored.

Target $`n=\lfloor(2H-A)/h_2(1/4)\rfloor`$ independent Z errors of probability 1/4, where $`h_2`$ is binary entropy. Write $`I=-\log_2 P(Y)`$ for the information of that binary history under its ideal probability law P. For almost every infinite gap sequence, the least worst-case final half trace distance over adaptive users is

```math
\sup_t\big[\Pr\{S+(S-A)_+\le t\}-\Pr\{I\le t\}\big]+o(1).
```

The supremum compares two fluctuating distributions. A single threshold at their shared mean need not attain it. The construction below gives a causal implementation even when the assignment of probabilities to histories is highly nonuniform.

## Testing every threshold in one experiment

Both S and I are sums of bounded independent increments with variances of order m, conditional on the gaps. For S this follows from the compact gap interval and fixed positive temperature. Hence by Berry–Esseen either law assigns $`O((1+w)/\sqrt m)`$ mass to any interval of length w. This remains true for $`U=S+(S-A)_+`$ since the slope is at least one.

Send n halves of Bell pairs and archive all outputs. The ideal state has orthogonal eigenvectors indexed by phase strings, with eigenvalues P, in the subspace where every output bit equals its retained input bit. Project onto that subspace. For initial bath label x, the squared projected norm ending at energies farther than $`m^2\eta`$ from $`E_x`$ is at most $`n^2/m^4`$. Indeed the product of gates has commutator norm at most $`n\eta`$ by telescoping. Expand on input basis strings with orthogonal reference labels. On agreement the port energy cancels, leaving just the bath energy difference.

Almost surely, eventually the Gibbs mass of ordered distinct pairs within this window is at most $`C m^6\eta`$. For deterministic radius b its expected conditional mass is at most $`C b`$. Condition on both Gibbs strings. The gap densities remain independent and uniformly bounded, and at a differing site the admissible interval has length at most 2b given the other gaps. Apply Markov's inequality at factor $`m^4`$ on the dyadic radii covering $`m^2\eta`$, including a radius immediately above it. There are only O(m) such radii since $`0\le H\le m`$. Sum the failure probabilities over m and use Borel–Cantelli. This uniform step allows the tolerance itself to depend on the sample.

At threshold t take labels with $`U_x\le t`$ and put $`s=\min(t,(t+A)/2)`$. These labels have $`p_x\ge2^{-s}`$ and each near partner has probability at least $`2^{-s}e^{-\beta m^2\eta}`$. Their projected near vectors span dimension at most

```math
2^s+C' m^6 2^{2s-A}\le C''m^6 2^t .
```

One vector suffices per ordered pair. The ideal mass on this span is at most $`\Pr(I\le t+10\log_2 m)+O(m^{-4})`$ by splitting eigenvalues at that cutoff. Test the agreement subspace orthogonal to the span. The real device passes with probability at most $`1-\Pr(U\le t)+O(m^{-2})`$. Uniform interval control removes the slack and gives the lower bound.

## Two lists from one near-resonant block

Bin bath energies at width η. Put all labels of each nonempty bin into one block of size D and mass w. Replacing the initial state within each block by the uniform state of the same weight costs $`O(\beta\eta)`$ by the Gibbs ratio, uniformly for subsequent interactive use. Let $`s_b`$ be the least surprisal in the bin. Then $`w\le D2^{-s_b}`$ and $`S=s_b+O(\eta)`$ on it. The number of bins is at most $`1+2m2^A`$.

Split the ports into halves of lengths differing by at most one. In each block fix two lists of D error strings, one list per half. For each port in the first half use the corresponding Z exponent under control of the bath label in the energy basis. For each port in the other half do the same in a Fourier basis of **that block**. All gates preserve the block and commute with port energy. Centering the block Hamiltonian at its midpoint bounds every commutator by the bin width.

For an adaptive user the result in the uniform block is exactly the law of two independent uniform list indices. The initial classical mixture gives a first index i that remains unchanged during the first half. Even if the user's state now depends on i, all remaining interactions are diagonal in the second basis. Final trace removes the off-diagonal terms there and each diagonal weight given i is $`1/D`$. There is no observation of either index. This realizes the product of the two empirical list laws.

## Allocating histories and controlling the approximation

Write $`b_m=20\log_2 m`$ and let $`\Delta`$ be the displayed supremum. Couple U and I so that except for mass $`\Delta+o(1)`$ one has $`I\le U-2b_m`$. To see this, take the supremum gap between the CDFs of $`U-2b_m`$ and I. It differs from Δ by $`o(1)`$. Call this gap e. For uniform v in (e,1) in the unit-interval construction, pair the quantile of $`U-2b_m`$ at v with that of I at $`v-e`$. The latter cannot exceed the former by the CDF inequality. Pair the leftover intervals arbitrarily. Atoms can be split. Lift this coupling to the actual bin and the two Hamming weights by sampling conditionally on the two information values.

Keep only good assignments where $`|S-H|\le m^{2/3}`$ and each half's information differs from its mean by at most $`m^{2/3}`$. The additional loss vanishes by Chebyshev. Each kept type pair has class sizes $`N_1,N_2`$ and total information I. Since each string has its indicated probability,

```math
N_1N_2\le 2^I\le 2^{2s_b-A-b_m},\qquad
N_j\le 2^{3H/4+O(m^{2/3})}.
```

These inequalities hold for every retained assignment when m is large. The typical labels have $`S>A`$. Also every bin taking part has $`s_b=H+O(m^{2/3})`$.

The coupling can split a block, while the gates require one choice. Independently for each bin at design time, draw a type pair or failure with the indicated conditional probabilities given the bin. On success draw both lists independently with replacement, uniformly within their types. Fix identity on failure. Temporarily omit failures and denote the resulting random subdistribution by Q. Its expectation is dominated by P, because P is uniform conditional on the type pair and we retained only part of the mass.

For a type pair of total size $`N_1N_2`$, let L denote its random empirical product law. The elementary collision identity gives

```math
N_1 N_2\,\mathbb E\|L\|_2^2
=\prod_{j=1}^2(1+(N_j-1)/D).
```

For that type the expected squared 1-norm of the deviation from the mean is bounded by the sum over eligible bins of $`w^2`$ times this product, by Cauchy–Schwarz and independence. This includes the random type allocation itself. The constant term sums to at most the largest eligible w. To bound it, the same ordered-pair estimate gives $`w^2\le w2^{-s_b}+Cm^6\eta`$ within a bin, exponentially small. The single-list terms sum to at most $`2^{-H/4+O(m^{2/3})}`$ each using $`w/D\le 2^{-s_b}`$ and $`\sum w\le1`$. Finally, each double-list term is at most $`2^{-A-b_m}`$ by the joint bound. Their sum is $`O(m2^{-b_m})`$ by bin count.

There are only $`O(m^2)`$ type pairs. Summing the square roots proves $`\mathbb E\|Q-\mathbb E Q\|_1=o(1)`$. Choose deterministic lists and allocations with this property. Restoring failures costs at most the missing mass $`\Delta+o(1)`$ in total variation, since the retained overlap with P is at least the mass of the mean minus the 1-norm deviation. A user cannot increase this distance by processing the same fixed histories. All random choices have now been fixed before the first port arrives.

## What the two spectra contribute

The [thermal rank test](https://github.com/GoGoKo699/Thermal-Dephasing-Resolution/blob/fce2d2268bf200667d675e7f4715e5fffdbeba56/science/result.md) counts near-energy pairs. The [history spectrum test](https://github.com/GoGoKo699/Quantum-Bath-Reliability/blob/3ca892fce304c011f7a3ff66ae286e36155f8489/science/fluctuations.md) bounds mass accessible to a rank budget. Here the initial state is mixed and the gates may depend on the call number. The proof uses neither a pure history tape nor a free clock register that stores outcomes. See also [second-order random number conversion](https://arxiv.org/abs/1303.0669) and [catalytic randomness under conservation laws](https://arxiv.org/abs/2104.00300). This argument does not require catalytic return or efficient gate synthesis.

## Reproducing the example

Run `python3 verification/check_biased_histories.py` from the repository root. The [check](../verification/check_biased_histories.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Thermal-Dephasing-Resolution/tree/fce2d2268bf200667d675e7f4715e5fffdbeba56/science) and the [second model](https://github.com/GoGoKo699/Quantum-Bath-Reliability/tree/3ca892fce304c011f7a3ff66ae286e36155f8489/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
