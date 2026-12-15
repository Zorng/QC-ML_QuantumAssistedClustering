# Five-method clustering comparison on WDBC

Each row is one run. **Time to partition** covers preprocessing through clustering for the no-noise runs. Use **Final QAOA sampling and decoding** to compare timing across QAOA noise conditions. The noise runs reuse angles from the matching ideal simulation.

An em dash indicates an inapplicable or missing time. ARI is unavailable when the subset contains only one diagnosis class. See the [detailed run CSV](extended_benchmark_runs.csv) for missing-score reasons, training work, and exact-optimum diagnostics.

| Feature scaling | Representation | Samples | Subset seed | Clustering method | Execution condition | Silhouette | Adjusted Rand Index (ARI) | Time to partition (ms) | Final QAOA sampling and decoding (ms) | Status |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---|
| Z-score | No PCA | 8 | 7 | K-Means | Classical | 0.264 | Unavailable | 27.58 | — | Completed |
| Z-score | No PCA | 8 | 7 | Spectral clustering | Classical | 0.196 | Unavailable | 8.49 | — | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.155 | Unavailable | 174.32 | 4.99 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate noise | 0.155 | Unavailable | — | 1382.37 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with COBYLA | Readout noise | 0.155 | Unavailable | — | 5.65 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.155 | Unavailable | — | 1351.21 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.155 | Unavailable | 947.73 | 3.79 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate noise | 0.155 | Unavailable | — | 1374.60 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with SPSA | Readout noise | 0.155 | Unavailable | — | 4.01 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate + readout noise | 0.155 | Unavailable | — | 1420.43 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.155 | Unavailable | 965.69 | 4.03 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with Adam | Depolarizing gate noise | 0.155 | Unavailable | — | 1445.14 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with Adam | Readout noise | 0.155 | Unavailable | — | 4.04 | Completed |
| Z-score | No PCA | 8 | 7 | QAOA with Adam | Depolarizing gate + readout noise | 0.155 | Unavailable | — | 1324.44 | Completed |
| Z-score | No PCA | 8 | 42 | K-Means | Classical | 0.491 | 1.000 | 7.41 | — | Completed |
| Z-score | No PCA | 8 | 42 | Spectral clustering | Classical | 0.491 | 1.000 | 11.41 | — | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.305 | 0.505 | 190.17 | 5.10 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate noise | 0.305 | 0.505 | — | 1356.48 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with COBYLA | Readout noise | 0.305 | 0.505 | — | 4.50 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.305 | 0.505 | — | 1381.23 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.305 | 0.505 | 1267.14 | 6.13 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate noise | 0.305 | 0.505 | — | 1424.45 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with SPSA | Readout noise | 0.305 | 0.505 | — | 3.93 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate + readout noise | 0.305 | 0.505 | — | 1404.94 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.305 | 0.505 | 945.27 | 7.00 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with Adam | Depolarizing gate noise | 0.305 | 0.505 | — | 1423.61 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with Adam | Readout noise | 0.305 | 0.505 | — | 4.03 | Completed |
| Z-score | No PCA | 8 | 42 | QAOA with Adam | Depolarizing gate + readout noise | 0.305 | 0.505 | — | 1363.42 | Completed |
| Z-score | No PCA | 8 | 101 | K-Means | Classical | 0.445 | 0.462 | 7.53 | — | Completed |
| Z-score | No PCA | 8 | 101 | Spectral clustering | Classical | 0.146 | 0.160 | 9.97 | — | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.229 | 0.505 | 168.61 | 4.29 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate noise | 0.229 | 0.505 | — | 1494.71 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with COBYLA | Readout noise | 0.229 | 0.505 | — | 4.16 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1365.07 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.229 | 0.505 | 1038.54 | 4.90 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate noise | 0.229 | 0.505 | — | 1543.17 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with SPSA | Readout noise | 0.229 | 0.505 | — | 4.06 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1480.48 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.229 | 0.505 | 971.94 | 3.84 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with Adam | Depolarizing gate noise | 0.229 | 0.505 | — | 1493.51 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with Adam | Readout noise | 0.229 | 0.505 | — | 4.59 | Completed |
| Z-score | No PCA | 8 | 101 | QAOA with Adam | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1395.31 | Completed |
| Z-score | No PCA | 12 | 7 | K-Means | Classical | 0.454 | 1.000 | 8.70 | — | Completed |
| Z-score | No PCA | 12 | 7 | Spectral clustering | Classical | 0.328 | 0.641 | 11.39 | — | Completed |
| Z-score | No PCA | 12 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.194 | 0.387 | 266.37 | 10.82 | Completed |
| Z-score | No PCA | 12 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.206 | 0.387 | 1828.75 | 10.34 | Completed |
| Z-score | No PCA | 12 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.194 | 0.387 | 1396.45 | 12.23 | Completed |
| Z-score | No PCA | 12 | 42 | K-Means | Classical | 0.414 | 1.000 | 8.17 | — | Completed |
| Z-score | No PCA | 12 | 42 | Spectral clustering | Classical | 0.414 | 1.000 | 11.44 | — | Completed |
| Z-score | No PCA | 12 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.414 | 1.000 | 266.29 | 12.93 | Completed |
| Z-score | No PCA | 12 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.414 | 1.000 | 1938.27 | 15.05 | Completed |
| Z-score | No PCA | 12 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.371 | 0.665 | 1385.53 | 14.39 | Completed |
| Z-score | No PCA | 12 | 101 | K-Means | Classical | 0.494 | 0.548 | 8.04 | — | Completed |
| Z-score | No PCA | 12 | 101 | Spectral clustering | Classical | 0.244 | 0.387 | 13.51 | — | Completed |
| Z-score | No PCA | 12 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.225 | 0.387 | 258.18 | 10.99 | Completed |
| Z-score | No PCA | 12 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.183 | 0.201 | 1970.17 | 10.43 | Completed |
| Z-score | No PCA | 12 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.221 | 0.387 | 1437.97 | 11.69 | Completed |
| Z-score | No PCA | 16 | 7 | K-Means | Classical | 0.512 | -0.085 | 9.45 | — | Completed |
| Z-score | No PCA | 16 | 7 | Spectral clustering | Classical | 0.179 | 0.519 | 11.26 | — | Completed |
| Z-score | No PCA | 16 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.268 | 0.519 | 1025.45 | 26.66 | Completed |
| Z-score | No PCA | 16 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.198 | 0.350 | 7219.65 | 32.85 | Completed |
| Z-score | No PCA | 16 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.189 | 0.350 | 4781.45 | 25.88 | Completed |
| Z-score | No PCA | 16 | 42 | K-Means | Classical | 0.340 | 0.749 | 10.00 | — | Completed |
| Z-score | No PCA | 16 | 42 | Spectral clustering | Classical | 0.340 | 0.749 | 9.77 | — | Completed |
| Z-score | No PCA | 16 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.313 | 0.531 | 949.59 | 26.99 | Completed |
| Z-score | No PCA | 16 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.339 | 1.000 | 7157.94 | 34.58 | Completed |
| Z-score | No PCA | 16 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.194 | 0.196 | 5005.33 | 35.15 | Completed |
| Z-score | No PCA | 16 | 101 | K-Means | Classical | 0.434 | 0.320 | 10.38 | — | Completed |
| Z-score | No PCA | 16 | 101 | Spectral clustering | Classical | 0.298 | 1.000 | 9.26 | — | Completed |
| Z-score | No PCA | 16 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.201 | 0.535 | 864.52 | 27.87 | Completed |
| Z-score | No PCA | 16 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.208 | 0.535 | 7058.75 | 24.52 | Completed |
| Z-score | No PCA | 16 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.187 | 0.350 | 4846.40 | 24.16 | Completed |
| Z-score | Classical PCA | 8 | 7 | K-Means | Classical | 0.264 | Unavailable | 9.18 | — | Completed |
| Z-score | Classical PCA | 8 | 7 | Spectral clustering | Classical | 0.264 | Unavailable | 10.02 | — | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.151 | Unavailable | 146.41 | 4.25 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate noise | 0.151 | Unavailable | — | 1365.57 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with COBYLA | Readout noise | 0.151 | Unavailable | — | 8.45 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1356.59 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.151 | Unavailable | 1036.53 | 3.93 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate noise | 0.151 | Unavailable | — | 1570.74 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with SPSA | Readout noise | 0.151 | Unavailable | — | 4.36 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1394.74 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.151 | Unavailable | 898.05 | 4.55 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with Adam | Depolarizing gate noise | 0.151 | Unavailable | — | 1395.20 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with Adam | Readout noise | 0.151 | Unavailable | — | 3.82 | Completed |
| Z-score | Classical PCA | 8 | 7 | QAOA with Adam | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1326.34 | Completed |
| Z-score | Classical PCA | 8 | 42 | K-Means | Classical | 0.491 | 1.000 | 9.05 | — | Completed |
| Z-score | Classical PCA | 8 | 42 | Spectral clustering | Classical | 0.491 | 1.000 | 9.80 | — | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.491 | 1.000 | 168.87 | 3.94 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate noise | 0.491 | 1.000 | — | 1350.26 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with COBYLA | Readout noise | 0.491 | 1.000 | — | 6.75 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1516.52 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.491 | 1.000 | 1067.69 | 5.10 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate noise | 0.491 | 1.000 | — | 1423.78 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with SPSA | Readout noise | 0.491 | 1.000 | — | 3.80 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1340.83 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.491 | 1.000 | 912.20 | 4.03 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with Adam | Depolarizing gate noise | 0.491 | 1.000 | — | 1349.64 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with Adam | Readout noise | 0.491 | 1.000 | — | 4.01 | Completed |
| Z-score | Classical PCA | 8 | 42 | QAOA with Adam | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1308.63 | Completed |
| Z-score | Classical PCA | 8 | 101 | K-Means | Classical | 0.445 | 0.462 | 9.55 | — | Completed |
| Z-score | Classical PCA | 8 | 101 | Spectral clustering | Classical | 0.229 | 0.505 | 9.77 | — | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.229 | 0.505 | 161.25 | 4.28 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate noise | 0.229 | 0.505 | — | 1422.16 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with COBYLA | Readout noise | 0.229 | 0.505 | — | 5.64 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1438.29 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.229 | 0.505 | 1078.53 | 3.59 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate noise | 0.229 | 0.505 | — | 1477.21 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with SPSA | Readout noise | 0.229 | 0.505 | — | 4.36 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1424.58 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.229 | 0.505 | 988.14 | 4.55 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with Adam | Depolarizing gate noise | 0.229 | 0.505 | — | 1338.41 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with Adam | Readout noise | 0.229 | 0.505 | — | 3.96 | Completed |
| Z-score | Classical PCA | 8 | 101 | QAOA with Adam | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1318.76 | Completed |
| Z-score | Classical PCA | 12 | 7 | K-Means | Classical | 0.479 | 0.548 | 9.11 | — | Completed |
| Z-score | Classical PCA | 12 | 7 | Spectral clustering | Classical | 0.091 | 0.064 | 9.88 | — | Completed |
| Z-score | Classical PCA | 12 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.130 | -0.036 | 239.27 | 11.04 | Completed |
| Z-score | Classical PCA | 12 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.130 | -0.036 | 1879.90 | 11.31 | Completed |
| Z-score | Classical PCA | 12 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.194 | 0.387 | 1360.73 | 12.90 | Completed |
| Z-score | Classical PCA | 12 | 42 | K-Means | Classical | 0.414 | 1.000 | 11.45 | — | Completed |
| Z-score | Classical PCA | 12 | 42 | Spectral clustering | Classical | 0.414 | 1.000 | 16.41 | — | Completed |
| Z-score | Classical PCA | 12 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.414 | 1.000 | 251.27 | 10.19 | Completed |
| Z-score | Classical PCA | 12 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.414 | 1.000 | 1774.39 | 9.79 | Completed |
| Z-score | Classical PCA | 12 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.317 | 0.665 | 1292.20 | 10.89 | Completed |
| Z-score | Classical PCA | 12 | 101 | K-Means | Classical | 0.494 | 0.548 | 17.81 | — | Completed |
| Z-score | Classical PCA | 12 | 101 | Spectral clustering | Classical | 0.291 | 0.641 | 10.12 | — | Completed |
| Z-score | Classical PCA | 12 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.201 | 0.387 | 215.84 | 12.01 | Completed |
| Z-score | Classical PCA | 12 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.201 | 0.387 | 1693.76 | 11.59 | Completed |
| Z-score | Classical PCA | 12 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.122 | 0.201 | 1369.61 | 13.01 | Completed |
| Z-score | Classical PCA | 16 | 7 | K-Means | Classical | 0.316 | 1.000 | 10.21 | — | Completed |
| Z-score | Classical PCA | 16 | 7 | Spectral clustering | Classical | 0.237 | 0.731 | 11.18 | — | Completed |
| Z-score | Classical PCA | 16 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.268 | 0.519 | 924.64 | 38.52 | Completed |
| Z-score | Classical PCA | 16 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.182 | 0.350 | 7045.41 | 24.93 | Completed |
| Z-score | Classical PCA | 16 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.220 | 0.176 | 4739.15 | 35.46 | Completed |
| Z-score | Classical PCA | 16 | 42 | K-Means | Classical | 0.340 | 0.749 | 10.49 | — | Completed |
| Z-score | Classical PCA | 16 | 42 | Spectral clustering | Classical | 0.340 | 0.749 | 10.87 | — | Completed |
| Z-score | Classical PCA | 16 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.340 | 0.749 | 894.60 | 29.25 | Completed |
| Z-score | Classical PCA | 16 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.340 | 0.749 | 6857.78 | 27.80 | Completed |
| Z-score | Classical PCA | 16 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.209 | 0.348 | 4813.77 | 36.99 | Completed |
| Z-score | Classical PCA | 16 | 101 | K-Means | Classical | 0.346 | 0.746 | 14.86 | — | Completed |
| Z-score | Classical PCA | 16 | 101 | Spectral clustering | Classical | 0.246 | 0.750 | 13.40 | — | Completed |
| Z-score | Classical PCA | 16 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.223 | 0.750 | 830.98 | 24.75 | Completed |
| Z-score | Classical PCA | 16 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.246 | 0.750 | 6967.95 | 23.56 | Completed |
| Z-score | Classical PCA | 16 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.204 | 0.750 | 4871.77 | 25.37 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | K-Means | Classical | 0.264 | Unavailable | 576.29 | — | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | Spectral clustering | Classical | 0.264 | Unavailable | 579.09 | — | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.151 | Unavailable | 726.48 | 4.22 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate noise | 0.151 | Unavailable | — | 1299.50 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Readout noise | 0.151 | Unavailable | — | 4.37 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1513.83 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.151 | Unavailable | 1624.77 | 3.84 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate noise | 0.151 | Unavailable | — | 1545.39 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Readout noise | 0.151 | Unavailable | — | 5.53 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1439.50 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.151 | Unavailable | 1488.22 | 5.33 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Depolarizing gate noise | 0.151 | Unavailable | — | 1331.51 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Readout noise | 0.151 | Unavailable | — | 4.52 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1430.63 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | K-Means | Classical | 0.491 | 1.000 | 576.23 | — | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | Spectral clustering | Classical | 0.491 | 1.000 | 577.56 | — | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.491 | 1.000 | 733.40 | 3.74 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate noise | 0.491 | 1.000 | — | 1385.72 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Readout noise | 0.491 | 1.000 | — | 4.97 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1439.49 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.491 | 1.000 | 1564.32 | 3.90 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate noise | 0.491 | 1.000 | — | 1415.91 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Readout noise | 0.491 | 1.000 | — | 4.22 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1363.14 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.491 | 1.000 | 1454.88 | 4.52 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Depolarizing gate noise | 0.491 | 1.000 | — | 1329.16 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Readout noise | 0.491 | 1.000 | — | 5.36 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1393.24 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | K-Means | Classical | 0.445 | 0.462 | 577.34 | — | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | Spectral clustering | Classical | 0.229 | 0.505 | 578.48 | — | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.229 | 0.505 | 756.32 | 3.14 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate noise | 0.229 | 0.505 | — | 1586.63 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Readout noise | 0.229 | 0.505 | — | 5.03 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1567.08 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.229 | 0.505 | 1603.45 | 5.73 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate noise | 0.229 | 0.505 | — | 1597.92 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Readout noise | 0.229 | 0.505 | — | 5.70 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1557.11 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.229 | 0.505 | 2872.35 | 5.31 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Depolarizing gate noise | 0.229 | 0.505 | — | 1317.26 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Readout noise | 0.229 | 0.505 | — | 4.97 | Completed |
| Z-score | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1273.94 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 7 | K-Means | Classical | 0.479 | 0.548 | 577.49 | — | Completed |
| Z-score | Quantum-assisted PCA | 12 | 7 | Spectral clustering | Classical | 0.328 | 0.641 | 577.24 | — | Completed |
| Z-score | Quantum-assisted PCA | 12 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.130 | -0.036 | 875.24 | 15.38 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.130 | -0.036 | 2461.16 | 9.75 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.194 | 0.387 | 1929.55 | 13.65 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 42 | K-Means | Classical | 0.414 | 1.000 | 578.19 | — | Completed |
| Z-score | Quantum-assisted PCA | 12 | 42 | Spectral clustering | Classical | 0.414 | 1.000 | 579.07 | — | Completed |
| Z-score | Quantum-assisted PCA | 12 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.414 | 1.000 | 800.85 | 11.40 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.414 | 1.000 | 2244.41 | 9.49 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.317 | 0.665 | 1910.33 | 11.98 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 101 | K-Means | Classical | 0.494 | 0.548 | 579.38 | — | Completed |
| Z-score | Quantum-assisted PCA | 12 | 101 | Spectral clustering | Classical | 0.291 | 0.641 | 577.25 | — | Completed |
| Z-score | Quantum-assisted PCA | 12 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.201 | 0.387 | 828.96 | 12.29 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.201 | 0.387 | 2238.97 | 9.54 | Completed |
| Z-score | Quantum-assisted PCA | 12 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.103 | 0.201 | 1842.61 | 10.94 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 7 | K-Means | Classical | 0.316 | 1.000 | 576.48 | — | Completed |
| Z-score | Quantum-assisted PCA | 16 | 7 | Spectral clustering | Classical | 0.237 | 0.731 | 583.04 | — | Completed |
| Z-score | Quantum-assisted PCA | 16 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.261 | 0.519 | 1507.65 | 26.80 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.261 | 0.519 | 7325.96 | 28.90 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.096 | -0.050 | 5482.51 | 38.49 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 42 | K-Means | Classical | 0.340 | 0.749 | 576.74 | — | Completed |
| Z-score | Quantum-assisted PCA | 16 | 42 | Spectral clustering | Classical | 0.340 | 0.749 | 577.08 | — | Completed |
| Z-score | Quantum-assisted PCA | 16 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.340 | 0.749 | 1381.04 | 23.76 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.340 | 0.749 | 7465.93 | 30.70 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.149 | 0.531 | 5452.57 | 39.74 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 101 | K-Means | Classical | 0.346 | 0.746 | 576.44 | — | Completed |
| Z-score | Quantum-assisted PCA | 16 | 101 | Spectral clustering | Classical | 0.246 | 0.750 | 576.95 | — | Completed |
| Z-score | Quantum-assisted PCA | 16 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.246 | 0.750 | 1593.93 | 61.64 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.298 | 1.000 | 10234.54 | 38.56 | Completed |
| Z-score | Quantum-assisted PCA | 16 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.247 | 0.530 | 8956.30 | 40.16 | Completed |
| Centered range | No PCA | 8 | 7 | K-Means | Classical | 0.178 | Unavailable | 15.50 | — | Completed |
| Centered range | No PCA | 8 | 7 | Spectral clustering | Classical | 0.155 | Unavailable | 14.15 | — | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.155 | Unavailable | 333.18 | 8.86 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate noise | 0.155 | Unavailable | — | 2379.69 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with COBYLA | Readout noise | 0.155 | Unavailable | — | 8.61 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.155 | Unavailable | — | 2275.50 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.155 | Unavailable | 1535.88 | 6.98 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate noise | 0.155 | Unavailable | — | 2166.81 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with SPSA | Readout noise | 0.155 | Unavailable | — | 7.26 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate + readout noise | 0.155 | Unavailable | — | 2326.81 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.155 | Unavailable | 1482.24 | 7.34 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with Adam | Depolarizing gate noise | 0.155 | Unavailable | — | 2212.91 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with Adam | Readout noise | 0.155 | Unavailable | — | 6.53 | Completed |
| Centered range | No PCA | 8 | 7 | QAOA with Adam | Depolarizing gate + readout noise | 0.155 | Unavailable | — | 2317.66 | Completed |
| Centered range | No PCA | 8 | 42 | K-Means | Classical | 0.491 | 1.000 | 12.54 | — | Completed |
| Centered range | No PCA | 8 | 42 | Spectral clustering | Classical | 0.491 | 1.000 | 12.07 | — | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.305 | 0.505 | 227.78 | 6.70 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate noise | 0.305 | 0.505 | — | 2200.83 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with COBYLA | Readout noise | 0.305 | 0.505 | — | 7.52 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.305 | 0.505 | — | 2283.81 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.305 | 0.505 | 1523.37 | 6.95 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate noise | 0.305 | 0.505 | — | 2230.64 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with SPSA | Readout noise | 0.305 | 0.505 | — | 5.77 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate + readout noise | 0.305 | 0.505 | — | 2262.18 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.305 | 0.505 | 1354.94 | 5.85 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with Adam | Depolarizing gate noise | 0.305 | 0.505 | — | 2112.16 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with Adam | Readout noise | 0.305 | 0.505 | — | 9.23 | Completed |
| Centered range | No PCA | 8 | 42 | QAOA with Adam | Depolarizing gate + readout noise | 0.305 | 0.505 | — | 2292.75 | Completed |
| Centered range | No PCA | 8 | 101 | K-Means | Classical | 0.445 | 0.462 | 13.56 | — | Completed |
| Centered range | No PCA | 8 | 101 | Spectral clustering | Classical | 0.327 | 1.000 | 15.55 | — | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.229 | 0.505 | 227.54 | 5.62 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate noise | 0.229 | 0.505 | — | 2229.36 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with COBYLA | Readout noise | 0.229 | 0.505 | — | 7.92 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2224.20 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.229 | 0.505 | 1666.71 | 7.71 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate noise | 0.229 | 0.505 | — | 2211.97 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with SPSA | Readout noise | 0.229 | 0.505 | — | 6.22 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2348.66 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.229 | 0.505 | 1148.60 | 3.88 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with Adam | Depolarizing gate noise | 0.229 | 0.505 | — | 1320.50 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with Adam | Readout noise | 0.229 | 0.505 | — | 3.91 | Completed |
| Centered range | No PCA | 8 | 101 | QAOA with Adam | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 1511.93 | Completed |
| Centered range | No PCA | 12 | 7 | K-Means | Classical | 0.479 | 0.548 | 7.25 | — | Completed |
| Centered range | No PCA | 12 | 7 | Spectral clustering | Classical | 0.328 | 0.641 | 8.51 | — | Completed |
| Centered range | No PCA | 12 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.135 | 0.201 | 268.74 | 9.76 | Completed |
| Centered range | No PCA | 12 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.135 | 0.201 | 1679.75 | 14.80 | Completed |
| Centered range | No PCA | 12 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.135 | 0.201 | 1290.13 | 11.83 | Completed |
| Centered range | No PCA | 12 | 42 | K-Means | Classical | 0.414 | 1.000 | 7.32 | — | Completed |
| Centered range | No PCA | 12 | 42 | Spectral clustering | Classical | 0.414 | 1.000 | 8.05 | — | Completed |
| Centered range | No PCA | 12 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.414 | 1.000 | 289.54 | 10.07 | Completed |
| Centered range | No PCA | 12 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.414 | 1.000 | 1934.25 | 9.52 | Completed |
| Centered range | No PCA | 12 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.371 | 0.665 | 1421.05 | 17.59 | Completed |
| Centered range | No PCA | 12 | 101 | K-Means | Classical | 0.494 | 0.548 | 9.01 | — | Completed |
| Centered range | No PCA | 12 | 101 | Spectral clustering | Classical | 0.185 | 0.201 | 9.27 | — | Completed |
| Centered range | No PCA | 12 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.185 | 0.201 | 214.93 | 12.79 | Completed |
| Centered range | No PCA | 12 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.244 | 0.387 | 1802.22 | 12.39 | Completed |
| Centered range | No PCA | 12 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.221 | 0.387 | 1750.30 | 15.75 | Completed |
| Centered range | No PCA | 16 | 7 | K-Means | Classical | 0.415 | 0.367 | 7.93 | — | Completed |
| Centered range | No PCA | 16 | 7 | Spectral clustering | Classical | 0.110 | 0.214 | 12.69 | — | Completed |
| Centered range | No PCA | 16 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.182 | 0.350 | 1201.63 | 55.55 | Completed |
| Centered range | No PCA | 16 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.192 | 0.350 | 12861.25 | 49.48 | Completed |
| Centered range | No PCA | 16 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.124 | 0.214 | 8956.03 | 58.92 | Completed |
| Centered range | No PCA | 16 | 42 | K-Means | Classical | 0.339 | 1.000 | 11.50 | — | Completed |
| Centered range | No PCA | 16 | 42 | Spectral clustering | Classical | 0.339 | 1.000 | 12.84 | — | Completed |
| Centered range | No PCA | 16 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.339 | 1.000 | 1460.14 | 41.44 | Completed |
| Centered range | No PCA | 16 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.340 | 0.749 | 11938.35 | 51.47 | Completed |
| Centered range | No PCA | 16 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.175 | 0.348 | 8315.96 | 39.85 | Completed |
| Centered range | No PCA | 16 | 101 | K-Means | Classical | 0.385 | 0.519 | 16.14 | — | Completed |
| Centered range | No PCA | 16 | 101 | Spectral clustering | Classical | 0.298 | 1.000 | 15.91 | — | Completed |
| Centered range | No PCA | 16 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.246 | 0.750 | 1893.05 | 59.73 | Completed |
| Centered range | No PCA | 16 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.246 | 0.750 | 12009.59 | 50.24 | Completed |
| Centered range | No PCA | 16 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.205 | 0.350 | 8740.02 | 39.72 | Completed |
| Centered range | Classical PCA | 8 | 7 | K-Means | Classical | 0.151 | Unavailable | 15.32 | — | Completed |
| Centered range | Classical PCA | 8 | 7 | Spectral clustering | Classical | 0.151 | Unavailable | 16.16 | — | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.151 | Unavailable | 240.35 | 6.93 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate noise | 0.151 | Unavailable | — | 2302.42 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with COBYLA | Readout noise | 0.151 | Unavailable | — | 8.70 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 2356.15 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.151 | Unavailable | 1659.14 | 5.37 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate noise | 0.151 | Unavailable | — | 2268.22 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with SPSA | Readout noise | 0.151 | Unavailable | — | 8.47 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 2284.92 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.151 | Unavailable | 1534.91 | 7.59 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with Adam | Depolarizing gate noise | 0.151 | Unavailable | — | 2229.07 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with Adam | Readout noise | 0.151 | Unavailable | — | 8.20 | Completed |
| Centered range | Classical PCA | 8 | 7 | QAOA with Adam | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 2309.14 | Completed |
| Centered range | Classical PCA | 8 | 42 | K-Means | Classical | 0.491 | 1.000 | 13.40 | — | Completed |
| Centered range | Classical PCA | 8 | 42 | Spectral clustering | Classical | 0.491 | 1.000 | 16.78 | — | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.491 | 1.000 | 276.41 | 7.57 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate noise | 0.491 | 1.000 | — | 2461.66 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with COBYLA | Readout noise | 0.491 | 1.000 | — | 7.49 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 2402.39 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.491 | 1.000 | 1649.66 | 6.99 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate noise | 0.491 | 1.000 | — | 2503.51 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with SPSA | Readout noise | 0.491 | 1.000 | — | 6.22 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 2397.01 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.491 | 1.000 | 1549.34 | 5.96 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with Adam | Depolarizing gate noise | 0.491 | 1.000 | — | 2378.67 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with Adam | Readout noise | 0.491 | 1.000 | — | 6.25 | Completed |
| Centered range | Classical PCA | 8 | 42 | QAOA with Adam | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 2433.95 | Completed |
| Centered range | Classical PCA | 8 | 101 | K-Means | Classical | 0.445 | 0.462 | 18.33 | — | Completed |
| Centered range | Classical PCA | 8 | 101 | Spectral clustering | Classical | 0.229 | 0.505 | 14.49 | — | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.229 | 0.505 | 288.68 | 5.13 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate noise | 0.229 | 0.505 | — | 2283.28 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with COBYLA | Readout noise | 0.229 | 0.505 | — | 7.59 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2381.17 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.229 | 0.505 | 1600.92 | 7.49 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate noise | 0.229 | 0.505 | — | 2267.20 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with SPSA | Readout noise | 0.229 | 0.505 | — | 6.63 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2460.54 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.229 | 0.505 | 1622.48 | 6.56 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with Adam | Depolarizing gate noise | 0.229 | 0.505 | — | 2344.62 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with Adam | Readout noise | 0.229 | 0.505 | — | 8.29 | Completed |
| Centered range | Classical PCA | 8 | 101 | QAOA with Adam | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2429.22 | Completed |
| Centered range | Classical PCA | 12 | 7 | K-Means | Classical | 0.479 | 0.548 | 12.98 | — | Completed |
| Centered range | Classical PCA | 12 | 7 | Spectral clustering | Classical | 0.090 | -0.036 | 13.31 | — | Completed |
| Centered range | Classical PCA | 12 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.135 | 0.201 | 343.83 | 16.84 | Completed |
| Centered range | Classical PCA | 12 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.135 | 0.201 | 2454.56 | 21.51 | Completed |
| Centered range | Classical PCA | 12 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.078 | -0.053 | 2481.31 | 19.36 | Completed |
| Centered range | Classical PCA | 12 | 42 | K-Means | Classical | 0.414 | 1.000 | 14.60 | — | Completed |
| Centered range | Classical PCA | 12 | 42 | Spectral clustering | Classical | 0.414 | 1.000 | 14.80 | — | Completed |
| Centered range | Classical PCA | 12 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.414 | 1.000 | 529.34 | 24.84 | Completed |
| Centered range | Classical PCA | 12 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.414 | 1.000 | 3254.89 | 17.38 | Completed |
| Centered range | Classical PCA | 12 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.414 | 1.000 | 2358.70 | 21.34 | Completed |
| Centered range | Classical PCA | 12 | 101 | K-Means | Classical | 0.398 | 1.000 | 11.66 | — | Completed |
| Centered range | Classical PCA | 12 | 101 | Spectral clustering | Classical | 0.201 | 0.387 | 15.78 | — | Completed |
| Centered range | Classical PCA | 12 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.201 | 0.387 | 379.90 | 24.55 | Completed |
| Centered range | Classical PCA | 12 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.201 | 0.387 | 2145.54 | 12.23 | Completed |
| Centered range | Classical PCA | 12 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.291 | 0.641 | 1404.73 | 11.52 | Completed |
| Centered range | Classical PCA | 16 | 7 | K-Means | Classical | 0.306 | 0.693 | 8.94 | — | Completed |
| Centered range | Classical PCA | 16 | 7 | Spectral clustering | Classical | 0.110 | 0.214 | 12.02 | — | Completed |
| Centered range | Classical PCA | 16 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.110 | 0.083 | 1022.84 | 41.22 | Completed |
| Centered range | Classical PCA | 16 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.132 | 0.017 | 7424.50 | 30.94 | Completed |
| Centered range | Classical PCA | 16 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.197 | 0.350 | 5022.67 | 28.87 | Completed |
| Centered range | Classical PCA | 16 | 42 | K-Means | Classical | 0.339 | 1.000 | 9.51 | — | Completed |
| Centered range | Classical PCA | 16 | 42 | Spectral clustering | Classical | 0.339 | 1.000 | 11.96 | — | Completed |
| Centered range | Classical PCA | 16 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.339 | 1.000 | 989.83 | 25.12 | Completed |
| Centered range | Classical PCA | 16 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.339 | 1.000 | 7369.63 | 37.59 | Completed |
| Centered range | Classical PCA | 16 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.160 | 0.348 | 5008.50 | 34.45 | Completed |
| Centered range | Classical PCA | 16 | 101 | K-Means | Classical | 0.346 | 0.746 | 10.59 | — | Completed |
| Centered range | Classical PCA | 16 | 101 | Spectral clustering | Classical | 0.246 | 0.750 | 9.87 | — | Completed |
| Centered range | Classical PCA | 16 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.246 | 0.750 | 835.98 | 30.89 | Completed |
| Centered range | Classical PCA | 16 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.246 | 0.750 | 7438.33 | 31.84 | Completed |
| Centered range | Classical PCA | 16 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.151 | 0.535 | 4882.25 | 24.93 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | K-Means | Classical | 0.151 | Unavailable | 607.08 | — | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | Spectral clustering | Classical | 0.151 | Unavailable | 607.69 | — | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.151 | Unavailable | 796.29 | 4.28 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate noise | 0.151 | Unavailable | — | 1388.23 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Readout noise | 0.151 | Unavailable | — | 3.91 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1370.25 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.151 | Unavailable | 1518.13 | 4.20 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate noise | 0.151 | Unavailable | — | 1404.63 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Readout noise | 0.151 | Unavailable | — | 7.46 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with SPSA | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1251.46 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.151 | Unavailable | 1511.12 | 4.88 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Depolarizing gate noise | 0.151 | Unavailable | — | 1374.39 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Readout noise | 0.151 | Unavailable | — | 5.30 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 7 | QAOA with Adam | Depolarizing gate + readout noise | 0.151 | Unavailable | — | 1319.91 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | K-Means | Classical | 0.491 | 1.000 | 608.66 | — | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | Spectral clustering | Classical | 0.491 | 1.000 | 607.43 | — | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.491 | 1.000 | 722.16 | 3.76 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate noise | 0.491 | 1.000 | — | 1410.41 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Readout noise | 0.491 | 1.000 | — | 6.17 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1327.23 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.491 | 1.000 | 1767.18 | 3.92 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate noise | 0.491 | 1.000 | — | 1368.20 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Readout noise | 0.491 | 1.000 | — | 5.21 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with SPSA | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 1567.77 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.491 | 1.000 | 1819.59 | 5.93 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Depolarizing gate noise | 0.491 | 1.000 | — | 2408.45 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Readout noise | 0.491 | 1.000 | — | 5.84 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 42 | QAOA with Adam | Depolarizing gate + readout noise | 0.491 | 1.000 | — | 2413.76 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | K-Means | Classical | 0.445 | 0.462 | 614.18 | — | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | Spectral clustering | Classical | 0.229 | 0.505 | 614.08 | — | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.229 | 0.505 | 898.16 | 7.93 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate noise | 0.229 | 0.505 | — | 2331.95 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Readout noise | 0.229 | 0.505 | — | 7.23 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with COBYLA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2317.98 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.229 | 0.505 | 2508.78 | 8.52 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate noise | 0.229 | 0.505 | — | 2444.63 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Readout noise | 0.229 | 0.505 | — | 8.03 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with SPSA | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2224.13 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.229 | 0.505 | 2128.92 | 6.21 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Depolarizing gate noise | 0.229 | 0.505 | — | 2336.23 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Readout noise | 0.229 | 0.505 | — | 7.90 | Completed |
| Centered range | Quantum-assisted PCA | 8 | 101 | QAOA with Adam | Depolarizing gate + readout noise | 0.229 | 0.505 | — | 2284.53 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 7 | K-Means | Classical | 0.479 | 0.548 | 612.38 | — | Completed |
| Centered range | Quantum-assisted PCA | 12 | 7 | Spectral clustering | Classical | 0.127 | 0.019 | 615.69 | — | Completed |
| Centered range | Quantum-assisted PCA | 12 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.130 | -0.036 | 993.57 | 20.15 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.130 | -0.036 | 3630.67 | 16.87 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.078 | -0.053 | 2909.78 | 18.35 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 42 | K-Means | Classical | 0.414 | 1.000 | 613.02 | — | Completed |
| Centered range | Quantum-assisted PCA | 12 | 42 | Spectral clustering | Classical | 0.414 | 1.000 | 611.56 | — | Completed |
| Centered range | Quantum-assisted PCA | 12 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.414 | 1.000 | 1010.40 | 20.99 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.414 | 1.000 | 3183.55 | 10.80 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.414 | 1.000 | 2081.48 | 11.60 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 101 | K-Means | Classical | 0.398 | 1.000 | 608.38 | — | Completed |
| Centered range | Quantum-assisted PCA | 12 | 101 | Spectral clustering | Classical | 0.201 | 0.387 | 610.61 | — | Completed |
| Centered range | Quantum-assisted PCA | 12 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.291 | 0.641 | 843.52 | 10.22 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.201 | 0.387 | 2287.34 | 9.64 | Completed |
| Centered range | Quantum-assisted PCA | 12 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.122 | 0.201 | 1961.70 | 13.66 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 7 | K-Means | Classical | 0.306 | 0.693 | 609.29 | — | Completed |
| Centered range | Quantum-assisted PCA | 16 | 7 | Spectral clustering | Classical | 0.110 | 0.214 | 607.92 | — | Completed |
| Centered range | Quantum-assisted PCA | 16 | 7 | QAOA with COBYLA | Ideal simulation (no noise) | 0.166 | 0.083 | 1425.18 | 27.89 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 7 | QAOA with SPSA | Ideal simulation (no noise) | 0.144 | 0.083 | 7502.35 | 38.12 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 7 | QAOA with Adam | Ideal simulation (no noise) | 0.178 | 0.176 | 5585.45 | 39.21 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 42 | K-Means | Classical | 0.339 | 1.000 | 606.78 | — | Completed |
| Centered range | Quantum-assisted PCA | 16 | 42 | Spectral clustering | Classical | 0.339 | 1.000 | 608.33 | — | Completed |
| Centered range | Quantum-assisted PCA | 16 | 42 | QAOA with COBYLA | Ideal simulation (no noise) | 0.339 | 1.000 | 1435.71 | 38.14 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 42 | QAOA with SPSA | Ideal simulation (no noise) | 0.339 | 1.000 | 8588.20 | 40.79 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 42 | QAOA with Adam | Ideal simulation (no noise) | 0.162 | 0.080 | 4607.43 | 22.13 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 101 | K-Means | Classical | 0.346 | 0.746 | 607.12 | — | Completed |
| Centered range | Quantum-assisted PCA | 16 | 101 | Spectral clustering | Classical | 0.246 | 0.750 | 607.23 | — | Completed |
| Centered range | Quantum-assisted PCA | 16 | 101 | QAOA with COBYLA | Ideal simulation (no noise) | 0.204 | 0.535 | 1392.33 | 20.30 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 101 | QAOA with SPSA | Ideal simulation (no noise) | 0.246 | 0.750 | 6925.54 | 19.81 | Completed |
| Centered range | Quantum-assisted PCA | 16 | 101 | QAOA with Adam | Ideal simulation (no noise) | 0.163 | 0.350 | 4774.04 | 23.06 | Completed |
