# QAOA optimizer and noise experiments

## Five-method WDBC benchmark

The benchmark compared K-Means, spectral clustering, and QAOA with COBYLA, SPSA, and Adam on eight disjoint subsets of eight WDBC observations. For clustering, we fitted a z-score scaler and two-component PCA within each subset using features alone. All methods received the same ordered observations and PCA coordinates. The classical methods ran once per subset. Each QAOA optimizer ran twice per subset with matched seed pairs, using eight assignment qubits, depth $p=1$, balance weight 1, initial angles $(0.2,0.2)$, and a full radial basis function graph with median-distance bandwidth. Training used ideal finite-shot simulation with 256 shots per cost evaluation and a cap of 400 evaluations, or 102,400 training shots. Each attempt used another 1,024 shots at the returned angles to select its final assignment [[1]](ref.md#qcluster-lab-five-method-benchmark).

![Median Silhouette, adjusted Rand index, and time to partition for the five clustering methods](04_figures/wdbc_five_method_benchmark.png)

**Figure X.** Median Silhouette, adjusted Rand index, and end-to-end runtime across eight matched WDBC subsets. All 64 attempts produced valid partitions, with eight attempts per classical method and 16 per QAOA optimizer [[1]](ref.md#qcluster-lab-five-method-benchmark).

Silhouette used the common original 30-feature space, scaled using a separate z-score fit on all 569 WDBC observations without diagnoses. Diagnoses were used only to compute external adjusted Rand index (ARI). Scores and time to partition were summarized first within each subset and then across matched subsets. Runtime covers preprocessing through the returned partition and describes the recorded classical and simulated quantum executions [[1]](ref.md#qcluster-lab-five-method-benchmark).

K-Means had the highest median Silhouette and ARI and the shortest median runtime. The three QAOA variants had the same median clustering scores. COBYLA had the shortest median runtime among the QAOA runs. These comparisons describe the sampled subsets and the recorded simulation settings [[1]](ref.md#qcluster-lab-five-method-benchmark).

## Optimizer training effort in the five-method benchmark

The comparison uses the same QAOA runs as the benchmark, with 16 valid attempts per optimizer. Each charged objective evaluation used one simulator circuit and 256 training shots. The medians were 43 evaluations and 11,008 shots for COBYLA, 400 evaluations and 102,400 shots for SPSA, and 366 evaluations and 93,696 shots for Adam. The 1,024 shots used to select each final assignment were counted separately [[1]](ref.md#qcluster-lab-five-method-benchmark).

![Median training cost evaluations and simulated training shots for COBYLA, SPSA, and Adam](04_figures/wdbc_optimizer_training_work.png)

**Figure X.** Median training evaluations and shots across 16 attempts per optimizer in the matched eight-subset benchmark [[1]](ref.md#qcluster-lab-five-method-benchmark).

COBYLA returned successfully in all 16 attempts after 37–49 evaluations. After one initial evaluation, SPSA used two perturbation checks and one monitoring check per update, completing 133 updates for $1 + 133 \times 3 = 400$ evaluations. After its initial evaluation, Adam used two shifted evaluations for each of the 28 pair-interaction gates and eight mixer gates, plus one monitoring evaluation per update. It completed five updates for $1 + 5 \times 73 = 366$ evaluations. The 34 remaining evaluations were insufficient for another complete update. The shared budget capped the work per run, and the resource records show how much each adapter used [[1]](ref.md#qcluster-lab-five-method-benchmark).

## Frozen-angle finite-shot and noise comparison

We first used a four-qubit synthetic fixture and then replayed the eight-qubit WDBC circuit from subset seed 4801, repeat 1. Its frozen angles came from finite-shot COBYLA in the earlier two-subset optimizer study. We held the inputs, graph, objective, depth, and angles fixed. The ideal, gate-only, and readout-only conditions each used three paired measurement seeds with 1,024 shots per attempt. Gate noise used synthetic Pauli channels. Readout noise used the directional probabilities from the IBM Quantum calibration snapshot reproduced in Appendix A. Zero-noise tests agreed with the ideal probabilities to absolute tolerance $10^{-10}$ [[2]](ref.md#qcluster-lab-noise-measurement-replay).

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

![Eight measured bitstrings across the ideal, gate-only, and readout-only conditions in WDBC batch 4901](04_figures/wdbc_final_measurement_counts.png)

**Figure X.** Final measurements in WDBC batch 4901, with 1,024 shots per condition. Each panel shows the same eight outcomes out of 256 possibilities. The first six are the most frequent outcomes pooled across conditions after setting aside the two bitstrings for the selected split. The two rightmost bars, `00110100` and `11001011`, encode the same five-to-three grouping with the cluster labels swapped [[2]](ref.md#qcluster-lab-noise-measurement-replay).

For measurement seed 4901, the selected grouping appeared in 7 ideal shots, 6 gate-noise shots, and 4 readout-noise shots. The decoder chose the valid sampled grouping with the lowest graph cost. All nine WDBC attempts selected the same grouping, with a cost of 6.811. Counts varied across measurement seeds [[2]](ref.md#qcluster-lab-noise-measurement-replay).

All 18 attempts in the frozen-angle study produced valid partitions. The study ran nine attempts on the four-qubit fixture and nine on WDBC, using three measurement seeds for each of the ideal, gate-only, and readout-only conditions. Each attempt used one final circuit execution and 1,024 simulated shots. The final-sampling timer covers probability calculation, any readout transformation, sampling, and decoding. Silhouette and ARI were outside the scope of this experiment.

These timings describe classical simulation. The results show the behavior of one frozen WDBC instance and a synthetic fixture; they do not describe optimization under noise.

## Zero-noise extrapolation follow-up

A later simulator study held the circuit angles fixed and compared a linear zero-noise extrapolation estimate with an unmitigated estimate under the same total shot budget. It used synthetic gate noise, disabled readout noise, and tested a four-qubit fixture and an eight-sample WDBC replay. Across 30 paired batches per instance, the extrapolated mean was closer to the exact ideal expectation in both cases, but its variance and root-mean-square error were higher. This is a diagnostic of expected cost, not evidence of better cluster assignments.
