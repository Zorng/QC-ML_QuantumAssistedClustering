This project examined how quantum-assisted methods can be incorporated into a clustering workflow and compared with classical alternatives. The results show what the implemented simulations achieved under the selected data and experiment settings.

## Completed work

The project prepared the WDBC dataset for clustering, built similarity graphs and expressed the two-group objective as a binary problem and an Ising Hamiltonian. K-Means and spectral clustering provided classical baselines, while QAOA used a classical optimizer to search for low-cost assignments. The workflow records the returned partition, its evaluation measures and the computational resources used.

Classical and quantum-assisted PCA were compared on matched inputs. The full-feature study fitted both methods to all 569 samples and 30 features, retaining two or four directions. The application brings these choices together: users can configure clustering runs, compare classical and quantum-assisted representations, monitor execution and inspect results.

## Findings and discussion

For two retained directions, classical PCA captured 63.243% of the scaled feature variance, while the quantum-assisted subspaces captured a mean of 63.128% across three sampling seeds. For four directions, the corresponding values were 79.239% and 78.971%. The reconstructed subspaces were close but not identical to the classical subspaces. These values describe the full fitted population; clustering experiments used smaller selected subsets. Agreement between representations alone does not establish clustering quality.

In the five-method clustering comparison documented in Appendix B, K-Means had the highest median Silhouette at all three subset sizes. Spectral clustering had the highest median ARI at 8 and 16 samples, while K-Means led at 12. At 16 samples, SPSA-trained QAOA reached a median ARI of 0.749, close to 0.750 for spectral clustering. Both classical methods had shorter median times to partition than the three simulated QAOA variants. The optimizers returned the same grouping in all 18 eight-sample configurations, in 3 of 18 twelve-sample configurations, and in none of the 18 sixteen-sample configurations. Across the five methods, classical PCA and quantum-assisted PCA produced the same grouping in 70 of 90 matched comparisons.

The 162 eight-sample noise replays kept the QAOA angles fixed. Depolarizing gate noise, readout noise, and their combination shifted the expected graph cost, while each replay returned the same grouping as its matched ideal run. The results show that the modeled measurement distribution can change while the decoder still selects the same partition under the tested shot budget.

## Challenges and limitations

The full-feature quantum PCA experiment constructs its covariance and operator classically, simulates phase estimation and reconstructs a subspace from sampled measurements. Its 17 simulated qubits comprise five feature-target qubits and 12 phase qubits; QAOA assignment qubits instead correspond to the selected samples. Each full-feature quantum-assisted attempt used 3,039,232 simulated shots. Its recorded pipeline time was about 0.115–0.125 s, compared with about 0.003 s for classical PCA; both include the same shared preparation measurement. These simulator timings are environment-dependent, not hardware timings or evidence of a quantum speedup.

The comparisons use one dataset, small clustering subsets, and limited repetitions. Gate and readout errors are simulated. The application is intended for clustering research.

## Future work

- Compare alternative clustering models, such as density-based or probabilistic methods, under the same evaluation conditions used for the present approaches.
- Examine nonlinear dimensionality reduction, including manifold learning or autoencoders, and assess its effect on clustering without assuming it will improve results.
- Explore clustering data that originates as quantum states produced by quantum circuits or physical systems. Similarity measures based on state overlaps should be evaluated alongside preparation, measurement and classical output costs and appropriate classical baselines.
- The zero-noise extrapolation component remains incomplete. Future work will validate it on larger sample subsets using fixed circuit angles and matched total shot budgets for mitigated and unmitigated estimates.
