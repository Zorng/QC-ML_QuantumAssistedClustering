# Traceability for the optimizer and noise results

The optimizer and initial noise runs were generated from QCluster-Lab commit `a9536e3b392e4213d6618e2740ec69db29a3bf17` with a clean working tree.
The v1 records carry source SHA-256 `672ed5a118d94eb60c2dd8dbcc439f1ede064717e55f3ffd93be6047219037ef`.
Environment: python 3.13.16, numpy 2.5.5, quantum-clustering 0.1.0, scikit-learn 1.9.1, scipy 1.18.1, threadpoolctl 3.8.0, pandas 3.1.1, matplotlib 3.11.2, pennylane 0.45.1.
Artifact paths below are relative to the QCluster-Lab root.

## Matched optimizer study (#48)

- Source: `notebooks/16_optimizer_comparison.ipynb` and `configs/optimizer_comparison.json`. File SHA-256 `62fdaaee3f3e4c9ad993f2dcc5af8ce28b505ba5e9b7a29f88f8b6bd2ea4abd0`.
- Saved study: `results/optimizer_comparison/evaluation-5d3346609a8847bbb919a343d7293204`. It contains the configuration snapshot, `attempts.csv`, `summary.csv`, `convergence.csv`, `budget_preflight.csv`, `exact_diagnostics.csv`, and `runs/<run-id>/record.json`.
- Table X uses `summary.csv` for group medians and `attempts.csv` for ranges, unused budgets, and termination reasons. The exact-expected-cost values reuse the probabilities obtained at final sampling. `exact_diagnostics.csv` accounts for 256 classical assignment evaluations per subset and zero circuit executions or shots. It lists both unconstrained and two-group minima. The report uses the two-group minimum.
- Figure X, `04_figures/convergence_ideal_finite_shot.png`, lays out the notebook's four resource axes in two rows using the finite-shot data in `convergence.csv`. Each trace comes from an attempt in the finite-shot rows below. The original finite-shot and exact-training plots are retained in the development results.

| Training | Subset seed | Repeat | COBYLA run ID | SPSA run ID | Adam run ID |
|---|---:|---:|---|---|---|
| Exact | 4801 | 1 | `run-03569070c326480ca1203b4584fda126` | `run-dd0087d794e841818d77fa3bb7fb8565` | `run-8e5efd575826425eab7d7029b863f6c1` |
| Exact | 4801 | 2 | `run-907d4180b65c4bb8ba67d43441043a9f` | `run-491dc7885a034e8faf7b5738817bc2e5` | `run-72081dbc7a144891ac5161e6529f2dd7` |
| Exact | 4802 | 1 | `run-e4e48cb90b2b4492a080cd570709ef55` | `run-47c13365b2c348869237fa14dc31cec8` | `run-5d6a2636085d423a874d4f9ac35f2581` |
| Exact | 4802 | 2 | `run-56ee6c9c73f74644b48e8d6ce11a9a67` | `run-098dcc06ecec490c884b2d1f212f89cf` | `run-640db81b95dc40b29829966a87c0b4b4` |
| Ideal finite shot | 4801 | 1 | `run-8a9d4145973f4621be69fc8f3cd2ce27` | `run-ae25b1201448495ba104bb988f37f0c1` | `run-311e6a7574234d84b516acc934f1af4f` |
| Ideal finite shot | 4801 | 2 | `run-90189c0347f1412ab96317b119634bf0` | `run-bc55a0b55836430fba554a08436c5797` | `run-0b40ef0ca23d457a983a932ddeb5b602` |
| Ideal finite shot | 4802 | 1 | `run-ad4b6dc60f324cdd8237174324322e9d` | `run-b14ae594c09b4952811521acf9d96aba` | `run-e200a2b0278c4eefb27ec343eb98e6bf` |
| Ideal finite shot | 4802 | 2 | `run-083c6126065046a0b27b658da4403afd` | `run-736ce71be96a40dbaffdba2bf890b861` | `run-d64d364b708e4500a7e189a071a38b99` |

## Frozen-angle noise study (#49)

