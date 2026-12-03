# Sources for the adopted methods

- The [evaluation literature review](../../02_literature_review/03_evaluation_and_experimental_design/content.md) provides the metric rationale, broader reading, and alternatives considered.
- QCluster-Lab's `docs/kmeans_baseline.md` and `configs/kmeans_baseline.json` give the baseline from #21. The ten starts are within one fit. The runner records the winning initialization's iteration count and marks the total internal objective-evaluation count unavailable.
- QCluster-Lab's `docs/clustering_evaluation.md`, `docs/spectral_baseline.md`, and `configs/end_to_end_comparison.json` specify the shared scoring and clustering spaces. The full-dataset evaluation-scaler fit is the setting of the measured WDBC studies. The reusable helper also allows other fitting populations.
- See the [measured runs and evidence index](../../04_implementation/01_clustering_evaluation_results/notes.md) for study configurations, versions, and run IDs.

The measured baseline uses ten initializations, seed 42, a maximum of 300 iterations, tolerance 0.0001 and one numerical worker; these study-specific settings are documented with the results.
