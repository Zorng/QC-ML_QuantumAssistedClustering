# Clustering implementation and evaluation results

## Recorded pipeline

The Python pipeline selects observations, fits the clustering representation, builds a graph for spectral clustering and QAOA, and produces a partition. The shared runner saves one version 1 record per attempt, including ordered sample IDs, configuration, seeds, software versions, quality scores or reasons they are unavailable, and resource counts. The end-to-end wall clock covers preprocessing through the returned partition or recorded failure, including required shared setup. Dataset loading, metric calculation, exact enumeration, and plotting are outside this boundary [[1]](ref.md#qcluster-lab-development-source).

## Five-method WDBC benchmark

We compared direct K-Means, spectral clustering, and QAOA with COBYLA, SPSA, and Adam on eight disjoint subsets of eight WDBC observations. For clustering, we fitted a z-score scaler and two-component PCA within each subset using features alone. All methods received the same ordered observations and PCA coordinates. K-Means and spectral clustering each ran once per subset. Each QAOA optimizer ran twice per subset with matched seed pairs across optimizers. Spectral clustering and QAOA used a full radial basis function graph with median-distance bandwidth. QAOA used depth 1, balance weight 1, and fixed initial angles $(0.2,0.2)$. Its ideal finite-shot training used 256 shots per cost evaluation and allowed up to 400 evaluations per run, followed by 1,024 fresh shots for the final assignment [[2]](ref.md#qcluster-lab-five-method-benchmark).

Silhouette was computed in the same original 30-feature space for all methods, using a separate z-score scaler fitted to all 569 WDBC observations without diagnoses. Diagnoses were used only for external adjusted Rand index (ARI). For each metric and runtime, the analysis first took the median of the available runs within each subset and then summarized the eight matched subset values [[2]](ref.md#qcluster-lab-five-method-benchmark).

**Table X. Five-method WDBC benchmark. Values are medians across matched subsets, with observed minima and maxima of the subset values in brackets.**

| Method | Valid / invalid / failed | Silhouette | ARI | Time to partition (ms) |
|---|---:|---:|---:|---:|
| K-Means | 8 / 0 / 0 | 0.347 [0.186, 0.540] | 0.753 [0.138, 1.000] | 8.3 [7.1, 69.3] |
| Spectral clustering | 8 / 0 / 0 | 0.315 [0.115, 0.540] | 0.505 [−0.103, 1.000] | 10.3 [9.4, 13.4] |
| QAOA with COBYLA | 16 / 0 / 0 | 0.266 [0.203, 0.540] | 0.495 [0.138, 1.000] | 228.0 [187.4, 310.4] |
| QAOA with SPSA | 16 / 0 / 0 | 0.266 [0.203, 0.540] | 0.495 [0.138, 1.000] | 1,537.8 [1,412.2, 2,265.9] |
| QAOA with Adam | 16 / 0 / 0 | 0.266 [0.203, 0.540] | 0.495 [0.138, 1.000] | 1,422.8 [1,373.5, 1,605.6] |

![Paired Silhouette, ARI, and runtime for five methods on eight matched WDBC subsets](04_figures/wdbc_five_method_matched_subsets.png)

**Figure X.** Each line connects the five methods on one matched subset. Diamonds mark method medians. The runtime panel uses seconds on a logarithmic scale [[2]](ref.md#qcluster-lab-five-method-benchmark).

All 64 attempts produced valid partitions. K-Means had the highest median Silhouette and ARI and the shortest median time to partition. The three QAOA variants had the same median clustering scores. The QAOA wall times describe classical simulation on the study machine [[2]](ref.md#qcluster-lab-five-method-benchmark).

## Optimizer training effort

The optimizer comparison uses the 16 runs per QAOA variant from the five-method benchmark. Median training evaluations and shots were 43 and 11,008 for COBYLA, 400 and 102,400 for SPSA, and 366 and 93,696 for Adam. Training used 256 shots per evaluation. The 1,024 final shots per run were counted separately. Thus the common median clustering scores were obtained with different amounts of training work [[2]](ref.md#qcluster-lab-five-method-benchmark).

## Frozen-angle noise comparison

The noise study replayed an eight-sample WDBC circuit with angles fixed at the values returned by COBYLA in the earlier two-subset optimizer study. The exact mean graph cost moved from 9.9149 under ideal simulation to 9.9042 under the synthetic gate model and 9.9141 under the calibration-based readout model [[1]](ref.md#qcluster-lab-development-source).

Each noise condition used three measurement seeds with 1,024 shots per seed. In the batch with seed 4901, ideal, gate-only, and readout-only measurements returned the selected five-to-three grouping 7, 6, and 4 times, respectively. The decoder selected that same grouping across all nine WDBC attempts by minimizing graph cost among the valid sampled groupings. These results describe measured counts and decoded assignments for one fixed circuit. Silhouette and ARI were outside the scope of this noise experiment [[3]](ref.md#qcluster-lab-noise-measurement-replay).

These are descriptive results from small subsets of one dataset. The observations support comparing the pipeline's behavior under the declared settings. Assessing stability across data resamples and generalization across datasets remains future work.
