# Experimental Evaluation Protocol

The [clustering implementation and results](01_clustering_evaluation_results/content.md) document the settings actually used and the measured outcomes. The original protocol notes below preserve the design rationale.

The following protocol proposes a comparison of classical baselines and a small QAOA-assisted clustering demonstration on the labeled breast cancer dataset. Its main outputs are Silhouette, external ARI, and end-to-end runtime. The [ML literature review](../02_literature_review/03_evaluation_and_experimental_design/content.md) explains the metric choices and why DBI and resampling stability are deferred. Quantum PCA and simulated annealing are not assumed to be implemented. Budgets and repetition counts require later feasibility work; no project results or teacher-imposed numerical settings are asserted.

Within the QAOA arm, the proposed optimizer comparison is COBYLA, first-order SPSA, and Adam, using the same declared graph objective, observation IDs, starting angle vectors, and final decoding policy. The QC optimizer review supplies the method details. This ML protocol applies the same headline metrics and timing boundary to all three configurations and the matched classical baselines; optimizer loss is reported separately from clustering quality.

### Instances, Development, and Common Observations

Record the exact breast cancer dataset source/version, feature columns, diagnosis coding, record identifiers, missing-data policy, and row IDs before evaluation. The dataset name alone does not establish a particular public variant, sample count, feature count, or class encoding. Reserve development and evaluation observation sets before selecting settings. Development would establish feasible sample sizes, preprocessing rules, graph parameters, optimizer budgets, and stopping conditions; these would then be frozen. Record any overlap and shared source population. Different subsets of this one dataset remain within-dataset comparisons; disjointness alone does not establish independence or across-dataset generalization.

Within each evaluation observation set, every method would receive the same IDs. If quantum resources limit sample size, classical comparisons would include that same subset. Larger classical-only runs could be supplementary but would not substitute for a matched comparison. Choose subsets without consulting diagnosis labels and retain draw seeds and IDs. Diagnosis labels and record identifiers are excluded from features; labels must not select preprocessing, PCA dimensions, graph settings, optimizers, stopping rules, decoding, or a favorable run. Synthetic shape/no-designed-cluster sweeps are possible future extensions, not part of the initial dataset roster.

Headline Silhouette would use one shared scaled original-feature representation for each observation set, even when PCA or graph embeddings are used for clustering. Align feature rows, predicted labels, and diagnosis labels by the same IDs. Declare the scaling method and fitting population: a deployment-style study would fit preprocessing on development data, whereas a transductive study may apply a prespecified label-free fitting rule within each observation set. Do not mix these designs without identification. A future stability extension would need its own fixed-versus-refitted preprocessing policy.

