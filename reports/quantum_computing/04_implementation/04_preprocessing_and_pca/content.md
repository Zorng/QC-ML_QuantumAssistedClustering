This section compares classical and quantum-assisted PCA representations under matched inputs. An initial two-feature study checks the reconstruction on an inspectable case; the main study then uses all 30 WDBC features. Both studies evaluate representations in simulation, not clustering outcomes or quantum hardware performance.

### Initial two-feature validation

The initial study compared a controlled four-point synthetic dataset and a 64-sample WDBC subset using mean radius and mean texture. Both methods used the same z-score or centered-range preprocessing and retained one direction. All 12 quantum-assisted attempts completed, and the measured directions captured variance close to the classical directions in these small cases. This provided an initial reconstruction check before the full 30-feature study.

### Full-feature comparison

The main study fits one z-score transform to all 569 samples and 30 original features without using diagnoses. Classical PCA and the quantum-assisted method receive the same ordered, scaled input and retain either $k=2$ or $k=4$ directions. The classical method supplies a matched reference; the quantum-assisted method uses a classically constructed covariance and operator, simulated phase estimation and sampled tomography to reconstruct a subspace. The reconstructed basis describes that subspace and need not consist of individually ordered principal axes.

For the full-feature simulation, 30 features are padded to 32 target states. The ideal structured simulator represents five target qubits and 12 phase qubits, or 17 in total. Each attempt uses 1,048,576 discovery shots followed by 243 tomography settings of 8,192 shots each: 3,039,232 simulated shots, including those rejected during postselection. The settings are sampled from the structured simulator; they are not compiled hardware circuit executions. Sampling seeds 7, 42 and 101 were run for each retained dimension, and all six attempts completed.

### Representation agreement

Captured variance is calculated from the same scaled 30-feature covariance for both subspaces. To compare their orientation without depending on signs or rotations within a subspace, the projector distance is $\lVert VV^\mathsf{T}-\hat V\hat V^\mathsf{T}\rVert_F$, where $V$ and $\hat V$ contain orthonormal classical and measured directions. A value of zero indicates identical subspaces.

Table X summarizes the results. The mean and population standard deviation (SD) describe three repeated measurement seeds on the same dataset; they are not confidence intervals or estimates of variation across datasets.

**Table X. Full-feature PCA representation agreement.**

| Retained directions | Classical captured variance | Measured captured variance, mean ± SD | Projector distance, mean ± SD | Completed / attempted |
| --- | ---: | ---: | ---: | ---: |
| 2 | 63.243% | 63.128% ± 0.007 percentage points | 0.08777 ± 0.00124 | 3 / 3 |
| 4 | 79.239% | 78.971% ± 0.018 percentage points | 0.16670 ± 0.00196 | 3 / 3 |

Figure X shows the same captured-variance comparison and the difference between the classical and measured ratios. The lower panel displays the mean shortfall and each sampling seed; its units are percentage points.

![Full-feature classical and quantum-assisted PCA variance and per-seed shortfall](04_figures/full_feature_pca.png)

**Figure X.** Captured variance for two and four retained directions. Upper bars compare classical PCA with the mean measured subspace; lower bars show mean shortfall and dots show individual seeds.

### Resource interpretation and limits

For this full-feature run, the recorded classical pipeline time was about 0.0029–0.0030 s and the quantum-assisted simulator pipeline time about 0.1147–0.1246 s. Each figure includes the same recorded preparation time—dataset loading and one scaling fit—plus the corresponding PCA fit and score transformation. The preparation measurement is shared across seeds rather than repeated as an independent timing experiment. Metrics and export are outside this boundary. These short, environment-dependent measurements describe a classical simulator and are not hardware timing or evidence of scaling behavior.

The full-feature phase-operator array occupied 64 MiB. Peak process memory was outside the measurement scope. The 17-qubit count describes the registers represented by the structured simulator. The nine-qubit count in the initial validation describes a Qiskit circuit. Operator construction, sampling, and reconstruction were classical computational steps. These experiments measured representation agreement under the tested settings.

The five-method clustering comparison evaluated how the two-component representations affected grouping. Classical and quantum-assisted PCA led to the same grouping in 70 of 90 matched comparisons, allowing for swapped cluster labels. Appendix B lists the corresponding runs.
