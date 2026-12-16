# Five-method clustering comparison on WDBC

The tables group all 432 completed runs by feature scaling, representation, sample count, and subset seed. Each configuration has a five-method table without simulated noise. The eight-sample configurations also have three noise replay tables, with one row for each QAOA optimizer.

For runs without simulated noise, **Time (ms)** covers preprocessing through the final grouping. For noise replays, it covers running the circuit at fixed angles and selecting a grouping. The CSV also records the time for that stage in ideal QAOA runs.

ARI is unavailable for the eight-sample subset with seed 7 because all eight cases were benign. The CSV provides run IDs, ideal source runs, training work, and graph costs. [Detailed run CSV](extended_benchmark_runs.csv)

## Z-score scaling + No PCA

### 8 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.264 | Unavailable | 27.58 |
| Spectral clustering | 0.196 | Unavailable | 8.49 |
| QAOA with COBYLA | 0.155 | Unavailable | 174.32 |
| QAOA with SPSA | 0.155 | Unavailable | 947.73 |
| QAOA with Adam | 0.155 | Unavailable | 965.69 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.155 | Unavailable | 1,382.37 |
| QAOA with SPSA | 0.155 | Unavailable | 1,374.60 |
| QAOA with Adam | 0.155 | Unavailable | 1,445.14 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.155 | Unavailable | 5.65 |
| QAOA with SPSA | 0.155 | Unavailable | 4.01 |
| QAOA with Adam | 0.155 | Unavailable | 4.04 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.155 | Unavailable | 1,351.21 |
| QAOA with SPSA | 0.155 | Unavailable | 1,420.43 |
| QAOA with Adam | 0.155 | Unavailable | 1,324.44 |

### 8 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.491 | 1.000 | 7.41 |
| Spectral clustering | 0.491 | 1.000 | 11.41 |
| QAOA with COBYLA | 0.305 | 0.505 | 190.17 |
| QAOA with SPSA | 0.305 | 0.505 | 1,267.14 |
| QAOA with Adam | 0.305 | 0.505 | 945.27 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.305 | 0.505 | 1,356.48 |
| QAOA with SPSA | 0.305 | 0.505 | 1,424.45 |
| QAOA with Adam | 0.305 | 0.505 | 1,423.61 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.305 | 0.505 | 4.50 |
| QAOA with SPSA | 0.305 | 0.505 | 3.93 |
| QAOA with Adam | 0.305 | 0.505 | 4.03 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.305 | 0.505 | 1,381.23 |
| QAOA with SPSA | 0.305 | 0.505 | 1,404.94 |
| QAOA with Adam | 0.305 | 0.505 | 1,363.42 |

### 8 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.445 | 0.462 | 7.53 |
| Spectral clustering | 0.146 | 0.160 | 9.97 |
| QAOA with COBYLA | 0.229 | 0.505 | 168.61 |
| QAOA with SPSA | 0.229 | 0.505 | 1,038.54 |
| QAOA with Adam | 0.229 | 0.505 | 971.94 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 1,494.71 |
| QAOA with SPSA | 0.229 | 0.505 | 1,543.17 |
| QAOA with Adam | 0.229 | 0.505 | 1,493.51 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 4.16 |
| QAOA with SPSA | 0.229 | 0.505 | 4.06 |
| QAOA with Adam | 0.229 | 0.505 | 4.59 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 1,365.07 |
| QAOA with SPSA | 0.229 | 0.505 | 1,480.48 |
| QAOA with Adam | 0.229 | 0.505 | 1,395.31 |

### 12 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.454 | 1.000 | 8.70 |
| Spectral clustering | 0.328 | 0.641 | 11.39 |
| QAOA with COBYLA | 0.194 | 0.387 | 266.37 |
| QAOA with SPSA | 0.206 | 0.387 | 1,828.75 |
| QAOA with Adam | 0.194 | 0.387 | 1,396.45 |

### 12 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.414 | 1.000 | 8.17 |
| Spectral clustering | 0.414 | 1.000 | 11.44 |
| QAOA with COBYLA | 0.414 | 1.000 | 266.29 |
| QAOA with SPSA | 0.414 | 1.000 | 1,938.27 |
| QAOA with Adam | 0.371 | 0.665 | 1,385.53 |

