# Clustering implementation and evaluation results

## Recorded pipeline

The Python pipeline selects observations, fits the clustering representation, builds a graph for spectral clustering and QAOA, and produces a partition. The shared runner saves one version 1 record per attempt, including ordered sample IDs, configuration, seeds, software versions, quality scores or reasons they are unavailable, and resource counts. The end-to-end wall clock covers preprocessing through the returned partition or recorded failure, including required shared setup. Dataset loading, metric calculation, exact enumeration, and plotting are outside this boundary [[1]](ref.md#qcluster-lab-development-source).

## WDBC baseline comparison

We compared direct K-Means, spectral clustering, and QAOA on eight matched subsets of 12 WDBC observations with subset seeds 0–7. All methods clustered the same two principal components per subset. QAOA used two circuit layers, balance weight 1, COBYLA with a cap of 100 exact training evaluations, and 2,048 fresh shots per attempt for the final assignment [[1]](ref.md#qcluster-lab-development-source).

**Table X. End-to-end WDBC results. Values are medians with observed minima and maxima in brackets.**

| Method | Valid / invalid / failed | Silhouette | ARI | End-to-end seconds |
|---|---:|---:|---:|---:|
| K-Means | 8 / 0 / 0 | 0.333 [0.236, 0.553] | 0.594 [0.183, 1.000] | 0.0076 [0.0064, 0.0423] |
| Spectral | 8 / 0 / 0 | 0.292 [0.127, 0.553] | 0.653 [0.019, 1.000] | 0.0087 [0.0073, 0.0109] |
| QAOA | 8 / 0 / 0 | 0.295 [0.190, 0.550] | 0.516 [0.177, 0.665] | 1.895 [1.870, 2.200] |

![Paired Silhouette and ARI scores for K-Means, spectral clustering, and QAOA on the eight WDBC subsets](04_figures/wdbc_clustering_scores.png)

**Figure X.** Each line connects the three methods on one matched subset. The diamonds show the method medians. Source and run IDs are recorded in the [evidence notes](notes.md).

K-Means had the highest median Silhouette and spectral clustering the highest median ARI in these subsets. QAOA's selected assignments reached the exact minimum of its own two-group objective on all eight subsets. The exact check used the same graph and balance penalty. These outcomes show that minimizing the graph objective and matching diagnoses measure different properties of the partition. Across eight attempts, QAOA used 808 simulator circuit executions and 16,384 final shots. Its wall time describes classical simulation on the study machine.

## What changed across optimizers and noise conditions

The separate eight-sample optimizer study used two WDBC subsets and two independent seed pairs per subset. COBYLA, SPSA, and Adam were each evaluated with exact training expectations and ideal finite-shot training. All 24 attempts were valid. Each of the six optimizer and training groups produced median Silhouette 0.255 and median ARI 0.500 across four attempts. The Silhouette values ranged from 0.210 to 0.300 and ARI from 0.495 to 0.505 across the study. All selected assignments reached the matching two-group optimum. Thus the common quality scores coexist with different expectations and training resources [[1]](ref.md#qcluster-lab-development-source).

The noise study reused one of those WDBC circuits with its angles fixed. Its exact mean graph cost moved from 9.9149 under ideal simulation to 9.9042 under the synthetic gate model and 9.9141 under the screenshot-based readout model. The study measured graph-cost estimates and assignment validity. It provides no new Silhouette or ARI measurements. The observed shifts are specific to the modeled noise and frozen circuit [[1]](ref.md#qcluster-lab-development-source).

These are descriptive results from small subsets of one dataset. The observations support comparing the pipeline's behavior under the declared settings. Assessing stability across data resamples and generalization across datasets remains future work.
