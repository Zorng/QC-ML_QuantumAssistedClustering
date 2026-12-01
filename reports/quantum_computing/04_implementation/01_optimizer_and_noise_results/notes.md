# Traceability for the optimizer and noise results

All cited runs were generated from QCluster-Lab commit `a9536e3b392e4213d6618e2740ec69db29a3bf17` with a clean working tree.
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
