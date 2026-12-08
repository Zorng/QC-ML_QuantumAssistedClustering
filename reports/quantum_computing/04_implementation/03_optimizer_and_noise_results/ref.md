# References and verification

## qcluster-lab-five-method-benchmark

[1] QCluster-Lab contributors, “Final evaluation,” *QCluster-Lab*, notebook and experiment software, base commit `62bd1ee2847b2795a26eb3c09491229b9c04608b`, 2026. [Online]. Available: https://github.com/Zorng/QCluster-Lab/blob/62bd1ee2847b2795a26eb3c09491229b9c04608b/notebooks/19_final_evaluation.ipynb

- Verified against the saved study `review-4ac2403f2338490f80423cfeca10044f`. Notebook 19, Section 1, documents the benchmark. The [evidence notes](notes.md#five-method-wdbc-benchmark-notebook-19) identify the saved protocol, all 64 run records, and the training-resource aggregation. The recorded study used a dirty working tree at the base commit.

## qcluster-lab-noise-measurement-replay

[2] QCluster-Lab contributors, “Noise experiments,” *QCluster-Lab*, notebook and experiment software, commit `411f0a3e7661fedcf2c89339b4c74170694ab67c`, 2026. [Online]. Available: https://github.com/Zorng/QCluster-Lab/blob/411f0a3e7661fedcf2c89339b4c74170694ab67c/notebooks/17_noise_experiments.ipynb

- Verified against the original and replayed WDBC run records, bitstring count export, and histogram indexed in [notes.md](notes.md#wdbc-measurement-replay-notebook-17). The notebook revision contains the measurement replay and histogram code. The replay was recorded at base commit `62bd1ee2847b2795a26eb3c09491229b9c04608b` with local changes.

## qcluster-lab-development-source

Supplementary reading (not cited in report prose): QCluster-Lab contributors, *QCluster-Lab*, software and experiment notebooks, commit a9536e3b392e4213d6618e2740ec69db29a3bf17, 2026. [Online]. Available: https://github.com/Zorng/QCluster-Lab/tree/a9536e3b392e4213d6618e2740ec69db29a3bf17.

- Verified against the local Git checkout, the 24 optimizer records, and the 18 frozen-angle records. The notebooks, configuration snapshots, exports, and run IDs are indexed in [notes.md](notes.md).