### 12 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.494 | 0.548 | 8.04 |
| Spectral clustering | 0.244 | 0.387 | 13.51 |
| QAOA with COBYLA | 0.225 | 0.387 | 258.18 |
| QAOA with SPSA | 0.183 | 0.201 | 1,970.17 |
| QAOA with Adam | 0.221 | 0.387 | 1,437.97 |

### 16 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.512 | -0.085 | 9.45 |
| Spectral clustering | 0.179 | 0.519 | 11.26 |
| QAOA with COBYLA | 0.268 | 0.519 | 1,025.45 |
| QAOA with SPSA | 0.198 | 0.350 | 7,219.65 |
| QAOA with Adam | 0.189 | 0.350 | 4,781.45 |

### 16 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.340 | 0.749 | 10.00 |
| Spectral clustering | 0.340 | 0.749 | 9.77 |
| QAOA with COBYLA | 0.313 | 0.531 | 949.59 |
| QAOA with SPSA | 0.339 | 1.000 | 7,157.94 |
| QAOA with Adam | 0.194 | 0.196 | 5,005.33 |

### 16 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.434 | 0.320 | 10.38 |
| Spectral clustering | 0.298 | 1.000 | 9.26 |
| QAOA with COBYLA | 0.201 | 0.535 | 864.52 |
| QAOA with SPSA | 0.208 | 0.535 | 7,058.75 |
| QAOA with Adam | 0.187 | 0.350 | 4,846.40 |

## Z-score scaling + Classical PCA

### 8 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.264 | Unavailable | 9.18 |
| Spectral clustering | 0.264 | Unavailable | 10.02 |
| QAOA with COBYLA | 0.151 | Unavailable | 146.41 |
| QAOA with SPSA | 0.151 | Unavailable | 1,036.53 |
| QAOA with Adam | 0.151 | Unavailable | 898.05 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 1,365.57 |
| QAOA with SPSA | 0.151 | Unavailable | 1,570.74 |
| QAOA with Adam | 0.151 | Unavailable | 1,395.20 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 8.45 |
| QAOA with SPSA | 0.151 | Unavailable | 4.36 |
| QAOA with Adam | 0.151 | Unavailable | 3.82 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 1,356.59 |
| QAOA with SPSA | 0.151 | Unavailable | 1,394.74 |
| QAOA with Adam | 0.151 | Unavailable | 1,326.34 |

### 8 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.491 | 1.000 | 9.05 |
| Spectral clustering | 0.491 | 1.000 | 9.80 |
| QAOA with COBYLA | 0.491 | 1.000 | 168.87 |
| QAOA with SPSA | 0.491 | 1.000 | 1,067.69 |
| QAOA with Adam | 0.491 | 1.000 | 912.20 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 1,350.26 |
| QAOA with SPSA | 0.491 | 1.000 | 1,423.78 |
| QAOA with Adam | 0.491 | 1.000 | 1,349.64 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 6.75 |
| QAOA with SPSA | 0.491 | 1.000 | 3.80 |
| QAOA with Adam | 0.491 | 1.000 | 4.01 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 1,516.52 |
| QAOA with SPSA | 0.491 | 1.000 | 1,340.83 |
| QAOA with Adam | 0.491 | 1.000 | 1,308.63 |

### 8 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.445 | 0.462 | 9.55 |
| Spectral clustering | 0.229 | 0.505 | 9.77 |
| QAOA with COBYLA | 0.229 | 0.505 | 161.25 |
| QAOA with SPSA | 0.229 | 0.505 | 1,078.53 |
| QAOA with Adam | 0.229 | 0.505 | 988.14 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 1,422.16 |
| QAOA with SPSA | 0.229 | 0.505 | 1,477.21 |
| QAOA with Adam | 0.229 | 0.505 | 1,338.41 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 5.64 |
| QAOA with SPSA | 0.229 | 0.505 | 4.36 |
| QAOA with Adam | 0.229 | 0.505 | 3.96 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 1,438.29 |
| QAOA with SPSA | 0.229 | 0.505 | 1,424.58 |
| QAOA with Adam | 0.229 | 0.505 | 1,318.76 |

### 12 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.479 | 0.548 | 9.11 |
| Spectral clustering | 0.091 | 0.064 | 9.88 |
| QAOA with COBYLA | 0.130 | -0.036 | 239.27 |
| QAOA with SPSA | 0.130 | -0.036 | 1,879.90 |
| QAOA with Adam | 0.194 | 0.387 | 1,360.73 |

