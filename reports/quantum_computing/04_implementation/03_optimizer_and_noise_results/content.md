# QAOA optimizer and noise experiments

## Initial end-to-end benchmark

The baseline study compared K-Means, spectral clustering, and QAOA on eight matched subsets of 12 WDBC observations. All methods used two principal components per subset; the QAOA runs used two layers, balance weight 1, exact COBYLA training with a 100-evaluation cap, and 2,048 final shots per subset. All three methods produced eight valid partitions each. QAOA's selected assignments matched its exactly enumerated two-group optimum across the eight subsets. QAOA used 808 simulator circuit executions and a median 1.895 s from preprocessing to partition.

## Matched optimizer comparison

We used two eight-observation WDBC subsets, selected without diagnoses with subset seeds 4801 and 4802. The two runs per subset used distinct optimizer and simulator seed pairs, paired across methods and training conditions. A separate subset with seed 48 was reserved for development. Each comparison held the selected IDs, two principal components, full radial basis function (RBF) graph, median distance bandwidth, balance weight 1, depth $p=1$, and initial angles $(0.2,0.2)$ fixed. Every attempt received 1,024 fresh final shots under the same two-group decoder.

Both training conditions capped objective evaluations at 400. Exact training used zero shots. Ideal finite-shot training used 256 shots per evaluation with a cap of 102,400 training shots. The optimizer adapters had no automatic restarts or calibration calls. Their accounting includes initial and per-update monitoring, SPSA probes, and every shifted evaluation for Adam. Each evaluation in this comparison executed one simulator circuit. Final sampling and exact enumeration of the matching two-group optimum were accounted for separately.

**Table X. Matched optimizer results. Each row summarizes four valid attempts. Brackets give the observed range of exact expectations at the returned angles. All resource columns are training medians.**

| Training | Optimizer | Exact expectation, median [min, max] | Evaluations / circuits | Shots | Optimizer seconds |
|---|---|---:|---:|---:|---:|
| Exact | COBYLA | 9.039 [8.884, 9.195] | 101 / 101 | 0 | 0.333 |
| Exact | SPSA | 9.068 [8.886, 9.199] | 400 / 400 | 0 | 0.976 |
| Exact | Adam | 10.035 [9.897, 10.172] | 366 / 366 | 0 | 0.867 |
| Ideal finite shot | COBYLA | 9.240 [8.940, 9.915] | 40 / 40 | 10,240 | 0.137 |
| Ideal finite shot | SPSA | 9.046 [8.889, 9.200] | 400 / 400 | 102,400 | 0.991 |
| Ideal finite shot | Adam | 10.031 [9.893, 10.168] | 366 / 366 | 93,696 | 0.879 |

All 24 optimizer attempts were valid, with zero invalid and zero failed. SciPy reported convergence for COBYLA before the cap, leaving a median of 299 evaluations unused in exact training and 360 unused in finite-shot training. SPSA used its budget and completed 133 updates per attempt. Adam completed five updates, leaving 34 evaluations per run. The remaining budget could not cover another 73-evaluation Adam update.

![Optimizer progress against evaluations, circuit executions, simulated shots, and elapsed optimizer time in the ideal finite-shot study](04_figures/convergence_ideal_finite_shot.png)

**Figure X.** The optimizer traces show objective estimates at search or monitoring points and cumulative resources. Time covers the classical simulator and optimizer adapter. Preprocessing, final sampling, metrics, and enumeration are outside that timing boundary.

The exact expectation in the table averages all possible outcomes at the returned angles. The selected assignment uses the lowest-cost valid bitstring from the final shot batch. The selected assignment matched the exactly enumerated two-group optimum on every attempt. The six groups also shared median Silhouette 0.255 and median adjusted Rand index (ARI) 0.500. Silhouette used the common scaled original features and ARI used diagnoses only after clustering. The differences in expectations and training resources therefore did not translate into differences in these reported partition scores. The two subsets and fixed settings support a descriptive comparison.

## Frozen-angle finite-shot and noise comparison

We first used a four-qubit synthetic fixture and then replayed the eight-qubit WDBC circuit from seed 4801, repeat 1, with the angles returned by finite-shot COBYLA. We held the inputs, graph, objective, depth, and angles fixed. In each case, the ideal, gate-only, and readout-only conditions used three paired measurement seeds with 1,024 shots per attempt. Gate noise used the synthetic Pauli channels. Readout noise used the directional probabilities from the IBM Quantum calibration snapshot reproduced in Appendix A. Zero-noise tests agreed with the ideal probabilities to absolute tolerance $10^{-10}$.

**Table X. Frozen-angle cost and sampling variation. The sampled column gives the mean and sample standard deviation (SD) across three batches.**

| Circuit | Condition | Exact expectation | Shift from exact ideal | Sampled mean ± SD | Median final-sampling seconds |
|---|---|---:|---:|---:|---:|
| Four-qubit fixture | Ideal | 3.25518 | 0.00000 | 3.27106 ± 0.01510 | 0.0035 |
| Four-qubit fixture | Gate only | 3.23804 | −0.01715 | 3.25500 ± 0.02034 | 0.0109 |
| Four-qubit fixture | Readout only | 3.25184 | −0.00335 | 3.26700 ± 0.01578 | 0.0021 |
| Eight-qubit WDBC | Ideal | 9.91492 | 0.00000 | 9.93263 ± 0.03078 | 0.0045 |
| Eight-qubit WDBC | Gate only | 9.90424 | −0.01068 | 9.91438 ± 0.03574 | 0.9449 |
| Eight-qubit WDBC | Readout only | 9.91412 | −0.00079 | 9.92816 ± 0.03935 | 0.0045 |

Figure X compares the three conditions for the frozen WDBC circuit. Each exact expectation is the cost averaged over all possible outcomes, weighted by their probabilities; each sampled point is the average cost from one 1,024-shot batch. The spread of the batches shows that finite-shot estimates vary even under ideal conditions. Both modeled noise conditions shift the exact expectation slightly below the ideal reference, and each shift is smaller than the observed between-batch SD for that condition. This describes a change in the modeled cost distribution, not an improvement in clustering.

![Exact probability expectations and the three sampled means per condition for the frozen eight-qubit WDBC circuit](04_figures/wdbc_expectations.png)

**Figure X.** Frozen-angle WDBC cost under ideal, gate-noise and readout-noise conditions. Diamonds show exact expectations, blue dots show individual shot-batch means, and the dashed line marks the exact ideal reference.

All 18 noise attempts were valid, with zero invalid and zero failed. Each counted one final circuit execution and 1,024 simulated shots. It reused the same probability vector for the exact expectation and shot draws. The final-sampling timer covers the probability calculation, any readout transformation, sampling, and decoding. Silhouette and ARI were outside the scope of this experiment.

These timings describe classical simulation. The results show the behavior of one frozen WDBC instance and a synthetic fixture; they do not describe optimization under noise.

## Zero-noise extrapolation follow-up

A later simulator study held the circuit angles fixed and compared a linear zero-noise extrapolation estimate with an unmitigated estimate under the same total shot budget. It used synthetic gate noise, disabled readout noise, and tested a four-qubit fixture and an eight-sample WDBC replay. Across 30 paired batches per instance, the extrapolated mean was closer to the exact ideal expectation in both cases, but its variance and root-mean-square error were higher. This is a diagnostic of expected cost, not evidence of better cluster assignments.
