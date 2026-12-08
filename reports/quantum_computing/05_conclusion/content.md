This project examined how quantum-assisted methods can be incorporated into a clustering workflow and compared with classical alternatives. The results show what the implemented simulations achieved under the selected data and experiment settings.

## Completed work

The project prepared the WDBC dataset for clustering, built similarity graphs and expressed the two-group objective as a binary problem and an Ising Hamiltonian. K-Means and spectral clustering provided classical baselines, while QAOA used a classical optimizer to search for low-cost assignments. The workflow records the returned partition, its evaluation measures and the computational resources used.

Classical and quantum-assisted PCA were compared on matched inputs. The full-feature study fitted both methods to all 569 samples and 30 features, retaining two or four directions. The application brings these choices together: users can configure clustering runs, compare classical and quantum-assisted representations, monitor execution and inspect results.

## Findings and discussion

For two retained directions, classical PCA captured 63.243% of the scaled feature variance, while the quantum-assisted subspaces captured a mean of 63.128% across three sampling seeds. For four directions, the corresponding values were 79.239% and 78.971%. The reconstructed subspaces were close but not identical to the classical subspaces. These values describe the full fitted population; clustering experiments used smaller selected subsets. Agreement between representations alone does not establish clustering quality.

In the initial benchmark, QAOA selected the exactly enumerated two-group optimum on each of eight matched 12-sample subsets. In a separate optimizer comparison on two eight-sample subsets, the reported final partitions had the same median Silhouette of 0.255 and adjusted Rand index of 0.500 across the optimizer and training-condition groups. Under exact training, the median numbers of objective evaluations were 101 for COBYLA, 400 for SPSA and 366 for Adam. These group summaries do not imply that every returned partition was identical.

For the frozen-angle noise experiment, both modeled noise conditions shifted the exact expected cost slightly below the ideal value; the shifts were smaller than the observed variation between sampled batches.

## Challenges and limitations

The full-feature quantum PCA experiment constructs its covariance and operator classically, simulates phase estimation and reconstructs a subspace from sampled measurements. Its 17 simulated qubits comprise five feature-target qubits and 12 phase qubits; QAOA assignment qubits instead correspond to the selected samples. Each full-feature quantum-assisted attempt used 3,039,232 simulated shots. Its recorded pipeline time was about 0.115–0.125 s, compared with about 0.003 s for classical PCA; both include the same shared preparation measurement. These simulator timings are environment-dependent, not hardware timings or evidence of a quantum speedup.

The zero-noise extrapolation component remains incomplete and is not included among the completed project outcomes. The comparisons use one dataset, small clustering subsets and limited repetitions. The readout and gate-noise experiments use models, not executions on a quantum device. The application is a research tool, not a clinical diagnostic system.

## Future work

- Compare alternative clustering models, such as density-based or probabilistic methods, under the same evaluation conditions used for the present approaches.
- Examine nonlinear dimensionality reduction, including manifold learning or autoencoders, and assess its effect on clustering without assuming it will improve results.
- Explore clustering data that originates as quantum states produced by quantum circuits or physical systems. Similarity measures based on state overlaps should be evaluated alongside preparation, measurement and classical output costs and appropriate classical baselines.
- Complete and validate the zero-noise extrapolation component using fixed circuit parameters and matched total shot budgets for mitigated and unmitigated estimates.