### 12 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.414 | 1.000 | 11.45 |
| Spectral clustering | 0.414 | 1.000 | 16.41 |
| QAOA with COBYLA | 0.414 | 1.000 | 251.27 |
| QAOA with SPSA | 0.414 | 1.000 | 1,774.39 |
| QAOA with Adam | 0.317 | 0.665 | 1,292.20 |

### 12 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.494 | 0.548 | 17.81 |
| Spectral clustering | 0.291 | 0.641 | 10.12 |
| QAOA with COBYLA | 0.201 | 0.387 | 215.84 |
| QAOA with SPSA | 0.201 | 0.387 | 1,693.76 |
| QAOA with Adam | 0.122 | 0.201 | 1,369.61 |

### 16 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.316 | 1.000 | 10.21 |
| Spectral clustering | 0.237 | 0.731 | 11.18 |
| QAOA with COBYLA | 0.268 | 0.519 | 924.64 |
| QAOA with SPSA | 0.182 | 0.350 | 7,045.41 |
| QAOA with Adam | 0.220 | 0.176 | 4,739.15 |

### 16 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.340 | 0.749 | 10.49 |
| Spectral clustering | 0.340 | 0.749 | 10.87 |
| QAOA with COBYLA | 0.340 | 0.749 | 894.60 |
| QAOA with SPSA | 0.340 | 0.749 | 6,857.78 |
| QAOA with Adam | 0.209 | 0.348 | 4,813.77 |

### 16 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.346 | 0.746 | 14.86 |
| Spectral clustering | 0.246 | 0.750 | 13.40 |
| QAOA with COBYLA | 0.223 | 0.750 | 830.98 |
| QAOA with SPSA | 0.246 | 0.750 | 6,967.95 |
| QAOA with Adam | 0.204 | 0.750 | 4,871.77 |

## Z-score scaling + Quantum-assisted PCA

### 8 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.264 | Unavailable | 576.29 |
| Spectral clustering | 0.264 | Unavailable | 579.09 |
| QAOA with COBYLA | 0.151 | Unavailable | 726.48 |
| QAOA with SPSA | 0.151 | Unavailable | 1,624.77 |
| QAOA with Adam | 0.151 | Unavailable | 1,488.22 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 1,299.50 |
| QAOA with SPSA | 0.151 | Unavailable | 1,545.39 |
| QAOA with Adam | 0.151 | Unavailable | 1,331.51 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 4.37 |
| QAOA with SPSA | 0.151 | Unavailable | 5.53 |
| QAOA with Adam | 0.151 | Unavailable | 4.52 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 1,513.83 |
| QAOA with SPSA | 0.151 | Unavailable | 1,439.50 |
| QAOA with Adam | 0.151 | Unavailable | 1,430.63 |

### 8 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.491 | 1.000 | 576.23 |
| Spectral clustering | 0.491 | 1.000 | 577.56 |
| QAOA with COBYLA | 0.491 | 1.000 | 733.40 |
| QAOA with SPSA | 0.491 | 1.000 | 1,564.32 |
| QAOA with Adam | 0.491 | 1.000 | 1,454.88 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 1,385.72 |
| QAOA with SPSA | 0.491 | 1.000 | 1,415.91 |
| QAOA with Adam | 0.491 | 1.000 | 1,329.16 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 4.97 |
| QAOA with SPSA | 0.491 | 1.000 | 4.22 |
| QAOA with Adam | 0.491 | 1.000 | 5.36 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 1,439.49 |
| QAOA with SPSA | 0.491 | 1.000 | 1,363.14 |
| QAOA with Adam | 0.491 | 1.000 | 1,393.24 |

### 8 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.445 | 0.462 | 577.34 |
| Spectral clustering | 0.229 | 0.505 | 578.48 |
| QAOA with COBYLA | 0.229 | 0.505 | 756.32 |
| QAOA with SPSA | 0.229 | 0.505 | 1,603.45 |
| QAOA with Adam | 0.229 | 0.505 | 2,872.35 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 1,586.63 |
| QAOA with SPSA | 0.229 | 0.505 | 1,597.92 |
| QAOA with Adam | 0.229 | 0.505 | 1,317.26 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 5.03 |
| QAOA with SPSA | 0.229 | 0.505 | 5.70 |
| QAOA with Adam | 0.229 | 0.505 | 4.97 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 1,567.08 |
| QAOA with SPSA | 0.229 | 0.505 | 1,557.11 |
| QAOA with Adam | 0.229 | 0.505 | 1,273.94 |

