# Traceability for the clustering results

All cited runs were generated from QCluster-Lab commit `a9536e3b392e4213d6618e2740ec69db29a3bf17` with a clean working tree.
The v1 records carry source SHA-256 `672ed5a118d94eb60c2dd8dbcc439f1ede064717e55f3ffd93be6047219037ef`.
Environment: python 3.13.16, numpy 2.5.5, quantum-clustering 0.1.0, scikit-learn 1.9.1, scipy 1.18.1, threadpoolctl 3.8.0, pandas 3.1.1, matplotlib 3.11.2, pennylane 0.45.1.
Artifact paths below are relative to the QCluster-Lab root.

## End-to-end benchmark (#40)

- Source: `notebooks/15_end_to_end_comparison.ipynb` and `configs/end_to_end_comparison.json`. File SHA-256 `9de7ec32d4832b1c9407ed1c70db359b43023a3f183792e32d8df3fd73d038b7`.
- Table X uses all 24 v1 records listed below. For each method, the table uses medians and extrema of `metrics.silhouette.value`, `metrics.ari.value`, and `timing.end_to_end_seconds`. `resources.total` supplies the circuit and shot counts. The optimum check uses the notebook's `qaoa_objective_gap` on the saved graph.
- Figure X, `04_figures/wdbc_clustering_scores.png`, is an export from these 24 records. Each of the eight lines pairs exactly the same subset seed across the three methods in both panels.
- Each run ID below resolves to `results/end_to_end_comparison/<run-id>/record.json` and its sibling exports.

| Subset seed | K-Means run ID | Spectral run ID | QAOA run ID |
|---:|---|---|---|
| 0 | `run-bce20c1966dd4166b95c699a22e8ecbb` | `run-40b020c2866c451cb14038cc90173bf4` | `run-f8378b8e2d004604b63daa6c1d750b3f` |
| 1 | `run-62e1bd27dd34456f96ffb190a7fba0e8` | `run-2cd0880839674b649487843a25fdb065` | `run-4605ed570d784409929327d6ca628aa9` |
| 2 | `run-02df7249d83d4450a5be8d222cfce60d` | `run-8f3f388991304f9c9420f3b8a825740c` | `run-e9e9b581d1b8446ca61219bd66f30288` |
| 3 | `run-83759c3976c84d4e9a30cc15d1054d49` | `run-a0699eb1f3014eaeb74c41ac7d6ca384` | `run-a0711b482b8d47fe861ce4c3a4735745` |
| 4 | `run-92ab97be6857401687b24338d36061e4` | `run-04dd6d7a899c4513a229e34bf554e059` | `run-56a2d3919c174ac1908a6d4231eb2eeb` |
| 5 | `run-6d911ea4aaa84008bf3e744b323df0e4` | `run-c03629d22156483693077f272770d770` | `run-cadcbf71edad425ea766154e36cc1387` |
| 6 | `run-831e3fa23ce44cb5b58a3d2b386340da` | `run-a19cbbc4f3624acd9aea07eb6112a72e` | `run-b618b301f69c4957b2c1b5eb00aaff3a` |
| 7 | `run-9f63a761c1df479fb76e7bc1223b391c` | `run-8a611d70fbca4a788bd1c539eeccdc1c` | `run-e052cd872aa7468f987b671f29239330` |

## Optimizer and noise findings in the ML report

- The discussion uses the same #48 and #49 run sets as the quantum report. See its [run index](../../../quantum_computing/04_implementation/01_optimizer_and_noise_results/notes.md) for the exact configurations, tables, and run IDs.
