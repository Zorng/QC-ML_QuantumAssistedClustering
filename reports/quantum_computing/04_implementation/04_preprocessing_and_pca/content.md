The following representation study compares the implemented classical PCA with the two-feature quantum-assisted demonstration under matched inputs. It measures agreement of projected representations; it is not a graph-clustering or hardware experiment.

### Configuration and recorded evidence

The study used a four-point synthetic fixture and a WDBC subset of 64 cases chosen without diagnoses using subset seed 42. The WDBC comparison selected the original `mean_radius` and `mean_texture` features. For each dataset, z-score and centered-range scaling were fitted once on the same selected cases and applied to both methods; each retained one direction. The quantum circuit used eight phase qubits and one target qubit, with 8,192 shots for phase discovery and 8,192 shots for each of the three tomography bases. Sampling seeds 7, 42, and 101 were tested for each setting: 12 attempts in total, each using 32,768 shots and eight simulated circuit executions.

The study was rerun from archived implementation commit `054030e4cc9f4fe71e7775b3a1c1cf955c808cf3`, with comparison ID `45bbc1f2-7629-4cd3-814c-dff2080369e2`. The archive did not include Git metadata, so the commit provenance was checked separately. The per-attempt evidence and reproduction details are retained with this section.

### Controlled synthetic fixture

The synthetic data use two abstract numeric features, rather than measurements from a patient. They are deterministic: with $\theta=0.29$ radians, $a=(3,-2)$, $v=(\cos\theta,\sin\theta)$, and the perpendicular direction $w=(-\sin\theta,\cos\theta)$, the four rows are $a+2v$, $a-2v$, $a+w$, and $a-w$. Table X gives their coordinates rounded to six decimal places; calculation used the unrounded values.

**Table X. Synthetic two-feature fixture.**

| Sample | Feature 1 | Feature 2 |
| --- | ---: | ---: |
| a | 4.916488 | -1.428096 |
| b | 1.083512 | -2.571904 |
| c | 2.714048 | -1.041756 |
| d | 3.285952 | -2.958244 |

The shift tests centering, the rotation makes the leading direction non-aligned with the feature axes, and the unequal distances along $v$ and $w$ create unequal raw variances. This controlled fixture makes agreement easier to inspect before using WDBC. Scaling changes the covariance, so the post-scaling reference is computed separately for each setting.

The two-feature configuration was selected to keep the operator and measured reconstruction inspectable. Its nine-qubit ideal simulator checks whether the measured direction approximates the matched classical direction and records resources for that circuit. Because covariance and controlled operators are constructed classically and the measured direction is reconstructed before classical score projection, this experiment does not measure end-to-end efficiency or scaling with feature dimension. More cases alone would still leave a two-feature covariance of the same dimensions.

### Representation agreement

All 12 rerun attempts completed. Table X reports the classical optimal variance ratio and the mean variance ratio captured by the measured quantum-assisted direction for the two WDBC settings. The roughly 67% values describe variance among the two selected features after the stated scaling, not variance among all 30 WDBC features. The classical and quantum-assisted methods use the same two-feature fitted data; the separate 30-feature classical path answers a different question. Each mean uses three sampling seeds for the same 64 cases. The standard deviation is descriptive, not a confidence interval or evidence about different datasets.

**Table X. Variance captured by one direction on the selected two-feature WDBC subset.**

| Scaling | Classical ratio | Measured-axis ratio, mean ± population SD | Completed / attempted |
| --- | ---: | ---: | ---: |
| Z-score | 0.674452 | 0.674435 ± 0.000022 | 3 / 3 |
| Centered range | 0.674724 | 0.674694 ± 0.000020 | 3 / 3 |

For unit classical direction $v$ and measured direction $\hat v$, captured variance is $\frac{v^\mathsf{T}Sv}{\operatorname{tr}(S)}$, using the same fitted covariance $S$. Figure X compares this quantity for both methods across all four settings. The shortfall is the classical ratio minus the measured ratio, expressed in percentage points. The lower panel also shows each of the three seeds; these are repeated measurements on the same data, not independent datasets. Projector distances and other per-attempt values remain in the evidence table. These results do not show that either scaling gives better clusters.

![Classical and quantum-assisted captured variance and per-seed shortfall](04_figures/pca_comparison.png)

**Figure X.** Captured variance and shortfall for the four dataset and scaling settings. Upper bars show the classical optimum and mean of three measured directions; lower bars show mean shortfall and dots show individual seeds. All 12 attempts completed. Source: archived-commit rerun.

### Scope and resource interpretation

The reported timing boundary includes shared scaler fitting and transformation once per method, then the relevant PCA fit and score transformation. Dataset loading, subset selection, comparison metrics, and export are outside that boundary. The quantum-assisted fit includes classical covariance and matrix-exponential construction, circuit compilation, ideal statevector simulation, and sampled reconstruction; its simulator time is not quantum hardware time. Across the recorded circuits, compilation to the simulator’s $u$ and CX basis at optimization level zero produced depth 97 and 84 CX gates per circuit; these counts are not hardware-routed resources. The study reports actual shots and simulated circuit executions but did not measure memory. It did not evaluate resulting graphs, clustering quality, or quantum speedup. Further evaluation across sample subsets, feature selections, and noisy conditions would be needed before broader conclusions.