### 12 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.479 | 0.548 | 577.49 |
| Spectral clustering | 0.328 | 0.641 | 577.24 |
| QAOA with COBYLA | 0.130 | -0.036 | 875.24 |
| QAOA with SPSA | 0.130 | -0.036 | 2,461.16 |
| QAOA with Adam | 0.194 | 0.387 | 1,929.55 |

### 12 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.414 | 1.000 | 578.19 |
| Spectral clustering | 0.414 | 1.000 | 579.07 |
| QAOA with COBYLA | 0.414 | 1.000 | 800.85 |
| QAOA with SPSA | 0.414 | 1.000 | 2,244.41 |
| QAOA with Adam | 0.317 | 0.665 | 1,910.33 |

### 12 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.494 | 0.548 | 579.38 |
| Spectral clustering | 0.291 | 0.641 | 577.25 |
| QAOA with COBYLA | 0.201 | 0.387 | 828.96 |
| QAOA with SPSA | 0.201 | 0.387 | 2,238.97 |
| QAOA with Adam | 0.103 | 0.201 | 1,842.61 |

### 16 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.316 | 1.000 | 576.48 |
| Spectral clustering | 0.237 | 0.731 | 583.04 |
| QAOA with COBYLA | 0.261 | 0.519 | 1,507.65 |
| QAOA with SPSA | 0.261 | 0.519 | 7,325.96 |
| QAOA with Adam | 0.096 | -0.050 | 5,482.51 |

### 16 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.340 | 0.749 | 576.74 |
| Spectral clustering | 0.340 | 0.749 | 577.08 |
| QAOA with COBYLA | 0.340 | 0.749 | 1,381.04 |
| QAOA with SPSA | 0.340 | 0.749 | 7,465.93 |
| QAOA with Adam | 0.149 | 0.531 | 5,452.57 |

### 16 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.346 | 0.746 | 576.44 |
| Spectral clustering | 0.246 | 0.750 | 576.95 |
| QAOA with COBYLA | 0.246 | 0.750 | 1,593.93 |
| QAOA with SPSA | 0.298 | 1.000 | 10,234.54 |
| QAOA with Adam | 0.247 | 0.530 | 8,956.30 |

## Centered-range scaling + No PCA

### 8 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.178 | Unavailable | 15.50 |
| Spectral clustering | 0.155 | Unavailable | 14.15 |
| QAOA with COBYLA | 0.155 | Unavailable | 333.18 |
| QAOA with SPSA | 0.155 | Unavailable | 1,535.88 |
| QAOA with Adam | 0.155 | Unavailable | 1,482.24 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.155 | Unavailable | 2,379.69 |
| QAOA with SPSA | 0.155 | Unavailable | 2,166.81 |
| QAOA with Adam | 0.155 | Unavailable | 2,212.91 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.155 | Unavailable | 8.61 |
| QAOA with SPSA | 0.155 | Unavailable | 7.26 |
| QAOA with Adam | 0.155 | Unavailable | 6.53 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.155 | Unavailable | 2,275.50 |
| QAOA with SPSA | 0.155 | Unavailable | 2,326.81 |
| QAOA with Adam | 0.155 | Unavailable | 2,317.66 |

### 8 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.491 | 1.000 | 12.54 |
| Spectral clustering | 0.491 | 1.000 | 12.07 |
| QAOA with COBYLA | 0.305 | 0.505 | 227.78 |
| QAOA with SPSA | 0.305 | 0.505 | 1,523.37 |
| QAOA with Adam | 0.305 | 0.505 | 1,354.94 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.305 | 0.505 | 2,200.83 |
| QAOA with SPSA | 0.305 | 0.505 | 2,230.64 |
| QAOA with Adam | 0.305 | 0.505 | 2,112.16 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.305 | 0.505 | 7.52 |
| QAOA with SPSA | 0.305 | 0.505 | 5.77 |
| QAOA with Adam | 0.305 | 0.505 | 9.23 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.305 | 0.505 | 2,283.81 |
| QAOA with SPSA | 0.305 | 0.505 | 2,262.18 |
| QAOA with Adam | 0.305 | 0.505 | 2,292.75 |

