Coordinates may be clustered directly or used to construct a similarity graph. The following example defines the choices used in one measured comparison; the shared pipeline also permits other recorded settings.

## Input and baseline

Sample IDs preserve alignment between coordinates, graph vertices and assignments.

The comparison clusters the same subset with two classical principal components. We fit z-score scaling and principal component analysis (PCA) on that subset without diagnoses. Direct K-Means assigns each point to the nearest centroid and updates each centroid to the mean of its assigned points. Its objective is inertia, the sum of squared distances from points to their assigned centroids. The baseline requests two clusters and uses scikit-learn's greedy k-means++ initialization with Lloyd updates. Repeated initializations reduce dependence on a single starting arrangement; the lowest-inertia fit is retained. [[1]](ref.md#arthur2007-kmeanspp) [[2]](ref.md#scikit-learn-kmeans).

Spectral clustering forms a full radial basis function (RBF) similarity graph from the same PCA coordinates. The kernel bandwidth is the median pairwise distance. It forms a normalized affinity matrix, uses leading eigenvectors as a graph embedding, normalizes the embedding rows, and applies K-Means to them. The Quantum Approximate Optimization Algorithm (QAOA) uses the same graph to search for a two-way cut with a balance penalty. Inertia and the graph-cut cost measure different objectives. The comparison uses common evaluation metrics to assess the resulting partitions.

