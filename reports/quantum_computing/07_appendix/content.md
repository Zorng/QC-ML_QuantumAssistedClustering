## Appendix A. Readout calibration snapshot

Figure X reproduces the IBM Quantum `ibm_boston` calibration snapshot supplied in the course slides. The readout experiment uses only the two directional probabilities in Table X; the other displayed calibration fields are not inputs to the model.

![IBM Quantum ibm_boston calibration snapshot from course slides](07_figures/ibm-boston_calibration.png)

**Figure X.** IBM Quantum calibration snapshot reproduced from the course slides, “Chapter 5 Quantum Error and Noise” [[1]](ref.md#course-ch5-quantum-error-noise).

Table X lists $P(\text{record }0\mid\text{prepared }1)$ and $P(\text{record }1\mid\text{prepared }0)$ as decimal probabilities for the rows used in the simulation.

**Table X. Directional readout probabilities used in the experiments.**

| Logical wire and snapshot row | $P(0\mid1)$ | $P(1\mid0)$ |
| ---: | ---: | ---: |
| 0 | 0.00610 | 0.00830 |
| 1 | 0.00586 | 0.00391 |
| 2 | 0.02612 | 0.00830 |
| 3 | 0.00635 | 0.0007324 |
| 4 | 0.00513 | 0.00488 |
| 5 | 0.02124 | 0.00513 |
| 6 | 0.01270 | 0.00293 |
| 7 | 0.00952 | 0.00635 |

The four-qubit fixture uses rows 0–3; the eight-qubit WDBC simulation uses rows 0–7. Logical wire $i$ is associated with snapshot row $i$ as a modelling choice, not as a verified physical-qubit mapping. The simulation applies these values as independent readout errors; it is not a complete simulation of the IBM device. The snapshot reports a relative update time, but the exact readout-calibration timestamp is unavailable. The maintenance notice and the date shown for another calibration field do not establish that timestamp.

## Appendix B. Five-method clustering comparison records

The 270 runs without noise and 162 fixed-angle noise replays are grouped by scaling, representation, sample count, and subset seed. Each configuration has a five-row table for the runs without noise. The eight-sample configurations also have a three-row table for each noise condition. [Full results tables](extended_benchmark_table.md)

The detailed CSV identifies the run records and their ideal source runs. It includes training evaluations, shot counts, graph costs, reasons for unavailable scores, and final sampling times for comparing ideal and noisy QAOA. [Detailed CSV](extended_benchmark_runs.csv)
