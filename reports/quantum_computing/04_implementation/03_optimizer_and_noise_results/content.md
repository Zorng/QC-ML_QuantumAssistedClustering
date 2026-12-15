# QAOA optimizer and noise experiments

## Comparison of five clustering methods

We ran K-Means, spectral clustering, QAOA with COBYLA, QAOA with SPSA, and QAOA with Adam on the same WDBC subsets. For both z-score and centered-range scaling, we tested the scaled 30 features, two-component classical PCA, and two-component quantum-assisted PCA. Each representation was fitted on all 569 WDBC observations using features alone. For each representation and scaling, the methods used the same ordered subsets of 8, 12, and 16 samples drawn with seeds 7, 42, and 101. K-Means used a fixed solver seed of 42. The 270 no-noise runs and 162 eight-sample noise replays all completed with valid partitions.

Spectral clustering and QAOA used the same full radial basis function graph within each matched case, with bandwidth set to the median pairwise distance. QAOA used one assignment qubit per sample, depth $p=1$, balance weight 1, and initial angles $(0.2, 0.2)$. Each training evaluation used 256 simulated shots, with a cap of 400 evaluations per run. The decoder selected the valid grouping with the lowest graph cost among the outcomes measured in 1,024 fresh final shots. Appendix B gives the per-run table and the CSV with training evaluation and shot counts.

Silhouette used a common z-score fit in the original 30-feature space. The adjusted Rand index (ARI) used reference diagnoses after clustering. The eight-sample subset drawn with seed 7 contained eight benign cases, so its ARI was unavailable under the evaluation protocol. The median ARI at eight samples therefore uses 12 of the 18 runs per method. All other medians use 18 runs per method and size, covering three subset draws under six preprocessing configurations. Time to partition covers preprocessing through the returned grouping, including angle training for QAOA.

**Table X. Median clustering scores and time to partition for the no-noise runs.**

| Samples | Method | Silhouette | ARI | Time to partition (ms) |
|---:|---|---:|---:|---:|
| 8 | K-Means | 0.445 | 0.731 | 15.41 |
| 8 | Spectral clustering | 0.247 | 1.000 | 15.02 |
| 8 | QAOA with COBYLA | 0.229 | 0.505 | 258.38 |
| 8 | QAOA with SPSA | 0.229 | 0.505 | 1,550.10 |
| 8 | QAOA with Adam | 0.229 | 0.505 | 1,468.56 |
| 12 | K-Means | 0.466 | 0.774 | 12.32 |
| 12 | Spectral clustering | 0.310 | 0.641 | 14.15 |
| 12 | QAOA with COBYLA | 0.201 | 0.387 | 316.68 |
| 12 | QAOA with SPSA | 0.201 | 0.387 | 2,057.86 |
| 12 | QAOA with Adam | 0.208 | 0.387 | 1,594.14 |
| 16 | K-Means | 0.340 | 0.746 | 11.05 |
| 16 | Spectral clustering | 0.246 | 0.750 | 12.77 |
| 16 | QAOA with COBYLA | 0.253 | 0.642 | 1,113.54 |
| 16 | QAOA with SPSA | 0.246 | 0.749 | 7,397.06 |
| 16 | QAOA with Adam | 0.183 | 0.349 | 5,006.92 |

K-Means had the highest median Silhouette at each size. Spectral clustering had the highest median ARI at 8 and 16 samples, and K-Means had the highest at 12. At 16 samples, QAOA with SPSA was close to spectral clustering on median ARI (0.749 and 0.750), and QAOA with COBYLA had a slightly higher median Silhouette (0.253 and 0.246). Both classical methods had lower median times to partition than all three QAOA variants at every size in this simulator environment.

The three QAOA optimizers selected the same grouping in 18 of 18 matched configurations at 8 samples, 3 of 18 at 12, and 0 of 18 at 16, allowing for swapped cluster labels. The selected split reached the exact two-group graph minimum in 54 of 54 QAOA runs at 8 samples, 35 of 54 at 12, and 18 of 54 at 16. A uniform random sample with the same 1,024 final draws also reached that minimum in every eight-sample case. The exact graph minimum was therefore easy to sample at eight samples in this study. Agreement declined at larger sizes under the fixed training and measurement budgets. Across all five methods, classical and quantum-assisted PCA yielded the same grouping in 70 of 90 matched comparisons.

The earlier Notebook 19 benchmark used eight disjoint eight-sample subsets, within-subset z-score scaling and two-component classical PCA, and two attempts per QAOA optimizer per subset. The 48 QAOA attempts in that 64-run benchmark produced the same median Silhouette and ARI across the three optimizers [[1]](ref.md#qcluster-lab-five-method-benchmark).

## Fixed-angle QAOA noise replays

For each of the 54 eight-sample QAOA fits, we kept the graph, final angles, and final sampling seed fixed and replayed the circuit with depolarizing gate noise, readout noise, and both together. For gate noise, we decomposed the Ising ZZ rotations into CNOT, RZ, and CNOT gates. Synthetic depolarization used probability 0.002 after each executed one-qubit gate and 0.01 independently on each wire after each executed two-qubit gate. Readout errors used the independent directional probabilities in Appendix A. Ideal and readout-only runs used the `lightning.qubit` statevector simulator. Conditions with gate noise used PennyLane `default.mixed`. We compared the conditions using the time for final circuit execution, sampling, and decoding.

**Table X. Fixed-angle comparison across 54 matched eight-sample QAOA runs per condition.**

| Condition | Same grouping as matched ideal | Median absolute change in exact expected cost | Median final sampling and decoding (ms) |
|---|---:|---:|---:|
| Ideal simulation | Reference | 0.0000 | 5.10 |
| Depolarizing gate noise | 54/54 | 0.2137 | 1,494.11 |
| Readout noise | 54/54 | 0.0257 | 5.65 |
| Depolarizing gate and readout noise | 54/54 | 0.2375 | 1,496.20 |

The exact expected cost is an average over the simulator's output probabilities. The absolute change is calculated for each replay relative to its own ideal run before taking the median. Each noise condition had a nonzero median absolute change in expected cost. Every replay selected the same grouping as its ideal run and therefore produced the same Silhouette and available ARI. The number of shots that returned the selected grouping differed from ideal in 36 gate-noise replays, 43 readout-noise replays, and 52 combined-noise replays.

## Earlier frozen-angle finite-shot experiment

Notebook 17 used a four-qubit synthetic fixture and an eight-qubit WDBC circuit from subset seed 4801, repeat 1. The WDBC angles came from finite-shot COBYLA in the earlier two-subset optimizer study. Each of the ideal, gate-only, and readout-only conditions used three paired measurement seeds with 1,024 shots per attempt. Gate noise used synthetic Pauli channels, and readout noise used the calibration probabilities in Appendix A. Zero-noise tests agreed with the ideal probabilities to absolute tolerance $10^{-10}$ [[2]](ref.md#qcluster-lab-noise-measurement-replay).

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
