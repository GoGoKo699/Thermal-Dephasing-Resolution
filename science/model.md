# How accurately must a thermal bath conserve energy?

## A gate-by-gate energy constraint

The bath consists of m independent spins with known gaps drawn independently and uniformly from [1,2]. It starts in the Gibbs state at fixed inverse temperature $`0\lt\beta\lt\infty`$. Its computational strings x have energies $`E_x=\sum_j g_j x_j`$ and probabilities $`p_x=e^{-\beta E_x}/Z`$. We take almost every infinite realization of the gaps and the first m spins of that realization.

An external user supplies one qubit at a time and gets it back immediately. The desired process completely dephases each qubit in its energy basis independently. The qubit Hamiltonian is fixed and diagonal with bounded gap. The user may keep arbitrary references and perform adaptive quantum operations. The device applies one preassigned unitary per call to the port and bath. It has no other memory, fresh randomness, discards or resets. A fixed schedule is allowed and synthesis cost is unrestricted. On each call impose

```math
 \Vert[H_{\rm bath}+H_{\rm port},U_j]\Vert_{\rm op}\le\eta_m\le m^{-3}.
```

This norm tests the unitary on all inputs. Merely bounding the change in mean bath energy on a thermal input would be weaker. Let $`e_m(n)`$ denote the infimum of worst final half trace distance from the ideal n-call process, comparing user-accessible systems only. The bath need not be returned.

## Result including fluctuations

Write $`A=-\log_2\eta_m`$ (infinity for exact conservation), $`S=-\log_2 p_X`$ for a Gibbs draw and $`f_A(s)=s+(s-A)_+`$. For any prescribed tolerance sequence and n of order at most m, almost surely in the gaps,

```math
 e_m(n)=\Pr_X\{f_A(S)\lt n\}+o(1).
```

Consequently for A/m tending to a, the threshold in n/m is $`h+(h-a)_+`$, where h is the uniform gap average of the binary entropy of $`(1+e^{\beta g})^{-1}`$. Strictly below it the error vanishes, strictly above it tends to one. Under exact conservation the threshold is h.

For a finite bank center at $`H_m=\mathbb E_X S`$ and let $`V_m=\mathrm{Var}_X(S)`$. The probability in the formula equals

```math
 \Phi\left(\frac{\min(n,(n+A)/2)-H_m}{\sqrt{V_m}}\right)+o(1),
```

with Φ the standard normal CDF. This accounts for the crossover even when A differs from the sample entropy by only order square root of m. At finite temperature the information variance is linear in m. We do not extrapolate the Gaussian statement to infinite temperature.

[Proof and interpretation](result.md) · [Sources](../references/README.md)
