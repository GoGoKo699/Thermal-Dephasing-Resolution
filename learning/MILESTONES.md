# How accurately must a thermal bath conserve energy?

The first 13 steps build the model. Before moving to the proof, answer the question in step 13. **How can labels carry coherence?** The remaining 17 steps work through the argument and its physical implications.

## Background

Start with the [source guide](BRIDGE.md) and [model](../science/model.md).

1. **What stores randomness?** Write a bath microstate as a binary string.
2. **What is its energy?** Sum the occupied gaps.
3. **How is it sampled?** Normalize the Gibbs weights.
4. **Why is the spectrum simple?** Condition on a single gap of disagreement.
5. **What is a dephasing call?** Erase the off-diagonal blocks in the port basis.
6. **How can a user test memory?** Keep reference halves between contacts.
7. **Which operations cost energy?** Take the operator norm of the gate commutator.
8. **What is allowed to vary?** Separate a programmed time dependence from new randomness.
9. **What is self-information?** Take the negative binary log of a microstate weight.
10. **Where does its variance arise?** Add independent thermal fluctuations at fixed gaps.
11. **How sharp is a threshold?** Compare a logarithmic margin with the thermal standard deviation.
12. **Which resource is counted?** Distinguish dimension from entropy and energy tolerance.
13. **How can labels carry coherence?** Compare a classical mixture with pairs of bath coordinates.

## From the model to the result

Use the [proof](../science/result.md) and [finite examples](../verification/README.md).

14. **What does a Bell test reveal?** Identify the uniform agreement subspace.
15. **How much can energy drift?** Telescope all gate commutators.
16. **Why project onto equality?** Cancel the input and output port energies.
17. **Which far transitions matter?** Use a norm bound on the final leakage.
18. **Where does the rank bound come from?** Count projected vectors indexed by ordered pairs.
19. **Why weight the level count?** Draw two strings at the same disorder.
20. **What remains random after conditioning?** Check the bounded one-gap density.
21. **How does probability bound cardinality?** Use nearly equal Gibbs weights in a close pair.
22. **Which direction reveals failure?** Test the agreement subspace outside the small span.
23. **How does the simulator group labels?** Partition a thin energy interval by powers of two.
24. **What can a uniform block do?** Encode histories into orthogonal Pauli operators.
25. **What if the user interferes histories?** Match the coefficients after tracing the block.
26. **Where do remaining signs come from?** Fix a suffix for each block before the run.
27. **How are the signs balanced?** Bound a sum of independent centered squared errors.
28. **Which bound wins?** Compare the largest probability with the number of bins.
29. **What sets the transition?** Invert the piecewise linear entropy law.
30. **Where does the extra capacity go?** Relate the crossover to the typical level spacing.

## Applying the final milestone to [biased phase histories in a thermal bath](../science/biased-histories.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) (Cambridge, 2018) for entropy, relative entropy and the cost of compressing a distribution. Count ordered near-energy pairs at a variable threshold. Check why the bath’s realized entropy must enter the tolerance. Compare your calculation with the [finite check](../verification/check_biased_histories.py).
