## Preprocessing and Dimensionality Reduction

Every method in this project, from K-Means and spectral clustering to QAOA, sees the data only through the distances and similarities computed after preprocessing. Scaling and dimensionality reduction therefore define the geometry on which all methods are compared. This subsection reviews how feature scaling, centering and classical principal component analysis (PCA) change that geometry, why retained variance does not establish clustering quality, and how preprocessing decisions are recorded and evaluated.

### Feature scaling and centering

Most clustering methods used here depend on Euclidean distance,

$d(\mathbf{x}_i, \mathbf{x}_j) = \sqrt{\sum_{l=1}^{p} (x_{il} - x_{jl})^2},$

so a feature with a large numeric range dominates the distance regardless of its relevance. Two common scalings are standardization (z-score) and range scaling:

$z_{il} = \frac{x_{il} - \bar{x}_l}{s_l}, \qquad r_{il} = \frac{x_{il} - \bar{x}_l}{\max_i x_{il} - \min_i x_{il}},$

where $\bar{x}_l$ and $s_l$ are the mean and standard deviation of feature $l$. Centering alone translates the data and leaves Euclidean distances unchanged; it is the division by a per-feature scale that changes the geometry.

The choice of scale changes the resulting distances, so z-score and centered-range scaling are compared as alternative settings. The latter is centered at the mean and does not generally map values to the interval zero to one.

The Wisconsin Breast Cancer (Diagnostic) dataset contains 30 real-valued features derived from 10 cell-nucleus measurements, each summarized as a mean, a standard error and a "worst" value [[1]](ref.md#wolberg1993). These features are on very different numeric ranges, so without scaling the distances, and any PCA computed from them, can be strongly influenced by the largest-range measurements.

### Classical principal component analysis

Let $\mathbf{X}_c \in \mathbb{R}^{n \times p}$ be the centered (and, if chosen, scaled) data matrix. PCA finds orthonormal directions of maximal variance from the eigendecomposition of the sample covariance matrix,

$\mathbf{S} = \frac{1}{n-1}\mathbf{X}_c^{\top}\mathbf{X}_c, \qquad \mathbf{S}\mathbf{v}_k = \lambda_k \mathbf{v}_k, \qquad \lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_p \ge 0,$

or equivalently from the singular value decomposition of $\mathbf{X}_c$ [[2]](ref.md#jolliffe2016). Keeping the first $k$ eigenvectors $\mathbf{V}_k = [\mathbf{v}_1, \dots, \mathbf{v}_k]$ gives the reduced coordinates $\mathbf{Z} = \mathbf{X}_c \mathbf{V}_k$, and the proportion of variance retained is

$\text{retained variance}(k) = \frac{\sum_{j=1}^{k} \lambda_j}{\sum_{j=1}^{p} \lambda_j}.$

PCA on the covariance matrix of unscaled data is dominated by high-variance variables, while PCA on the correlation matrix is the same as PCA on standardized variables [[2]](ref.md#jolliffe2016). The scaling step is therefore part of the PCA definition, not a separate detail. The project implementation applies its recorded scaler explicitly before PCA.

Common rules for choosing $k$ include a cumulative retained-variance threshold and inspection of the scree plot of eigenvalues. Jolliffe and Cadima present these as heuristics rather than a universal rule [[2]](ref.md#jolliffe2016). Principal components are also defined only up to sign, and components with equal eigenvalues span a subspace with no unique basis. Comparisons across runs or methods should therefore compare the principal subspaces rather than individual eigenvectors.

### Effect on distance geometry

When all $p$ components are kept, PCA is an orthogonal rotation of the centered data and preserves all pairwise Euclidean distances. Truncation to $k$ components removes the part of each difference vector that lies outside the retained subspace:

$\lVert \mathbf{x}_i - \mathbf{x}_j \rVert^2 = \lVert \mathbf{V}_k^{\top}(\mathbf{x}_i - \mathbf{x}_j) \rVert^2 + \lVert (\mathbf{I} - \mathbf{V}_k\mathbf{V}_k^{\top})(\mathbf{x}_i - \mathbf{x}_j) \rVert^2 .$

Distances in the reduced space are never larger than in the full space, and pairs that differ mainly along discarded directions move closer together. A similarity graph built from these distances, for example with a Gaussian weight $w_{ij} = \exp\!\left(-\frac{d_{ij}^2}{2\sigma^2}\right)$, inherits these changes. The bandwidth $\sigma$ must also be chosen in the space where the graph is built. Since the QAOA formulation uses one binary variable per data point, the number of components does not change the qubit count. Its effect on the quantum solver is entirely through the graph weights.

### Retained variance is not clustering quality

A high retained variance describes how much variation remains in the reduced coordinates. It does not establish that the reduced coordinates preserve cluster structure: a low-variance direction could still separate groups. Therefore, variance and clustering outcomes answer different questions.

For this project, retained variance is reported as a description of compression only. The choice of $k$ is judged by its effect on clustering outcomes, and a scaled but unreduced baseline can be used for comparison.

### Zero-variance features and comparable sample subsets

A constant feature contributes no distance information and cannot be scaled by its zero standard deviation. The implementation drops such columns based on the fitting population and records their names. Near-constant features can receive large scale factors, so their treatment remains a modelling choice.

A transform fitted on a small subsample can differ from one fitted on the full unlabeled dataset. A matched comparison must record and reuse its chosen fitting population; for future held-out classification, fit on the training set only. With $n$ cases and 30 features, the centered covariance has rank at most $n-1$.

### Preprocessing decisions and remaining choices

The implemented loader rejects missing or nonfinite measurements, keeps case identifiers separate from diagnosis, and records ordered features. The scaler supports z-score and centered-range scaling, drops constant fit columns, and records the fitted parameters. Classical PCA records its fit population, components, variances, and numerical-rank tolerance. The comparison uses the same fit cases and two original features for both methods; a scaled unreduced baseline remains useful in other studies. The detailed implementation and measured representation study are described in the [methods](../../03_detail_concept/03_preprocessing_and_representation/content.md) and [implementation](../../04_implementation/02_preprocessing_and_pca/content.md) sections.

### Open questions

- Which scaling, z-score or range-based, better preserves the benign/malignant structure in the Wisconsin data when that structure is used only for evaluation?
- How sensitive are the similarity graph, the bandwidth choice and the clustering results to the number of retained components?
- In which space should internal metrics such as Silhouette and Davies–Bouldin be computed when methods are run with different $k$?
- Should the small QAOA subsamples be drawn uniformly at random or stratified, given that stratification would use labels reserved for evaluation?
- Do heavy-tailed "worst" features call for robust scaling instead of z-score or range scaling?
