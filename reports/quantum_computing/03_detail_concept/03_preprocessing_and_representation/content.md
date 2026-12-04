The representation stage prepares feature-only coordinates for clustering. The [literature review](../../02_literature_review/01_preprocessing_and_pca/content.md) explains the underlying PCA and quantum phase-estimation methods; this subsection states the choices made for this project.

### Preparation and matched inputs

Each sample keeps its identifier, and diagnosis is separated from the feature matrix. The loader rejects malformed, missing, nonnumeric or nonfinite records and duplicate identifiers. Scaling is fitted without diagnoses on a recorded population; constant features in that population are removed and recorded. The available transforms are z-score scaling and centered-range scaling. Their fitted parameters and feature order are reused when data are transformed.

A direct classical–quantum PCA comparison uses the same ordered samples, features, scaler and retained dimension. The full-feature study fits z-score scaling on all 569 WDBC samples and 30 original features, comparing retained dimensions $k=2$ and $k=4$. The earlier validation uses a controlled two-feature input and one retained direction. Both are representation studies; they do not by themselves establish the effect of PCA on downstream clusters.

### Quantum-assisted representation

For the full-feature study, the feature covariance and controlled operator are constructed classically. The 30-feature space is padded to 32 states, represented by five target qubits; a 12-qubit phase register gives 17 simulated qubits. A structured ideal simulator uses phase estimation to select measured phase windows and finite-shot tomography to reconstruct a retained subspace. The resulting basis supplies classical coordinates; its individual directions need not match an ordered classical PCA basis. Phase estimation supplies the spectral procedure [[1]](ref.md#cleve1998-quantum-algorithms), but this classically constructed operator is distinct from the density-matrix-copy method of Lloyd, Mohseni and Rebentrost [[2]](ref.md#lloyd2014-qpca).

The earlier two-feature validation uses one target qubit and eight phase qubits. It remains a separate small-circuit check. For both configurations, unresolved or invalid reconstructions are recorded as failures rather than replaced with classical directions. Comparison uses retained variance and sign- or rotation-invariant subspace measures. Classical preparation, simulation, sampling and reconstruction are part of the recorded work; neither experiment establishes a practical quantum speedup.
