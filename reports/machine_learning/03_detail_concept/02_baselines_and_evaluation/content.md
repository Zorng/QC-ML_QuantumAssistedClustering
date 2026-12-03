# Clustering baselines and evaluation

## Input and baseline

We use the Wisconsin Diagnostic Breast Cancer (WDBC) dataset, which contains 569 observations and 30 numerical features. We reserve the diagnosis column for external evaluation and use sample IDs to align the resulting partitions with the original rows [[1]](ref.md#uci-wdbc).

The comparison clusters the same subset with two classical principal components. We fit z-score scaling and principal component analysis (PCA) on that subset without diagnoses. Direct K-Means assigns each point to the nearest centroid and updates each centroid to the mean of its assigned points. Its objective is inertia, the sum of squared distances from points to their assigned centroids. The baseline requests two clusters and uses scikit-learn's greedy k-means++ initialization with Lloyd updates. It runs ten initializations within each fit, with seed 42, at most 300 iterations per initialization, tolerance 0.0001, and one numerical worker thread. The fit retains the initialization with the lowest inertia [[2]](ref.md#arthur2007-kmeanspp) [[3]](ref.md#scikit-learn-kmeans).

Spectral clustering forms a full radial basis function (RBF) similarity graph from the same PCA coordinates. The kernel bandwidth is the median pairwise distance. It uses the normalized graph Laplacian to embed the observations and applies K-Means to the embedding. The Quantum Approximate Optimization Algorithm (QAOA) uses the same graph to search for a two-way cut with a balance penalty. Inertia and the graph-cut cost measure different objectives. The comparison uses common evaluation metrics to assess the resulting partitions.

## Shared evaluation space

Silhouette uses Euclidean distances on the original 30 features after z-score scaling. We fit this evaluation scaler on the full unlabeled WDBC dataset and score only the selected subset. All methods share the same scoring coordinates in each comparison. For observation $i$, $a_i$ is its mean distance to other points in its own cluster, and $b_i$ is its lowest mean distance to another cluster. Its Silhouette is $(b_i-a_i)/\max(a_i,b_i)$. The reported score averages these values over the subset. Higher values indicate better separation in this geometry [[4]](ref.md#scikit-learn-silhouette-score).

The adjusted Rand index (ARI) measures agreement between the predicted partition and the diagnoses. It compares which pairs are grouped together, with a correction for chance. Identical partitions have ARI 1 even when they use different label names. A random agreement has expected score near 0, and negative values are possible [[5]](ref.md#scikit-learn-adjusted-rand-score).

We report cluster sizes and keep each attempt's status and reason. A single group, an all-singleton partition, or a wrong group count makes the partition ineligible for headline scores. A score that cannot be computed is recorded as unavailable with a reason.
