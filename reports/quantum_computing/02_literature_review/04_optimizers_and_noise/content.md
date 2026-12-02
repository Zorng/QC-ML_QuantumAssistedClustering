# QAOA Optimizers, Noise Evaluation, and Error Mitigation

This subsection examines the classical optimization loop used to tune QAOA and the effects of finite sampling and noise on its measurements. It also introduces zero-noise extrapolation as a proposed diagnostic for estimating an objective under reduced noise.

## Classical optimization in QAOA

The Quantum Approximate Optimization Algorithm (QAOA) uses a quantum circuit to generate candidate solutions and a classical optimizer to choose the circuit angles. The circuit runs at a set of angles and produces bitstrings. These bitstrings estimate the expected objective value, which the optimizer uses to choose another set of angles. After optimization, fresh measurements at the returned angles give candidate assignments for decoding [[1]](ref.md#farhi2014-qaoa).

In our clustering problem, the objective describes the cost of splitting a similarity graph into groups. We seek a lower expected graph cost. The [evaluation review](../05_evaluation_and_experimental_design/content.md) explains how Silhouette, adjusted Rand index (ARI), and runtime assess the resulting partition and the cost of producing it. These measures answer different questions from the graph objective.

## Selection and comparison of classical optimizers

Pellow-Jarman et al. compared ten optimizers on small minimum-vertex-cover problems. They reported similar performance among optimizers in exact statevector simulations and clearer differences under noise. SPSA performed well under their simulated device-noise model. The study used a different graph objective and a device-derived noise model. It motivates testing several approaches under matched conditions in our own clustering experiment [[2]](ref.md#pellowjarman2024-qaoa-optimizers-noise).

We chose three methods that use different information to decide how to update the angles. Table X summarizes their update strategies and the rationale for including each method in the QAOA comparison.

**Table X. Classical optimizers selected for QAOA and the rationale for their comparison.**

| Optimizer | How it works | Why we include it |
|---|---|---|
| **COBYLA** | Uses nearby objective values to build a simple linear model and searches within a region where that model is useful. It needs no supplied gradient [[3]](ref.md#scipy-cobyla). | Gives us an objective-only baseline and lets us see how a local model behaves when circuit measurements vary. |
| **First-order SPSA** | Perturbs all angles together in a random direction, then evaluates the objective at the positive and negative perturbations. The two values estimate a gradient for the update [[4]](ref.md#spall1992-spsa). | Tests an approach that uses two objective estimates per perturbation pair regardless of the number of angles. Any extra monitoring is counted separately. |
| **Adam** | Uses moving averages of the gradient and its elementwise square to adapt the size of each angle's update [[5]](ref.md#kingma2015-adam). | Gives us a comparison with a widely used adaptive gradient optimizer and lets us see whether the extra work of estimating its gradient helps on this task. |

For QAOA, we estimate Adam's gradient using parameter-shift rules for the circuit's Pauli rotations. The method evaluates the objective at shifted gate settings and combines the results. A single circuit angle can control several gates, so one gradient can require multiple shifted circuit evaluations [[6]](ref.md#pennylane-parameter-shift). The development adapter uses PennyLane's built-in Adam to apply the resulting gradient [[7]](ref.md#pennylane-adam-optimizer).

Within each matched comparison, the methods used the same graph objective, initial angles, and execution conditions. We compared progress against objective evaluations, circuit executions, shots, and simulation time because an Adam update, an SPSA update, and a COBYLA search step can require different amounts of work. The [implementation and results](../../04_implementation/01_optimizer_and_noise_results/content.md) report the measured comparisons.

## Finite-shot variability and quantum noise

A **shot** is one sample from the circuit. Even with ideal gates and readout, repeating a finite set of shots can give a different objective estimate. More shots reduce this sampling variation and increase the work required [[8]](ref.md#pennylane-measurements). **Gate noise** changes how the circuit evolves, while **readout error** changes the recorded measurement outcomes [[9]](ref.md#arrazola2021-noisy-circuits), [[10]](ref.md#pennylane-default-mixed). More shots can estimate the noisy outcome distribution more precisely, while gate and readout errors can still shift it away from the ideal distribution.

This distinction gives us two experimental questions. Evaluating the same angles under ideal and noisy conditions shows how noise changes the measured objective for a fixed solution. Running the optimizer again with noise active shows how noise affects the angle search itself.

## Zero-noise extrapolation for error mitigation

Zero-noise extrapolation (ZNE) aims to estimate what the objective would be in an ideal circuit. It measures the same quantity at several noise levels and extrapolates toward zero noise. One way to increase gate noise is to add operations and their inverses, preserving the circuit's ideal action while requiring it to execute more gates. The error mitigation literature explains the trade-off: extrapolation can reduce systematic error while increasing the variation of the estimate [[11]](ref.md#cai2023-quantum-error-mitigation).

We propose using ZNE after optimization, with the angles fixed. This lets us ask whether mitigation improves the objective estimate for the same circuit, at a declared shot budget. Where an ideal reference is feasible, we will compare both the raw and extrapolated estimates against it. The diagnostic produces an estimate of the objective. The decoded partition remains the output used for ML evaluation.
