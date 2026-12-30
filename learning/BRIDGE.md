# From the source to the experiment

[Goold et al., *The role of quantum information in thermodynamics*, v3](https://arxiv.org/abs/1505.07835v3), sections II and III.A.2, gives the Gibbs-state and energy-conservation framework.

First follow a Bell pair through complete dephasing. Then ask which pairs of initial and final reservoir labels could carry its lost coherence. A single thermal label and a coherent pair of labels have different capacities.

## Work through the argument

Begin with the [model](../science/model.md) and the background part of the [map](MILESTONES.md). Compare a classical mixture with pairs of bath coordinates. In the [derivation](../science/result.md), use a norm bound on the final leakage. Then reproduce the [small case](../verification/README.md).

A bank of disordered thermal spins can supply up to two independent dephasing calls per bit of entropy. Tightening energy conservation gradually removes the second call. For an allowed mismatch 2^(−am) divided by m³ on m spins the limiting calls per spin are h + max(h−a, 0), where h is the entropy per spin. This transition occurs even though the exact spectrum is almost surely nondegenerate.
