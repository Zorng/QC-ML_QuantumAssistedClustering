The pipeline turns feature measurements into cluster assignments and then evaluates those assignments in a recorded space. Here, a sample means one dataset record; for WDBC, its features summarize nuclei measurements from a breast-mass aspirate image, rather than one individual cell. Figure X shows the PCA experiment, matched-sample selection and clustering branches. A run records its choices and any failure, so later comparisons can reconstruct the conditions under which a result was produced.

![Logical pipeline for representation, clustering and evaluation](03_figures/pipeline_overview.png)

**Figure X.** Project drawing of the PCA comparison and clustering pipeline. K-Means uses coordinates directly, whereas spectral clustering and QAOA use the similarity graph.

Table X summarizes the inputs and outputs of the stages. Each stage keeps sample identifiers aligned; diagnosis is not an input to scaling, PCA, graph construction or clustering.

**Table X. Pipeline stages and their principal inputs and outputs.**

| Stage | Input | Main operation | Output |
| --- | --- | --- | --- |
| Preprocessing | Samples and feature values | Validate and scale using the recorded fitting population | Ordered scaled and centered features |
| PCA | Scaled features | Apply classical or quantum-assisted PCA | Coordinates for clustering |
| Clustering | Coordinates and sample IDs | Select matched samples, then use K-Means directly or build a similarity graph for spectral clustering or QAOA | Aligned cluster assignments |
| Evaluation | Assignments, shared scoring features, optional diagnoses and recorded execution resources | Compute Silhouette and ARI where valid; report runtime and resources collected during execution | Scores, resource records or an explicit failure reason |

The drawing shows an experiment using PCA; PCA is optional in the general pipeline. The fitting population and scaling method are recorded experiment choices. The full-feature PCA comparison uses all 30 WDBC features and compares two or four retained directions; an earlier validation study uses two features and one direction. For a direct comparison, methods share fitting samples and features. Silhouette is computed in a common scaled original-feature space, while adjusted Rand index (ARI) uses diagnoses only after clustering. Runtime and other resources are recorded during execution, rather than derived from assignments. A failed representation or invalid assignment remains a recorded failure rather than silently becoming another method's output.
