The pipeline turns feature measurements into cluster assignments and then evaluates those assignments in a recorded space. Here, a sample means one dataset record; for WDBC, its features summarize nuclei measurements from a breast-mass aspirate image, rather than one individual cell. Figure X shows the branches and the separation between features and diagnosis labels. A run records its choices and any failure, so later comparisons can reconstruct the conditions under which a result was produced [[1]](ref.md#qcluster-software).

![Logical pipeline for representation, clustering and evaluation](03_figures/pipeline.png)

**Figure X.** Logical clustering pipeline. Labels are used only for external evaluation; K-Means uses coordinates directly, whereas spectral clustering and QAOA use the similarity graph.

Table X summarizes the inputs and outputs of the stages. Each stage keeps sample identifiers aligned; diagnosis is not an input to scaling, PCA, graph construction or clustering.

**Table X. Pipeline stages and their principal inputs and outputs.**

| Stage | Input | Main operation | Output |
| --- | --- | --- | --- |
| Preparation | Samples, feature values and separate labels | Validate and fit scaling on the recorded population | Ordered scaled features and separate labels |
| Representation | Scaled features | Optionally retain PCA directions | Coordinates for clustering |
| Graph | Coordinates | Convert distances to weighted similarities | Symmetric nonnegative graph |
| Clustering | Coordinates or graph | Fit K-Means, spectral clustering or QAOA | Assignment for each selected sample |
| Evaluation | Assignments, shared scoring features and optional labels | Check validity and compute comparable metrics | Scores or an explicit failure reason |

The fitting population and scaling method are recorded experiment choices. The classical path can use all 30 WDBC features; the current quantum PCA demonstration compares one direction for two selected features. For a direct comparison, methods share fitting samples and features. Evaluation uses a declared common coordinate space for the partitions being compared; the measured WDBC study uses scaled original features for its headline Silhouette. A failed representation or invalid assignment remains a recorded failure rather than silently becoming another method's output.
