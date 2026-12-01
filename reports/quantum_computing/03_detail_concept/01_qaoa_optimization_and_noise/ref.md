# References and verification

## farhi2014-qaoa

[1] E. Farhi, J. Goldstone, and S. Gutmann, “A quantum approximate optimization algorithm,” arXiv:1411.4028v1 [quant-ph], Nov. 2014. [Online]. Available: https://arxiv.org/abs/1411.4028

- Open arXiv record accessed Dec. 2, 2026. The introduction and Eqs. (1)–(10) in the linked manuscript define the alternating ansatz and expected objective.

## scipy-cobyla

[2] SciPy developers, “minimize(method='COBYLA'),” *SciPy documentation*. Accessed Dec. 2, 2026. [Online]. Available: https://docs.scipy.org/doc/scipy/reference/optimize.minimize-cobyla.html

- Open documentation. Method Options defines the evaluation limit and trust-region parameters. The related `fmin_cobyla` notes explain the linear approximation.

## spall1992-spsa

[3] J. C. Spall, “Multivariate stochastic approximation using a simultaneous perturbation gradient approximation,” *IEEE Trans. Autom. Control*, vol. 37, no. 3, pp. 332–341, Mar. 1992, doi: 10.1109/9.119632.

- Open full text and supporting locations are documented in the [literature review's source verification](../../02_literature_review/04_optimizers_and_noise/ref.md#spall1992-spsa). The [author's open overview](https://www.jhuapl.edu/SPSA/PDF-SPSA/Spall_An_Overview.PDF), accessed Dec. 2, 2026, independently confirms the paired objective measurements and gain schedules.

## kingma2015-adam

[4] D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2015. [Online]. Available: https://arxiv.org/abs/1412.6980

- Open arXiv record accessed Dec. 2, 2026. Algorithm 1 in the linked manuscript covers the two moment estimates, decay rates, and update.

## pennylane-adam-optimizer

[5] PennyLane developers, “AdamOptimizer,” *PennyLane 0.45.1 documentation*. Accessed Dec. 2, 2026. [Online]. Available: https://docs.pennylane.ai/en/stable/code/api/pennylane.AdamOptimizer.html

- Open documentation. The class description and `apply_grad` specify the supplied-gradient update.

## schuld2019-analytic-gradients

[6] M. Schuld, V. Bergholm, C. Gogolin, J. Izaac, and N. Killoran, “Evaluating analytic gradients on quantum hardware,” *Phys. Rev. A*, vol. 99, Art. no. 032331, 2019, doi: 10.1103/PhysRevA.99.032331.

- [Open author manuscript](https://arxiv.org/abs/1811.11184), accessed Dec. 2, 2026. The single-gate shift derivation supports the two-evaluation rule used with the project's chain rule.

## pennylane-measurements

[7] PennyLane developers, “Measurements,” *PennyLane documentation*. Accessed Dec. 2, 2026. [Online]. Available: https://docs.pennylane.ai/en/stable/introduction/measurements.html

- Open documentation. “Changing the number of shots” explains the exact and sampled simulator modes. The project draws its finite samples from the simulator probabilities using NumPy.

## pennylane-default-mixed

[8] PennyLane developers, “default_mixed,” *PennyLane 0.45.1 documentation*. Accessed Dec. 2, 2026. [Online]. Available: https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.default_mixed.html

- Open documentation. The device reference describes mixed-state simulation and its operation handling.

## pennylane-depolarizing-channel

[9] PennyLane developers, “DepolarizingChannel,” *PennyLane 0.45.1 documentation*. Accessed Dec. 2, 2026. [Online]. Available: https://docs.pennylane.ai/en/stable/code/api/pennylane.DepolarizingChannel.html

- Open documentation. The Kraus operators define the total error probability and equal allocation among the three Pauli errors.

## ibm-calibration-fields

[10] IBM, “View backend details,” *IBM Quantum documentation*. Accessed Dec. 2, 2026. [Online]. Available: https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/qpu-information

- Open documentation. “View instruction properties” defines `prob-meas0-prep1` and `prob-meas1-prep0`. The numerical values in this study come from the teacher-provided screenshot and are transcribed in `configs/noise_experiments.json` in QCluster-Lab.
