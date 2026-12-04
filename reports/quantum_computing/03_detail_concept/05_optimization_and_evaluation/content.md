The QAOA experiments examine optimizer and noise behavior, while pipeline evaluation compares the partitions returned by all clustering branches. Algorithmic background appears in the [optimizer and noise review](../../02_literature_review/04_optimizers_and_noise/content.md).

### QAOA optimization and noise experiments

Table X records the choices and work accounting used in the matched QAOA study.

**Table X. Optimizer settings and charged work in the matched study.**

| Optimizer | Study settings | Charged work |
| --- | --- | --- |
| COBYLA [[1]](ref.md#scipy-cobyla) | Initial trust-region radius 0.5, tolerance $10^{-6}$, at most 400 objective calls | Every objective call; the adapter returns the best evaluated angles |
| First-order SPSA [[2]](ref.md#spall1992-spsa) | Initial gains $a=c=0.1$, offset $A=5$, decay exponents 0.602 and 0.101 | One perturbation pair and one monitoring evaluation per update, after initialization |
| Adam [[3]](ref.md#kingma2015-adam) | Learning rate 0.05, moment decay rates 0.9 and 0.999, stabilizer $10^{-8}$ | All shifted-gate evaluations and one monitoring call per update, after initialization [[4]](ref.md#schuld2019-analytic-gradients) |

The methods share the declared graph, initial angles and execution condition within each comparison. Objective evaluations, circuit executions, shots and runtime are recorded because an update does not have the same cost for each optimizer. The expectation optimized during training is distinguished from the cost and validity of the final sampled assignment.

#### Simulation and noise conditions

The studies distinguish ideal exact expectations, ideal finite-shot estimates and noisy simulation. The gate-noise experiment uses specified synthetic channels after executed gates; the separate readout model uses directional probabilities from a teacher-provided calibration screenshot whose timestamp is unavailable. These are simulation conditions, not measurements from quantum hardware. The [implementation results](../../04_implementation/03_optimizer_and_noise_results/content.md) provide the actual settings and outcomes.

The zero-noise extrapolation diagnostic fixes the circuit angles and disables readout noise. After decomposition to executed gates, it folds gates at scale factors 1, 3 and 5, then uses a linear fit to estimate the zero-noise intercept. Its total shot budget is compared with an unmitigated estimate using the same total budget. The result is an expected-cost diagnostic, not a new partition or evidence of improved clustering.

### Pipeline evaluation

K-Means, spectral clustering and QAOA are compared on the same ordered samples. Each partition must have the required nonempty groups before headline scoring. Silhouette uses a common scaled original-feature space; adjusted Rand index compares assignments with diagnoses only after clustering [[5]](ref.md#scikit-learn-clustering-evaluation). Invalid or unavailable scores retain a reason. PCA retained variance and subspace checks assess representation agreement; they do not replace evaluation of the final clusters.

Runtime and resource records use declared boundaries for preprocessing and PCA, solver execution, and evaluation. When a fitted representation is reused, its fitting cost is reported separately so it is not counted repeatedly within a shared run; comparisons state whether that cost is included for each method. These records describe computational work separately from partition quality.
