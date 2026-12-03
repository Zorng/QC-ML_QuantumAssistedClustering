Evaluation uses the same declared scoring space for all partitions in a comparison, and records invalid outputs separately. The following protocol describes the measured WDBC study.

## Optimization and shared evaluation space

For QAOA, the optimizer receives objective estimates from the circuit and adjusts the cost and mixer angles to reduce expected assignment cost. The returned measured assignment and its cost are recorded separately from the optimized expectation, together with evaluation and shot budgets. The optimizer does not use diagnosis labels; those are reserved for external evaluation.

### Scoring space

Silhouette uses Euclidean distances on the original 30 features after z-score scaling. We fit this evaluation scaler on the full unlabeled WDBC dataset and score only the selected subset. All methods share the same scoring coordinates in each comparison. For observation $i$, $a_i$ is its mean distance to other points in its own cluster, and $b_i$ is its lowest mean distance to another cluster. Its Silhouette is $\frac{b_i-a_i}{\max(a_i,b_i)}$. The reported score averages these values over the subset. Higher values indicate better separation in this geometry [[1]](ref.md#scikit-learn-silhouette-score).

The adjusted Rand index (ARI) measures agreement between the predicted partition and the diagnoses. It compares which pairs are grouped together, with a correction for chance. Identical partitions have ARI 1 even when they use different label names. A random agreement has expected score near 0, and negative values are possible [[2]](ref.md#scikit-learn-adjusted-rand-score).

We report cluster sizes and keep each attempt's status and reason. A single group, an all-singleton partition, or a wrong group count makes the partition ineligible for headline scores. A score that cannot be computed is recorded as unavailable with a reason.