- Source: `notebooks/17_noise_experiments.ipynb` and `configs/noise_experiments.json`. File SHA-256 `fed3ddda9de8a119aefd7d07d0bb3a406b9cb05b1aee9cb90a06998a22e93a71`.
- Saved study: `results/noise_experiments/study-3465b9ce96164db68af09d96ea7d4dab`. It contains the configuration snapshot, the fixture and WDBC attempt/summary CSV files, both plots, and `runs/<run-id>/record.json`.
- All nine WDBC runs share the frozen parameter source `run-8a9d4145973f4621be69fc8f3cd2ce27` from the #48 table. `QCLUSTER_NOISE_SOURCE_DIR` points Notebook 17 to the #48 study when reproducing WDBC. The four-wire fixture uses the angles in its config.
- Table X uses `fixture_summary.csv` and `wdbc_summary.csv`. Figure X, `04_figures/wdbc_expectations.png`, is the unmodified Notebook 17 export. The three dots per condition use the three WDBC measurement batches listed below.
- The transcribed `ibm_boston` readout data and the synthetic gate rates are in the configuration snapshot. Exact simulation, finite sampling, and the source of the frozen angles are recorded for each attempt.

| Circuit | Measurement root seed | Ideal run ID | Gate-only run ID | Readout-only run ID |
|---|---:|---|---|---|
| Four-qubit fixture | 4901 | `run-b25dd981c4ee40d38d743f2e7ea70a18` | `run-001a5f2a8f5244b8ad34ebd469d9637b` | `run-b2e8b3d90efd4de2939db50e751b8558` |
| Four-qubit fixture | 4902 | `run-a833a91514e94269a12515af6f0138e2` | `run-78ae315d3834480fbd6138059dc9fcea` | `run-c9f7ccc99d314c2dbc365d260e651136` |
| Four-qubit fixture | 4903 | `run-a5b48e921f264ad4acc5a8eee3473838` | `run-9fdeec51228641809803831e3244cb16` | `run-870f1fb1c0464dc1a73423964d311826` |
| Eight-qubit WDBC | 4901 | `run-f14f1aecee8f4e79b83b55a14a9ce379` | `run-5ea158995a384fcc820c830e47a5eb24` | `run-51bf925a4f454a088e4b57229f9747b7` |
| Eight-qubit WDBC | 4902 | `run-87e76d9cc3054a9f8699250fd87b6567` | `run-cb352265c43d43bf8a4111a09e42da28` | `run-038180bbe8df4c668d32cff96c7f9ad2` |
| Eight-qubit WDBC | 4903 | `run-23441d5e9c2e441a9b21fb208a7e8cbc` | `run-9d93c955a94d46d18b0cd6f9239de6f7` | `run-b87abca62d7f4c9ea111a708557a257d` |

## End-to-end benchmark (#40)

- Source: `notebooks/15_end_to_end_comparison.ipynb` and `configs/end_to_end_comparison.json`. File SHA-256 `9de7ec32d4832b1c9407ed1c70db359b43023a3f183792e32d8df3fd73d038b7`.
- The baseline evidence uses all 24 v1 records listed below. For each method, medians and extrema come from `metrics.silhouette.value`, `metrics.ari.value`, and `timing.end_to_end_seconds`. `resources.total` supplies the circuit and shot counts. The optimum check uses the notebook's `qaoa_objective_gap` on the saved graph.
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


## Zero-noise extrapolation follow-up

The verification summary is recorded in the development repository's `docs/zne_protocol.md`, introduced at commit `c6739ad470e0a7ac4ce9596f9861c2954525c918`, and specifies 30 paired seeds, equal total shot budgets, frozen angles, synthetic gate noise and no readout noise. The WDBC replay used source run `run-8a9d4145973f4621be69fc8f3cd2ce27`. The original follow-up study artifacts and study identifier were not available in this local checkout; the account above relies on the checked-in protocol's verification summary. Retain this limitation when incorporating the complete study evidence.

The readout snapshot was supplied in course slides titled “Chapter 5 Quantum Error and Noise”; Appendix A reproduces the image and the eight transcribed pairs. The author, institution, slide date and exact readout-calibration timestamp are unavailable. All 16 values match the recorded noise configuration.
