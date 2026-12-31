# How accurately must a thermal bath conserve energy?

A bank of disordered thermal spins can supply up to two independent dephasing calls per bit of entropy. Tightening energy conservation gradually removes the second call. For an allowed mismatch 2^(−am) divided by m³ on m spins the limiting calls per spin are h + max(h−a, 0), where h is the entropy per spin. This transition occurs even though the exact spectrum is almost surely nondegenerate.

[Physical setting and result](science/model.md) · [Derivation](science/result.md) · [Related work](references/README.md)

## [Biased phase histories in a thermal bath](science/biased-histories.md)

At half-entropy energy resolution, the optimal adaptive simulation error for biased phase flips equals the largest one-sided gap between the bath and history information distributions, up to vanishing error. The [joint analysis](science/biased-histories.md) connects this model with [Quantum-Bath-Reliability](https://github.com/GoGoKo699/Quantum-Bath-Reliability).

## How to study the result

First follow a Bell pair through complete dephasing. Then ask which pairs of initial and final reservoir labels could carry its lost coherence. A single thermal label and a coherent pair of labels have different capacities.

Follow the [source guide](learning/BRIDGE.md) and the [thirty milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) identifies the authoritative pages.

## Check a finite case

Run `python3 verification/verify.py` from the repository root with NumPy installed. The test forms the history Gram matrix for one to four virtual spins and checks the inverse threshold in both regimes. See the [verification notes](verification/README.md) for the scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
