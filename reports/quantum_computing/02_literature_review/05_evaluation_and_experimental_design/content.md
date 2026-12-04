# Evaluation and experimental design

This subsection introduces the measures used to assess clustering outcomes and the protocol for comparing computational work. It distinguishes the quality of a returned partition from the resources required to produce it.

## Clustering quality assessment

Silhouette measures how close a point is to its own cluster relative to its closest alternative cluster. A high score indicates better separation in the chosen feature space. We score each method on the same z-score-scaled original features, even when the clustering uses principal components or a similarity graph [[1]](ref.md#scikit-learn-clustering-evaluation).

The adjusted Rand index (ARI) compares pairs of points across the predicted partition and the reference diagnoses. It corrects agreement for chance and gives a score of 1 for identical partitions with any group names. We use diagnoses after clustering to compute ARI [[1]](ref.md#scikit-learn-clustering-evaluation).

## Computational resources and comparison protocol

The optimizer minimizes an expected graph cost over all circuit outcomes. The decoder reports one measured assignment with two nonempty groups. Silhouette and ARI score that assignment, while simulator time, circuit executions, and shots describe the work used to produce it.

We use the same observations and scoring space within each comparison. We retain invalid and failed attempts and mark unavailable scores with a reason. The [measured studies](../../04_implementation/03_optimizer_and_noise_results/content.md) explain which tasks use repeated seeds, how work is charged, and which clock boundaries apply.
