# References and verification

## scipy-cobyla

[1] SciPy developers, “minimize(method='COBYLA'),” *SciPy Documentation*. [Online]. Available: https://docs.scipy.org/doc/scipy/reference/optimize.minimize-cobyla.html. [Accessed: Nov. 22, 2026].

- Open documentation. Method Options defines the evaluation limit and trust-region parameters. The related `fmin_cobyla` notes explain the linear approximation.

## spall1992-spsa

[2] J. C. Spall, “Multivariate stochastic approximation using a simultaneous perturbation gradient approximation,” *IEEE Transactions on Automatic Control*, vol. 37, no. 3, pp. 332–341, Mar. 1992, doi: [10.1109/9.119632](https://doi.org/10.1109/9.119632). [Online]. Available: [open full text](https://www.jhuapl.edu/spsa/pdf-spsa/spall_tac92.pdf). [Online]. Available: [open full text](https://www.jhuapl.edu/spsa/pdf-spsa/spall_tac92.pdf). [Online]. Available: [open full text](https://www.jhuapl.edu/spsa/pdf-spsa/spall_tac92.pdf). [Online]. Available: [open full text](https://www.jhuapl.edu/spsa/pdf-spsa/spall_tac92.pdf).

- Open full text and supporting locations are documented in the [literature review's source verification](../../02_literature_review/04_optimizers_and_noise/ref.md#spall1992-spsa). The [author's open overview](https://www.jhuapl.edu/SPSA/PDF-SPSA/Spall_An_Overview.PDF), accessed Dec. 2, 2026, independently confirms the paired objective measurements and gain schedules.

## kingma2015-adam

[3] D. P. Kingma and J. L. Ba, “Adam: A method for stochastic optimization,” in *Proc. 3rd Int. Conf. Learn. Represent. (ICLR)*, San Diego, CA, USA, 2015. [Online]. Available: https://arxiv.org/abs/1412.6980.

- Open arXiv record accessed Dec. 2, 2026. Algorithm 1 in the linked manuscript covers the two moment estimates, decay rates, and update.

## pennylane-adam-optimizer

Supplementary reading (not cited in report prose): PennyLane developers, “AdamOptimizer,” *PennyLane Documentation*. [Online]. Available: https://docs.pennylane.ai/en/stable/code/api/pennylane.AdamOptimizer.html. [Accessed: Nov. 27, 2026].

- Open documentation. The class description and `apply_grad` specify the supplied-gradient update.

## schuld2019-analytic-gradients

[4] M. Schuld, V. Bergholm, C. Gogolin, J. Izaac, and N. Killoran, “Evaluating analytic gradients on quantum hardware,” *Phys. Rev. A*, vol. 99, Art. no. 032331, 2019, doi: 10.1103/PhysRevA.99.032331. [Online]. Available: [open full text](https://arxiv.org/pdf/1811.11184).

- [Open author manuscript](https://arxiv.org/abs/1811.11184), accessed Dec. 2, 2026. The single-gate shift derivation supports the two-evaluation rule used with the project's chain rule.

## pennylane-measurements

Supplementary reading (not cited in report prose): PennyLane developers, “Measurements,” *PennyLane Documentation*. [Online]. Available: https://docs.pennylane.ai/en/stable/introduction/measurements.html. [Accessed: Nov. 22, 2026].

- Open documentation. “Changing the number of shots” explains the exact and sampled simulator modes. The project draws its finite samples from the simulator probabilities using NumPy.

## pennylane-default-mixed-module-module-module-module-module

Supplementary reading (not cited in report prose): PennyLane developers, “default_mixed,” *PennyLane 0.45.1 documentation*. [Online]. Available: https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.default_mixed.html. [Accessed: Dec. 2, 2026].

- Open documentation. The device reference describes mixed-state simulation and its operation handling.

## pennylane-depolarizing-channel

Supplementary reading (not cited in report prose): PennyLane developers, “DepolarizingChannel,” *PennyLane 0.45.1 documentation*. [Online]. Available: https://docs.pennylane.ai/en/stable/code/api/pennylane.DepolarizingChannel.html. [Accessed: Dec. 2, 2026].

- Open documentation. The Kraus operators define the total error probability and equal allocation among the three Pauli errors.

## ibm-calibration-fields

Supplementary reading (not cited in report prose): IBM, “View backend details,” *IBM Quantum documentation*. [Online]. Available: https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/qpu-information. [Accessed: Dec. 2, 2026].

- Open documentation. “View instruction properties” defines `prob-meas0-prep1` and `prob-meas1-prep0`. The numerical values in this study come from the teacher-provided screenshot and are transcribed in `configs/noise_experiments.json` in QCluster-Lab.

## scikit-learn-clustering-evaluation

[5] Scikit-learn developers, “Clustering performance evaluation,” *scikit-learn 1.9.1 documentation*. [Online]. Available: https://scikit-learn.org/stable/modules/clustering.html#clustering-performance-evaluation. [Accessed: Dec. 3, 2026].

- The official guide's Rand-index and Silhouette sections define both measures. The API pages below remain supplementary references.

