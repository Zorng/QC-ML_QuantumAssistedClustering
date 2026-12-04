This chapter reviews what the project has established about quantum-assisted clustering and the questions that remain. The findings are interpreted within the datasets, simulation conditions and resource boundaries used in the studies.

## Completed work

The project developed a reproducible pipeline that separates feature preparation, representation, graph construction, clustering and evaluation. The similarity-graph objective was expressed as a binary optimization problem and mapped to an Ising cost for QAOA. K-Means and spectral clustering provided classical comparisons, while QAOA used a classical optimizer to select circuit parameters. The implementation records configurations, outcomes and failures so that experiments can be inspected under their stated conditions.

Classical and quantum-assisted PCA were compared on matched inputs. An initial two-feature study checked whether a measured direction could be reconstructed. A later full-feature representation study used all 569 WDBC samples and 30 features to compare two- and four-dimensional subspaces. The development system also provides a live application workflow for the existing clustering runs; the newer full-feature PCA and mitigation studies remain separate notebook workflows.

## Findings and discussion

In the initial small-instance benchmark, the selected QAOA assignments matched the exactly enumerated two-group optimum on eight matched subsets. This establishes what happened for those instances and settings; it does not establish general superiority over the classical methods. In the matched optimizer study, the methods used different amounts of training work, while the reported final partition scores were the same across the six optimizer and execution groups. These observations concern the particular subsets and budgets used.

The full-feature PCA representation study found close, though not identical, captured-variance values for the matched classical and measured subspaces. For both retained dimensions, the reconstructed subspaces captured a similar proportion of variance to their classical counterparts. This agreement concerns representations, not the quality of the clusters formed from them. A downstream comparison protocol has been implemented, but its results are not established by the evidence available for this report.

In a later frozen-angle zero-noise extrapolation diagnostic, the extrapolated mean was closer to the ideal expected cost for both tested instances, while variance and root-mean-square error increased under the same total shot budget. The diagnostic estimated an objective; it did not produce an improved partition.

## Challenges and limitations

The quantum PCA demonstration constructs the covariance and controlled operator classically, then uses simulated phase estimation and repeated measurements to reconstruct a subspace before calculating scores. The full-feature simulation uses five target qubits and 12 phase qubits. These differ from the QAOA assignment qubits, whose number follows the selected sample count. The experiments do not establish a computational advantage, and simulator runtime is not hardware runtime.

The study uses one dataset, small clustering subsets and limited sampling repetitions. Per-run machine and software details are incomplete in some records. Noise experiments use models rather than measurements from a quantum device. The dataset supports research comparison; the application is not a clinical diagnostic system.

## Future work

Further work should test how phase precision and measurement budgets affect reconstruction accuracy, failure rates and total cost, and compare the full end-to-end work with efficient classical PCA under matched output requirements. The full-feature downstream clustering comparison and its evidence should be completed and verified before drawing broader conclusions. Additional datasets and independently selected subsets would test whether the observations extend beyond this study. If suitable hardware becomes available, calibrated experiments should report device conditions and distinguish hardware execution from simulation.

The application can be extended to expose the newer PCA and mitigation studies alongside the existing clustering workflow. The additional semi-supervised classification experiment remains a separate future task and does not replace the clustering objective.
