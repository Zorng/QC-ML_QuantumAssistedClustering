A classical optimization loop selects QAOA circuit angles; evaluation then compares the resulting partition with the classical baselines under a common protocol. The settings below describe a measured study, rather than mandatory settings for every run.

## Optimizer updates and their cost

Table X compares the update methods and their measured-study settings.

**Table X. QAOA optimizer behavior and settings in the matched study.**

| Optimizer | How it updates the angles | Settings and charged work |
|---|---|---|
| COBYLA | Fits a local linear model from objective values and searches within a trust region. SciPy performs the search without a supplied gradient [[1]](ref.md#scipy-cobyla). | Initial trust-region radius 0.5, tolerance $10^{-6}$, and at most 400 objective calls. Every call is charged. The adapter returns the best evaluated angles. |
| First-order SPSA | Simultaneous perturbation stochastic approximation moves all angles in a random direction and evaluates both signs to estimate a gradient [[2]](ref.md#spall1992-spsa). | Initial update and perturbation gains $a=c=0.1$, gain offset $A=5$, and decay exponents 0.602 and 0.101, respectively. One perturbation pair plus one monitoring evaluation costs three calls per update after the initial evaluation. |
| Adam | Uses running estimates of the gradient and its square to adapt the angle updates. PennyLane applies the supplied gradient with a fresh optimizer state per run [[3]](ref.md#kingma2015-adam). | Learning rate 0.05, moment decay rates 0.9 and 0.999, and numerical stabilizer $10^{-8}$. Each update charges all shifted circuit evaluations plus one monitoring call after the initial evaluation. |

For Adam, one shared angle can affect several gates. We shift one gate angle at a time by $+\frac{\pi}{2}$ and $-\frac{\pi}{2}$. Half the difference in expected cost gives a derivative with respect to that gate angle. The chain rule multiplies each derivative by the gate angle's dependence on the shared angle and sums the contributions. The eight-qubit, one-layer full graph has 28 two-qubit cost rotations and 8 mixer rotations, so one gradient takes $2(28+8)=72$ shifted evaluations. With one initial evaluation and one monitoring call per complete update, five updates take $1+5(72+1)=366$ evaluations [[4]](ref.md#schuld2019-analytic-gradients).

## Exact, finite-shot, and noisy simulation

An **exact ideal expectation** uses the full outcome probabilities from the ideal statevector simulator. A circuit execution computes that distribution, with zero sampled shots. An **ideal finite-shot estimate** uses a finite number of draws from those probabilities. One draw is one shot. Repeated batches can yield different sample means while the underlying ideal expectation stays fixed. A **noisy simulation** changes the distribution itself. Its exact probability expectation and finite-shot sample mean remain separate measurements.

For gate noise, PennyLane's density-matrix simulator propagates a mixed state through the gates and noise channels. Each logical Ising $ZZ$ rotation is executed as a controlled-NOT (CNOT), a target-wire $Z$ rotation, and a second CNOT. We apply a one-wire Pauli depolarizing channel with synthetic probability 0.002 after every executed one-qubit gate, including the initial Hadamards and the $Z$ rotations from decomposition. Each CNOT is followed by independent channels of probability 0.01 on its two wires. Each probability is the total chance of applying one of the three Pauli errors $X$, $Y$, or $Z$ with equal weights.

For readout noise, the circuit evolves ideally. Before sampling, a separate assignment model changes the probability of recording 0 when the intended bit is 1, or recording 1 when the intended bit is 0. We use the two directional probabilities from a teacher-provided `ibm_boston` calibration screenshot, assigning logical wire $i$ to screenshot row $i$. The calibration timestamp is unavailable. IBM's assignment probabilities can reflect preparation and measurement effects. We model them as independent errors at readout. All circuits run in simulation.

## Partition evaluation

Each method's assignment is checked for the required number of nonempty groups. Silhouette compares within-group and nearest other-group distances in a declared shared scoring space. Adjusted Rand index compares the assignment with diagnosis labels after clustering and is insensitive to swapping the group names [[5]](ref.md#scikit-learn-clustering-evaluation). Invalid partitions or unavailable scores retain their status and reason. The measured WDBC comparison uses scaled original features for headline Silhouette; a different fitting population must be recorded.