The official Silhouette interface permits random metric subsampling [the scikit-learn documentation](../02_literature_review/03_evaluation_and_experimental_design/ref.md#scikit-learn-silhouette-score). We propose scoring all observations in the small common instances initially. Any later metric-only subsampling would use recorded common scoring IDs and a renewed validity check.

### Repetitions, Budgets, and Reproducibility

| Control | Provisional starting proposal | Decision before final evaluation |
|---|---|---|
| Fixed-observation stochastic runs | Choose a run count $R$ from a declared development-stage resource budget | Estimate complete-run cost before setting $R$; freeze the count and report every attempted run. Deterministic configurations need one identified run, not artificial repetitions. |
| Common observation sets | Choose affordable breast cancer observation sets without diagnosis-label selection; share their IDs across methods | Freeze sizes, subset seeds, overlap disclosures, and the preprocessing-fit policy before evaluation. |
| DBI | Deferred from the initial experimental outputs | Retain the reviewed formulation and limitations; declare the variant and validity conventions before any extension. |
| Resampling stability | Deferred; no paired-subset fits are scheduled initially | A future pair count, fraction, overlap screen, and budget would require explicit review; current repetitions do not establish resampling robustness. |
| Optimizer and shot budgets | Declare charged objective-estimate limits, stopping rules, shots per circuit, and total shots for COBYLA, SPSA, and Adam | Count every executed gradient setting for Adam as well as ordinary objective estimates and SPSA perturbations; freeze feasible caps during development and record actual usage. |

Select repetition counts after a small feasibility pilot on development observations, once implementations exist. Estimate whole-fit cost, including optimizer evaluations, circuit executions, final shots, and decoding. Reserve resources for fixed-observation runs, noise conditions, and any separate fixed-parameter diagnostics. No resampling allocation is required for the initial campaign. If that extension is later activated, $P$ separately fitted subset pairs require up to $2P$ full fits per method, parent dataset, and configuration, before any nested repetitions.

The matched comparison uses the same affordable observation sets and declared repetition policy for classical and quantum-assisted methods; identify any extra classical-only repetitions separately. Show individual values when very few runs are affordable and avoid strong uncertainty claims. Do not substitute fixed-observation variability for the deferred resampling-stability analysis. Declare any hard resource-stop rule before evaluation and retain failed or incomplete attempts in the accounting.

Budget choices are not statistical-power guarantees. Revise settings during development rather than adapting counts after inspecting final scores. A deterministic seed manifest would identify independent streams for subset draws, initialization, optimizer randomness, compilation, training shots, and final evaluation shots where supported. Equal seed integers across algorithms would not be interpreted as equivalent initial states.

Each eventual run record would identify dataset version and provenance, observation IDs, instance and repetition IDs, software versions, code revision, configuration, preprocessing fit, graph rules, cluster-count/balance constraints, seed assignments, execution mode, and termination reason. Quantum runs would also record circuit compilation settings and the bitstring-to-partition decoding rule, including infeasible outputs. Shared results would use the same run IDs in both course reports.

### Evaluation and Aggregation Procedure

For each reserved observation set, we propose the following sequence:

1. Construct the common observation set and freeze its evaluation representation and reference-label policy.
2. Run all methods under their declared configurations and resource limits. For QAOA, freeze the returned parameters, obtain fresh final shots, and apply the prespecified feasible bitstring-to-partition rule. Keep diagnosis labels and evaluation scores outside parameter/run selection and output decoding.
3. Record task feasibility and observed cluster sizes before scoring. Calculate each metric only when its own conditions hold, retaining a reason for every unavailable score.
4. Report Silhouette, external ARI against the diagnosis labels, and end-to-end runtime as separate main outputs. If suitable aligned reference labels are missing, record external ARI as unavailable with a reason. DBI and resampling-stability scores are not scheduled initially.
5. Repeat fixed-observation runs only as prescribed by the frozen budget. Keep any fixed-parameter noise/mitigation diagnostic separate from clustering quality and runtime.
6. Summarize quality and runtime within each observation set using individual values, median, interquartile range, attempted-run count, valid-score count, and failure count. Preserve individual outcomes and identify summaries conditional on validity.
7. Compare methods on the same observation sets and report overlap/source provenance. Do not pool shots, seed repetitions, or subsets of this one dataset as independent datasets or claim across-dataset superiority.

Invalid outputs, all-singleton partitions, and zero-distance degeneracies retain their previously stated flags. A numeric ARI on an invalid task output does not erase the task failure. Retain failed or excluded attempts in rate denominators and label quality summaries as conditional on valid scores. Report diagnosis/predicted group counts and sizes for small or imbalanced subsets, acknowledging limited evidence. The selected labels do not make ARI a classification-accuracy percentage or establish the only meaningful grouping. No universal combined score, significance claim, or ranking threshold is proposed.

### Quality and Resource Reporting

| Main output | Inputs and proposed use | Interpretation |
|---|---|---|
| Silhouette | Shared scaled original features and predicted labels on the common IDs | Internal geometry; higher is preferred. Its validity conditions still apply. |
| External ARI | Diagnosis labels and predicted labels on exactly the same IDs | Agreement beyond the stated chance baseline; higher is preferred. Label names need not match. |
| Runtime | End-to-end clustering wall time under the common boundary below | Efficiency interpreted alongside quality, failures, and actual resource usage. |

The proposed headline runtime starts with preprocessing the already selected feature table and stops when a partition or a recorded failure is returned. Include method-required graph construction, circuit compilation, classical fitting or quantum optimization and objective evaluations, final quantum sampling, and decoding. Exclude dataset download/loading, metric computation, plotting, and separate fixed-parameter noise/mitigation diagnostics. Report shared setup and optimization-only time as components; if setup is reused, include its recorded cost once in each method's end-to-end total where that setup is required and disclose the accounting. Use the same machine, simulator/backend, timing boundary, and declared threading settings for matched optimizer comparisons. Retain the excluded stages' times separately where relevant.

| Reporting category | Proposed fields | Interpretation |
|---|---|---|
| Quality and validity | Silhouette, external ARI, cluster sizes, reference provenance, and metric-validity reasons | Main scores are separate; diagnosis labels are evaluation-only. |
| Deferred analyses | DBI and resampling stability | Preserve their literature coverage; do not present deferral as observed quality or robustness. |
| Timing components | Main end-to-end runtime, shared setup, optimization-only time, and separately timed metric/diagnostic work | Use the declared boundary and disclose reused setup accounting. |
| Optimization effort | Restarts, iterations, charged objective estimates including derivative settings, gradient method, stopping condition, and actual budget | Count underlying circuit work rather than top-level optimizer/gradient calls; equal iteration counts do not establish matched quantum effort. |
| Quantum circuit resources | Qubits, compiled depth, two-qubit gate count, target/basis, circuit evaluations, and shots | Report both per-circuit quantities and totals where applicable. |
| Execution overhead | Compilation, simulator/device execution, decoding/postprocessing, and queue delay if present | Identify simulator and hardware modes; record queue delay separately. |

Report graph/QUBO objective values and supporting resource counts separately from the three main outputs. Objective improvement does not itself establish better reference agreement or geometry, and runtime alone does not establish matched quantum effort. Any post-optimization ZNE objective-estimation diagnostic in the QC proposal has separate shot/time accounting and does not define an additional decoded partition in this design. Its raw/mitigated objective errors are separate from Silhouette and ARI. Simulator timings are simulator costs, without a quantum-speedup claim.

### Shot Variability and Operation Noise

Finite-shot variability arises from sampling measurement outcomes, including in ideal simulation. PennyLane's measurement documentation distinguishes stochastic samples and counts from probability outputs and describes finite-shot simulation ([measurement guide](../02_literature_review/03_evaluation_and_experimental_design/ref.md#pennylane-measurements)). Gate noise concerns imperfect operations, modeled using error channels in its noisy-circuit tutorial ([noisy-circuit tutorial](../02_literature_review/03_evaluation_and_experimental_design/ref.md#arrazola2021-noisy-circuits)). Readout errors are a separate measurement-error condition; the mixed-state device documents a dedicated readout-error probability ([mixed-state device reference](../02_literature_review/03_evaluation_and_experimental_design/ref.md#pennylane-default-mixed)). From that distinction, increasing shots addresses sampling precision but does not generally remove an operation or readout error. These sources support the terminology without selecting an implementation library.

We propose the following conditions, subject to feasibility and the optimizer/noise review:

| Condition | Purpose | Proposed controls |
|---|---|---|
| Ideal finite-shot execution | Describe variation from finite measurements | Fixed compiled circuit and parameters; repeat sampling with recorded seeds and shot counts. |
| Gate-noisy finite-shot execution | Assess the declared gate-error model alongside sampling | Match circuit, parameters, decoding, and shot budget to the ideal condition; record error channels and probabilities. |
| Readout-error sensitivity, if included | Avoid attributing measurement-assignment errors to gate noise | Identify readout-only or combined conditions explicitly. |

A fixed-circuit diagnostic would keep parameters and the compiled gate sequence unchanged across conditions. Full optimizer reruns under each condition would be a separate end-to-end comparison, since they also change the optimization trajectory. Physical hardware observations would require backend/calibration timestamps and repeated measurements; a simulator seed would not be presented as control over hardware measurement randomness. Any exact-probability or exact-expectation diagnostic would be labeled separately from finite-shot results and would not be counted as a sampled run.

### Reconciliation and Current Limits

| Related review | Required agreement before final evaluation | Current treatment |
|---|---|---|
| Preprocessing and dimensionality reduction | Breast cancer dataset identity/coding, feature exclusions, scaling, fit population, missing-data policy, and PCA settings | Shared original-space Silhouette proposed; diagnosis labels excluded from input features and tuning; detailed preprocessing decisions remain pending. |
| Clustering and similarity graphs, together with QAOA formulation | Graph construction, cluster count, balance constraints, objective, and feasible output decoding | Compare the same declared task; do not assume every method supports unrestricted $k$ or unseen-point assignment. |
| Optimizers and noise | Main output list, common IDs, runtime boundary, objective/shot budgets, stopping rules, compilation target, execution modes, and diagnostic costs | Silhouette, external ARI, runtime, and deferred DBI/resampling scope aligned with the QC proposal; remaining numerical and execution choices are open. |

The main output list and runtime boundary are aligned with the QC optimizer/noise proposal. Dataset metadata, preprocessing, task/decoding conventions, feasible repetition counts, and execution settings still need final agreement. Different subsets of the breast cancer dataset provide limited within-dataset evidence, not independent-dataset validation. No algorithms, benchmarks, or project performance results are presented.

# Architecture verification

Checked local QCluster-Lab commit `f407cfb5a5178d84699b91551176b463d6afc704` on Dec. 3, 2026: `src/quantum_clustering/`, `app/backend/qcluster_api/app.py`, `app/backend/README.md`, `app/frontend/package.json` and `app/frontend/src/api/index.ts`. The frontend's `createApiClient` returns a fixture client; live connection is not asserted. Notebook and configuration paths are relative to the separate development repository.
