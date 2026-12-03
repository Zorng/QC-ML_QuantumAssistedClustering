# Clustering Evaluation and Experimental Design

We compare classical and QAOA-assisted clustering on the project's labeled breast cancer dataset. The initial evaluation asks three questions: how well separated are the clusters, how closely do they agree with the diagnosis groups, and how long does clustering take? We use Silhouette, the Adjusted Rand Index (ARI), and end-to-end runtime to answer these questions. Each measure describes a different aspect of the same clustering result.

## Silhouette: separation in feature space

Silhouette measures how well each observation fits its assigned cluster relative to its closest competing cluster. It uses distances between observations and their cluster assignments, which makes it suitable for comparing methods that produce partitions in different ways [[1]](ref.md#rousseeuw1987-silhouettes).

For observation $i$, let $a(i)$ be its average distance to the other members of its cluster. Let $b(i)$ be its smallest average distance to the members of another cluster. Its Silhouette coefficient is

$$
s(i)=\frac{b(i)-a(i)}{\max\{a(i),b(i)\}}.
$$

The overall score averages these coefficients. For an individual observation, a value near one means its own cluster is much closer on average. A value near zero suggests an ambiguous assignment, and a negative value means another cluster is closer on average. The score requires at least two clusters and fewer clusters than observations [[2]](ref.md#scikit-learn-silhouette-score).

Rousseeuw's outlier example shows how a high average can make a partition look convincing even when it separates a distant point from the rest [[1]](ref.md#rousseeuw1987-silhouettes). The score tends to favor compact, separated groups, so a meaningful curved group can score poorly. We choose Silhouette because it gives us a common measure of separation without using diagnosis labels. Every method is scored on the same selected observations and the same scaled original features, even when the clustering itself uses PCA scores or a graph. This gives each partition the same distance scale. Cluster sizes help explain what produced the average.

## Adjusted Rand Index: agreement with diagnosis groups

ARI measures agreement between two partitions of the same observations. It compares pairs: two observations agree if they are grouped together in both partitions or kept apart in both. This makes the score independent of cluster names. For example, $(0,0,1,1)$ and $(7,7,2,2)$ describe the same grouping and receive an ARI of one [[3]](ref.md#hubert1985-comparing-partitions).

Hubert and Arabie show how to correct the ordinary Rand Index (RI) for the agreement expected by chance when both partitions' cluster sizes are held fixed [[3]](ref.md#hubert1985-comparing-partitions). In the usual case, the correction is

$$
\operatorname{ARI}=\frac{\operatorname{RI}-\mathbb E[\operatorname{RI}]}{1-\mathbb E[\operatorname{RI}]}.
$$

A score of one means identical group membership, zero means agreement at the expected chance level, and a negative score means agreement below that level. The correction matters because two partitions can agree on many pairs by chance, especially when many pairs are assigned to different groups.

We choose ARI to check whether the clusters correspond to the recorded diagnosis groups. We align the predictions and diagnoses by observation ID and use the diagnoses only after fitting, for evaluation. The diagnosis labels and record IDs are excluded from the clustering features. A high Silhouette and a low ARI can occur together when the data form well-separated clusters that differ from the diagnosis groups. Reporting both scores makes that distinction visible.

## Runtime: cost of producing a partition

Runtime measures how much wall-clock time a method takes to produce a partition. In our comparison, timing starts with preprocessing an already selected feature table and ends when the method returns a partition or records a failure. It includes the work each method needs, such as fitting, graph construction, or circuit compilation, optimization, sampling, and decoding. Scoring and plotting fall outside this timing window.

We choose this boundary because two methods can spend their time at different stages. Timing only the optimizer or the final clustering call would miss earlier work required to produce the output. We report runtime alongside quality on the same observation sets and record the execution conditions. For quantum-assisted runs, circuit executions and shots provide additional context for interpreting simulator time.

## Other measures considered

Davies–Bouldin compares the spread within each cluster with its separation from other cluster centers. In the authors' Iris example, the index favored two groups even though the dataset has three species, illustrating how geometric separation and agreement with reference labels can differ [[4]](ref.md#davies1979-cluster-separation). Ben-Hur et al. assess stability by reclustering subsets and comparing the assignments of shared observations. They point out that placing every observation in one group can also produce a stable result [[5]](ref.md#benhur2002-stability). We defer both analyses in the initial study. Silhouette supplies the first geometric measure, and resampling would require additional fits to answer a separate question about robustness.

## Applying the measures in this project

The classical baselines and the QAOA variants use the same observation IDs for the headline comparison. Within QAOA, COBYLA, first-order SPSA, and Adam are compared under the same graph objective, starting angles, and output decoding rule. The graph objective guides the optimizer. Silhouette and ARI assess the partition it produces. We report the scores and runtime separately, alongside cluster sizes and reasons for failed runs or unavailable scores. This lets us see whether a method produces more compact groups, better diagnosis agreement, or a shorter runtime on the observations studied.

The [adopted evaluation method](../../03_detail_concept/05_optimization_and_evaluation/content.md) specifies the fitted scoring space. The [implementation and results](../../04_implementation/01_clustering_evaluation_results/content.md) report the measured comparisons.
