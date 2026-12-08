## Findings and discussion

In the five-method benchmark, all attempts produced valid partitions on eight matched subsets of eight WDBC observations. K-Means had the highest median Silhouette (0.347) and adjusted Rand index (0.753) and the shortest median time to partition (8.3 ms). Spectral clustering had a median Silhouette of 0.315 and a median adjusted Rand index of 0.505. The three QAOA variants shared median scores of 0.266 and 0.495, respectively, while COBYLA used the fewest median training evaluations among the three.

In a separate frozen-angle simulation, the number of shots that produced the selected grouping varied across the ideal, gate-only, and readout-only conditions. The decoder selected the same five-to-three partition across all nine attempts on that WDBC subset.

Silhouette describes separation in the common scaled feature space, while the adjusted Rand index measures agreement with diagnoses used only for evaluation. The benchmark and noise results cover small subsets of one dataset. The QAOA runtime reflects classical simulation, and broader comparisons would require additional datasets and larger instances.
