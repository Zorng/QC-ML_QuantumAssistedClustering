# Traceability for the optimizer and noise results

The optimizer and initial noise runs were generated from QCluster-Lab commit `a9536e3b392e4213d6618e2740ec69db29a3bf17` with a clean working tree.
The v1 records carry source SHA-256 `672ed5a118d94eb60c2dd8dbcc439f1ede064717e55f3ffd93be6047219037ef`.
Environment: python 3.13.16, numpy 2.5.5, quantum-clustering 0.1.0, scikit-learn 1.9.1, scipy 1.18.1, threadpoolctl 3.8.0, pandas 3.1.1, matplotlib 3.11.2, pennylane 0.45.1.
Artifact paths below are relative to the QCluster-Lab root.

## Five-method clustering comparison (Notebook 23)

- Study directory `results/extended_benchmark/study-4ba90e5efaf0442c8810e1be7b441998`. The executed [Notebook 23](https://github.com/Zorng/QCluster-Lab/blob/5243f4ef9f7d01232e1cb1a418e2cb21660e4a90/notebooks/23_extended_benchmark.ipynb) and `configs/extended_benchmark.json` are available at development commit `5243f4ef9f7d01232e1cb1a418e2cb21660e4a90`. The study manifest records execution at base commit `510a3a2c2ae137d1f9e2f588716c171ab5858a14` with local changes and source SHA-256 `d589963a2e5cdbea929811b3e886254382a08cf400010cfdc330aee14b5ab1ad`. The execution used PennyLane 0.45.1, PennyLane-Lightning 0.45.0, NumPy 2.5.5, scikit-learn 1.9.1, SciPy 1.18.1, and Python 3.13.16.
- `study.json` contains the protocol snapshots, fitted representation diagnostics, versions, and completion counts. Its SHA-256 is `5c97907668ba9d73ca6ce279c7660786c20140493c44f1917c1daf71497082f5`. The input dataset SHA-256 is `d606af411f3e5be8a317a5a8b652b425aaf0ff38ca683d5327ffff94c3695f4a`.
- The attempt CSV in Appendix B is copied from `runs.csv`, whose original SHA-256 is `553144fa79462125776c19aa9f7df4cc4d66670b5df6be6873d5d37c1328864b`. The appendix tables group all 432 runs by configuration and execution condition. Each CSV run ID resolves to `runs/<run-id>/record.json` under the study directory. The CSV records the ideal source run ID for every noise replay and provides final sampling times for both the ideal runs and replays. [Attempt CSV](../../07_appendix/extended_benchmark_runs.csv) · [Appendix tables](../../07_appendix/extended_benchmark_table.md)
- The no-noise table groups rows with `condition=ideal` by sample size and method. Each group has 18 runs from three seeds, two scalings, and three representations. Silhouette, ARI, and `end_to_end_seconds` are summarized by the median of available values, with seconds converted to milliseconds. For ARI, only the eight-sample cases with seed 7 are unavailable (84 rows including replays). The shared eight-sample subset for that seed contains eight benign diagnoses, verified against the input data after selection.
- Paired noise summaries join each replay to its ideal source run. The cost statistic is the median of the absolute differences in `expected_graph_cost`. Timing uses `final_sampling_seconds` in all four conditions. Grouping agreement uses the canonical two-group bitstring. The change in selected-group frequency compares `selected_split_hits` across paired conditions.
- QAOA optimizer agreement compares canonical bitstrings within each common tuple of sample size, subset seed, scaling, and representation. Exact graph optimum counts use a `graph_cost_gap` of zero within $10^{-9}$. Classical PCA versus quantum-assisted PCA compares solver assignments on the same ordered IDs up to cluster-label permutation, giving 30/30, 23/30, and 17/30 identical groupings at 8, 12, and 16 samples.

## Five-method WDBC benchmark (Notebook 19)

- Study directory `results/final_evaluation/review-4ac2403f2338490f80423cfeca10044f`. Notebook `notebooks/19_final_evaluation.ipynb`, Section 1, and `src/quantum_clustering/final_evaluation.py` document the matched comparison.
- `source_runs.json` records base commit `62bd1ee2847b2795a26eb3c09491229b9c04608b`, a dirty working tree, and source SHA-256 `f430a20b8e6f05deeb72ae3cdad77b8c102038f8c32079a87772e4e386a91d19`.
- `matched_method_protocol.json` records subset seeds 4801, 4802, 4803, 4808, 4811, 4812, 4816, and 4817 and the two QAOA seed pairs. Its SHA-256 is `39df0c580eac8d76f4ace322d56bc6ab5912399de55d8289842f31f64844f5d8`.
- `matched_method_attempts.csv` identifies all 64 `matched_runs/<run-id>/record.json` files. The benchmark uses `matched_method_summary.csv`, SHA-256 `3fff54def049aba79ee33710878381a3226515bfa116f2d0b50052d6c801081f`, for outcomes, scores, and timing. The training evaluations and shots were calculated separately as medians of `resources.training` across the 16 saved records for each optimizer. The resulting pairs are 43 and 11,008 for COBYLA, 400 and 102,400 for SPSA, and 366 and 93,696 for Adam.
- `04_figures/wdbc_five_method_benchmark.png` is the first embedded plot in the `matched-benchmark-bars` cell of Notebook 19 at `411f0a3e7661fedcf2c89339b4c74170694ab67c`. Its labels match the summary export, with end-to-end times converted from seconds to milliseconds.
- `04_figures/wdbc_optimizer_training_work.png` is the second embedded plot in the `matched-benchmark-bars` cell of Notebook 19 at `411f0a3e7661fedcf2c89339b4c74170694ab67c`. Its labels were checked against the 48 raw training records. Those records give 37–49 evaluations for COBYLA, 133 gradient estimates per SPSA run, and five gradients per Adam run.

## Historical two-subset optimizer study (#48)

- Source: `notebooks/16_optimizer_comparison.ipynb` and `configs/optimizer_comparison.json`. File SHA-256 `62fdaaee3f3e4c9ad993f2dcc5af8ce28b505ba5e9b7a29f88f8b6bd2ea4abd0`.
- Saved study: `results/optimizer_comparison/evaluation-5d3346609a8847bbb919a343d7293204`. It contains the configuration snapshot, `attempts.csv`, `summary.csv`, `convergence.csv`, `budget_preflight.csv`, `exact_diagnostics.csv`, and `runs/<run-id>/record.json`.
- The historical results use `summary.csv` for group medians and `attempts.csv` for ranges, unused budgets, and termination reasons. The six groups shared median Silhouette 0.255 and median ARI 0.500. COBYLA's median evaluation counts were 101 under exact training and 40 under finite-shot training. The exact-expected-cost values reuse the probabilities obtained at final sampling. `exact_diagnostics.csv` accounts for 256 classical assignment evaluations per subset and zero circuit executions or shots, and lists unconstrained and two-group minima.
- The archived `04_figures/convergence_ideal_finite_shot.png` shows the notebook's four resource axes in two rows using the finite-shot data in `convergence.csv`. The original finite-shot and exact-training plots are retained in the development results.

| Training | Optimizer | Exact expectation, median [min, max] | Median evaluations / circuits | Median training shots | Median optimizer seconds |
|---|---|---:|---:|---:|---:|
| Exact | COBYLA | 9.039 [8.884, 9.195] | 101 / 101 | 0 | 0.333 |
| Exact | SPSA | 9.068 [8.886, 9.199] | 400 / 400 | 0 | 0.976 |
| Exact | Adam | 10.035 [9.897, 10.172] | 366 / 366 | 0 | 0.867 |
| Ideal finite shot | COBYLA | 9.240 [8.940, 9.915] | 40 / 40 | 10,240 | 0.137 |
| Ideal finite shot | SPSA | 9.046 [8.889, 9.200] | 400 / 400 | 102,400 | 0.991 |
| Ideal finite shot | Adam | 10.031 [9.893, 10.168] | 366 / 366 | 93,696 | 0.879 |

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

## WDBC measurement replay (Notebook 17)

- Study directory `results/noise_experiments/study-40bc6634519a4c20829b8894a1da1930`. The replay records reproduce the sample IDs, graph weights, angles, noise settings, final sampling seeds, and selected grouping of the nine original WDBC runs above. The cost and timing table uses the original records.
- `wdbc_bitstring_counts_seed_4901.csv`, SHA-256 `a580a7cd26c0b0eb3e1639f84956797b835aa79f33c7dfc02622981e654aaa16`, contains the counts for all observed bitstrings in the three measurement batches for seed 4901. Each condition sums to 1,024 shots. The replay record IDs are `run-090514ece0c04626899dcdb8df156e12` (ideal), `run-b0fb9eda42a54117a9ee0c193828ce5a` (gate only), and `run-be62206ee45345879b4e5819ebca14aa` (readout only).
- `04_figures/wdbc_final_measurement_counts.png` is the unchanged Notebook 17 histogram export `wdbc_bitstring_counts_seed_4901.png`, SHA-256 `c566846f76dec7815295fed794fc5ccac7d4cb6878ee82daaac2cde556f41ef3`. The highlighted grouping is `00110100` with its complement `11001011`. The respective counts are 3 and 4 for ideal, 3 and 3 for gate only, and 2 and 2 for readout only.

## Historical end-to-end benchmark (#40)

- Source: `notebooks/15_end_to_end_comparison.ipynb` and `configs/end_to_end_comparison.json`. File SHA-256 `9de7ec32d4832b1c9407ed1c70db359b43023a3f183792e32d8df3fd73d038b7`.
- The earlier 12-sample benchmark used all 24 v1 records listed below. Its medians and extrema came from `metrics.silhouette.value`, `metrics.ari.value`, and `timing.end_to_end_seconds`. `resources.total` supplies the circuit and shot counts. The optimum check used the notebook's `qaoa_objective_gap` on the saved graph.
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
