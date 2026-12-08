The application provides a guided way to configure a clustering experiment, monitor its execution and inspect the resulting records. Its workflow brings the representation and clustering choices discussed earlier into one interface, while keeping the numerical computation in the shared backend.

### Experiment configuration

The guided pipeline presents **Data**, **Preprocessing**, **Representation**, **Clustering**, **Review & run** and **Results** stages. The user selects the data and features, a scaling method and a representation, then chooses the clustering methods and their settings. The clustering stage also specifies the sample subset and seed so that selected methods can be compared on matched samples. The review stage summarizes the planned runs and flags settings that need attention before submission.

Figure X illustrates the Data stage, where the selected dataset and validation summary appear alongside the guided steps. The expected output identifies the dataset dimensions passed to preprocessing; it does not indicate that the experiment has been executed.

![Application data selection and validation screen](04-05_figures/index.png)

**Figure X.** Data selection and validation in the guided experiment workflow.

The representation choices include classical PCA, quantum-assisted PCA and a paired comparison. In the paired configuration, the classical and quantum-assisted fits use the same input population and retained dimension, and the selected clustering methods run on both representations. The quantum-assisted option uses a bounded simulator preset; if its fit fails, the dependent runs report the failure rather than silently substituting classical PCA. Diagnosis labels are reserved for evaluation after clustering.

Figure X shows a review of a paired PCA configuration. It lists the planned clustering runs for both representations before the user submits them.

![Application review of a paired PCA experiment](04-05_figures/review_config.png)

**Figure X.** Review of a paired PCA configuration and its planned clustering runs.

### Execution monitoring

In live mode, the interface submits the selected runs to the backend and displays their progress and outcomes. It distinguishes waiting or running work from completed, failed or unavailable results. The user can inspect an individual run as well as the group of runs belonging to the experiment. Limits and validation messages indicate when a requested configuration cannot be submitted.

Figure X illustrates the monitoring view during an experiment. In this example, some runs have completed while others are running or queued.

![Application monitoring of queued and running experiment runs](04-05_figures/monitoring.png)

**Figure X.** Monitoring the status of the runs in an experiment.

Fixture mode instead replays prepared examples. It supports exploration of the interface but does not execute the requested algorithms. The implementation also provides a zero-noise extrapolation diagnostic for eligible completed QAOA runs: it compares expected-cost estimates with and without mitigation for fixed parameters. The diagnostic does not change the clustering assignment. Its availability depends on the backend and source run; it is not a hardware experiment.

### Results comparison and storage

The results views present cluster assignments and available quality and resource measures, including Silhouette, adjusted Rand index, runtime and simulated shots where applicable. A paired PCA view separates representation agreement from the downstream clustering comparison, so that close subspaces are not mistaken for identical partitions. Failed or unavailable results are shown with their reasons rather than treated as zero values.

The paired representation view in Figure X presents fit status, captured variance, measurement resources and subspace agreement for the two PCA branches. These measures describe the representations before interpreting the resulting partitions.

![Application comparison of classical and quantum-assisted PCA representations](04-05_figures/result_representation_comparison.png)

**Figure X.** Representation comparison for classical and quantum-assisted PCA.

Figure X shows the accompanying metric charts for clustering quality, time and shots. The charted shots belong to the clustering runs; the quantum-assisted representation fit has its own separately reported measurement cost. The displayed values illustrate one configuration and should not be interpreted as a general performance conclusion.

![Application charts comparing clustering metrics, time and shots](04-05_figures/result_metric_comparison.png)

**Figure X.** Example comparison of clustering metrics and recorded resources.

The run list in Figure X groups the completed runs and provides access to their individual details.

![Application list of completed runs in an experiment](04-05_figures/result_list_of_run_in_experiment.png)

**Figure X.** Completed run list and clustering comparison for an experiment.

Finished experiment bundles can be saved in the browser's local storage for later inspection. Once a bundle has been saved and checked, the browser can acknowledge receipt to the backend; server-side retention is separately configured. The saved history belongs to that browser and site, so another browser or device does not automatically share it, and clearing site data can remove it. Saved examples in fixture mode remain distinguishable from live runs. The application is a research tool for comparing clustering experiments, not a clinical diagnostic system.