### 8 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.445 | 0.462 | 13.56 |
| Spectral clustering | 0.327 | 1.000 | 15.55 |
| QAOA with COBYLA | 0.229 | 0.505 | 227.54 |
| QAOA with SPSA | 0.229 | 0.505 | 1,666.71 |
| QAOA with Adam | 0.229 | 0.505 | 1,148.60 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 2,229.36 |
| QAOA with SPSA | 0.229 | 0.505 | 2,211.97 |
| QAOA with Adam | 0.229 | 0.505 | 1,320.50 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 7.92 |
| QAOA with SPSA | 0.229 | 0.505 | 6.22 |
| QAOA with Adam | 0.229 | 0.505 | 3.91 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 2,224.20 |
| QAOA with SPSA | 0.229 | 0.505 | 2,348.66 |
| QAOA with Adam | 0.229 | 0.505 | 1,511.93 |

### 12 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.479 | 0.548 | 7.25 |
| Spectral clustering | 0.328 | 0.641 | 8.51 |
| QAOA with COBYLA | 0.135 | 0.201 | 268.74 |
| QAOA with SPSA | 0.135 | 0.201 | 1,679.75 |
| QAOA with Adam | 0.135 | 0.201 | 1,290.13 |

### 12 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.414 | 1.000 | 7.32 |
| Spectral clustering | 0.414 | 1.000 | 8.05 |
| QAOA with COBYLA | 0.414 | 1.000 | 289.54 |
| QAOA with SPSA | 0.414 | 1.000 | 1,934.25 |
| QAOA with Adam | 0.371 | 0.665 | 1,421.05 |

### 12 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.494 | 0.548 | 9.01 |
| Spectral clustering | 0.185 | 0.201 | 9.27 |
| QAOA with COBYLA | 0.185 | 0.201 | 214.93 |
| QAOA with SPSA | 0.244 | 0.387 | 1,802.22 |
| QAOA with Adam | 0.221 | 0.387 | 1,750.30 |

### 16 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.415 | 0.367 | 7.93 |
| Spectral clustering | 0.110 | 0.214 | 12.69 |
| QAOA with COBYLA | 0.182 | 0.350 | 1,201.63 |
| QAOA with SPSA | 0.192 | 0.350 | 12,861.25 |
| QAOA with Adam | 0.124 | 0.214 | 8,956.03 |

### 16 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.339 | 1.000 | 11.50 |
| Spectral clustering | 0.339 | 1.000 | 12.84 |
| QAOA with COBYLA | 0.339 | 1.000 | 1,460.14 |
| QAOA with SPSA | 0.340 | 0.749 | 11,938.35 |
| QAOA with Adam | 0.175 | 0.348 | 8,315.96 |

### 16 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.385 | 0.519 | 16.14 |
| Spectral clustering | 0.298 | 1.000 | 15.91 |
| QAOA with COBYLA | 0.246 | 0.750 | 1,893.05 |
| QAOA with SPSA | 0.246 | 0.750 | 12,009.59 |
| QAOA with Adam | 0.205 | 0.350 | 8,740.02 |

## Centered-range scaling + Classical PCA

### 8 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.151 | Unavailable | 15.32 |
| Spectral clustering | 0.151 | Unavailable | 16.16 |
| QAOA with COBYLA | 0.151 | Unavailable | 240.35 |
| QAOA with SPSA | 0.151 | Unavailable | 1,659.14 |
| QAOA with Adam | 0.151 | Unavailable | 1,534.91 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 2,302.42 |
| QAOA with SPSA | 0.151 | Unavailable | 2,268.22 |
| QAOA with Adam | 0.151 | Unavailable | 2,229.07 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 8.70 |
| QAOA with SPSA | 0.151 | Unavailable | 8.47 |
| QAOA with Adam | 0.151 | Unavailable | 8.20 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 2,356.15 |
| QAOA with SPSA | 0.151 | Unavailable | 2,284.92 |
| QAOA with Adam | 0.151 | Unavailable | 2,309.14 |

### 8 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.491 | 1.000 | 13.40 |
| Spectral clustering | 0.491 | 1.000 | 16.78 |
| QAOA with COBYLA | 0.491 | 1.000 | 276.41 |
| QAOA with SPSA | 0.491 | 1.000 | 1,649.66 |
| QAOA with Adam | 0.491 | 1.000 | 1,549.34 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 2,461.66 |
| QAOA with SPSA | 0.491 | 1.000 | 2,503.51 |
| QAOA with Adam | 0.491 | 1.000 | 2,378.67 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 7.49 |
| QAOA with SPSA | 0.491 | 1.000 | 6.22 |
| QAOA with Adam | 0.491 | 1.000 | 6.25 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 2,402.39 |
| QAOA with SPSA | 0.491 | 1.000 | 2,397.01 |
| QAOA with Adam | 0.491 | 1.000 | 2,433.95 |

### 8 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.445 | 0.462 | 18.33 |
| Spectral clustering | 0.229 | 0.505 | 14.49 |
| QAOA with COBYLA | 0.229 | 0.505 | 288.68 |
| QAOA with SPSA | 0.229 | 0.505 | 1,600.92 |
| QAOA with Adam | 0.229 | 0.505 | 1,622.48 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 2,283.28 |
| QAOA with SPSA | 0.229 | 0.505 | 2,267.20 |
| QAOA with Adam | 0.229 | 0.505 | 2,344.62 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 7.59 |
| QAOA with SPSA | 0.229 | 0.505 | 6.63 |
| QAOA with Adam | 0.229 | 0.505 | 8.29 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 2,381.17 |
| QAOA with SPSA | 0.229 | 0.505 | 2,460.54 |
| QAOA with Adam | 0.229 | 0.505 | 2,429.22 |

### 12 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.479 | 0.548 | 12.98 |
| Spectral clustering | 0.090 | -0.036 | 13.31 |
| QAOA with COBYLA | 0.135 | 0.201 | 343.83 |
| QAOA with SPSA | 0.135 | 0.201 | 2,454.56 |
| QAOA with Adam | 0.078 | -0.053 | 2,481.31 |

### 12 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.414 | 1.000 | 14.60 |
| Spectral clustering | 0.414 | 1.000 | 14.80 |
| QAOA with COBYLA | 0.414 | 1.000 | 529.34 |
| QAOA with SPSA | 0.414 | 1.000 | 3,254.89 |
| QAOA with Adam | 0.414 | 1.000 | 2,358.70 |

### 12 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.398 | 1.000 | 11.66 |
| Spectral clustering | 0.201 | 0.387 | 15.78 |
| QAOA with COBYLA | 0.201 | 0.387 | 379.90 |
| QAOA with SPSA | 0.201 | 0.387 | 2,145.54 |
| QAOA with Adam | 0.291 | 0.641 | 1,404.73 |

### 16 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.306 | 0.693 | 8.94 |
| Spectral clustering | 0.110 | 0.214 | 12.02 |
| QAOA with COBYLA | 0.110 | 0.083 | 1,022.84 |
| QAOA with SPSA | 0.132 | 0.017 | 7,424.50 |
| QAOA with Adam | 0.197 | 0.350 | 5,022.67 |

### 16 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.339 | 1.000 | 9.51 |
| Spectral clustering | 0.339 | 1.000 | 11.96 |
| QAOA with COBYLA | 0.339 | 1.000 | 989.83 |
| QAOA with SPSA | 0.339 | 1.000 | 7,369.63 |
| QAOA with Adam | 0.160 | 0.348 | 5,008.50 |

### 16 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.346 | 0.746 | 10.59 |
| Spectral clustering | 0.246 | 0.750 | 9.87 |
| QAOA with COBYLA | 0.246 | 0.750 | 835.98 |
| QAOA with SPSA | 0.246 | 0.750 | 7,438.33 |
| QAOA with Adam | 0.151 | 0.535 | 4,882.25 |

## Centered-range scaling + Quantum-assisted PCA

### 8 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.151 | Unavailable | 607.08 |
| Spectral clustering | 0.151 | Unavailable | 607.69 |
| QAOA with COBYLA | 0.151 | Unavailable | 796.29 |
| QAOA with SPSA | 0.151 | Unavailable | 1,518.13 |
| QAOA with Adam | 0.151 | Unavailable | 1,511.12 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 1,388.23 |
| QAOA with SPSA | 0.151 | Unavailable | 1,404.63 |
| QAOA with Adam | 0.151 | Unavailable | 1,374.39 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 3.91 |
| QAOA with SPSA | 0.151 | Unavailable | 7.46 |
| QAOA with Adam | 0.151 | Unavailable | 5.30 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.151 | Unavailable | 1,370.25 |
| QAOA with SPSA | 0.151 | Unavailable | 1,251.46 |
| QAOA with Adam | 0.151 | Unavailable | 1,319.91 |

### 8 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.491 | 1.000 | 608.66 |
| Spectral clustering | 0.491 | 1.000 | 607.43 |
| QAOA with COBYLA | 0.491 | 1.000 | 722.16 |
| QAOA with SPSA | 0.491 | 1.000 | 1,767.18 |
| QAOA with Adam | 0.491 | 1.000 | 1,819.59 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 1,410.41 |
| QAOA with SPSA | 0.491 | 1.000 | 1,368.20 |
| QAOA with Adam | 0.491 | 1.000 | 2,408.45 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 6.17 |
| QAOA with SPSA | 0.491 | 1.000 | 5.21 |
| QAOA with Adam | 0.491 | 1.000 | 5.84 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.491 | 1.000 | 1,327.23 |
| QAOA with SPSA | 0.491 | 1.000 | 1,567.77 |
| QAOA with Adam | 0.491 | 1.000 | 2,413.76 |

### 8 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.445 | 0.462 | 614.18 |
| Spectral clustering | 0.229 | 0.505 | 614.08 |
| QAOA with COBYLA | 0.229 | 0.505 | 898.16 |
| QAOA with SPSA | 0.229 | 0.505 | 2,508.78 |
| QAOA with Adam | 0.229 | 0.505 | 2,128.92 |

**Depolarizing gate noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 2,331.95 |
| QAOA with SPSA | 0.229 | 0.505 | 2,444.63 |
| QAOA with Adam | 0.229 | 0.505 | 2,336.23 |

**Readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 7.23 |
| QAOA with SPSA | 0.229 | 0.505 | 8.03 |
| QAOA with Adam | 0.229 | 0.505 | 7.90 |

**Depolarizing gate + readout noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| QAOA with COBYLA | 0.229 | 0.505 | 2,317.98 |
| QAOA with SPSA | 0.229 | 0.505 | 2,224.13 |
| QAOA with Adam | 0.229 | 0.505 | 2,284.53 |

### 12 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.479 | 0.548 | 612.38 |
| Spectral clustering | 0.127 | 0.019 | 615.69 |
| QAOA with COBYLA | 0.130 | -0.036 | 993.57 |
| QAOA with SPSA | 0.130 | -0.036 | 3,630.67 |
| QAOA with Adam | 0.078 | -0.053 | 2,909.78 |

### 12 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.414 | 1.000 | 613.02 |
| Spectral clustering | 0.414 | 1.000 | 611.56 |
| QAOA with COBYLA | 0.414 | 1.000 | 1,010.40 |
| QAOA with SPSA | 0.414 | 1.000 | 3,183.55 |
| QAOA with Adam | 0.414 | 1.000 | 2,081.48 |

### 12 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.398 | 1.000 | 608.38 |
| Spectral clustering | 0.201 | 0.387 | 610.61 |
| QAOA with COBYLA | 0.291 | 0.641 | 843.52 |
| QAOA with SPSA | 0.201 | 0.387 | 2,287.34 |
| QAOA with Adam | 0.122 | 0.201 | 1,961.70 |

### 16 samples, subset seed 7

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.306 | 0.693 | 609.29 |
| Spectral clustering | 0.110 | 0.214 | 607.92 |
| QAOA with COBYLA | 0.166 | 0.083 | 1,425.18 |
| QAOA with SPSA | 0.144 | 0.083 | 7,502.35 |
| QAOA with Adam | 0.178 | 0.176 | 5,585.45 |

### 16 samples, subset seed 42

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.339 | 1.000 | 606.78 |
| Spectral clustering | 0.339 | 1.000 | 608.33 |
| QAOA with COBYLA | 0.339 | 1.000 | 1,435.71 |
| QAOA with SPSA | 0.339 | 1.000 | 8,588.20 |
| QAOA with Adam | 0.162 | 0.080 | 4,607.43 |

### 16 samples, subset seed 101

**No simulated noise**

| Method | Silhouette | ARI | Time (ms) |
|---|---:|---:|---:|
| K-Means | 0.346 | 0.746 | 607.12 |
| Spectral clustering | 0.246 | 0.750 | 607.23 |
| QAOA with COBYLA | 0.204 | 0.535 | 1,392.33 |
| QAOA with SPSA | 0.246 | 0.750 | 6,925.54 |
| QAOA with Adam | 0.163 | 0.350 | 4,774.04 |
