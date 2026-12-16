This chapter introduces the study of quantum-assisted clustering and the reasons for comparing it with classical approaches. It outlines the central research problem, the practical constraints that shape the investigation, and the project goal and objectives that guide the work.

## Presentation of Project

Quantum Assisted Clustering investigates how quantum computing techniques can contribute to a clustering pipeline. Clustering is an unsupervised machine learning task: it groups samples according to their features without using known class labels to form the groups. The core project studies two-group assignments using a similarity graph, in which each sample is a vertex and weighted connections express how similar pairs of samples are. This report examines the quantum representations, algorithms, experimental results, and resources of the clustering pipeline. The dataset foundation in Section III explains the case-level inputs used in this study.

The planned quantum-assisted approach expresses a graph partition as a binary optimization problem. Its objective penalizes separating similar samples and adds a soft preference for balanced group sizes. This objective can be represented as a quadratic unconstrained binary optimization (QUBO) problem and mapped to an Ising cost Hamiltonian, whose low-energy states correspond to low-cost assignments. The Quantum Approximate Optimization Algorithm (QAOA) uses alternating parameterized quantum operations to search for approximate solutions, with classical computation used to select the parameters [[1]](ref.md#farhi2014-qaoa). A measured bit string represents a candidate grouping.

## Problematic

The project examines how clustering quality and computational resource use vary across selected combinations of pipeline components under practical constraints. Assessing the returned groups requires considering the graph objective alongside the clustering quality measures. Feature scaling, the similarity graph, and the balance penalty shape the objective. The soft balance penalty can permit a single-group assignment, which is invalid for two-cluster evaluation.

Classical principal component analysis (PCA) reduces the number of feature dimensions by projecting data onto directions of high variation. Quantum PCA approaches seek related spectral information using quantum states. The method proposed by Lloyd, Mohseni, and Rebentrost assumes access to copies of a quantum state and produces information about its principal directions in quantum form [[2]](ref.md#lloyd2014-qpca). Applying such ideas to classical data also requires accounting for state preparation and obtaining usable classical coordinates for graph construction. A phase-estimation circuit alone does not complete that pipeline, and the costs of preparation, measurement, and reconstruction may be substantial.

The motivation is that a quantum state can represent a feature space of dimension $d$ using $\lceil\log_2 d\rceil$ feature qubits after padding to a power of two, and quantum spectral methods can exploit suitable access to that state [[2]](ref.md#lloyd2014-qpca). This compact register alone does not make a classical-data pipeline efficient: loading, controlled operations, required precision, and classical readout must also be counted. A fair test compares the complete task against an appropriate efficient classical PCA method, including producing the coordinates needed by the graph. The present two-feature simulation checks the method and its accuracy under a fixed budget; it does not measure a scaling advantage.

QAOA results also depend on circuit depth, parameter optimization, and measurement. A finite number of measurements introduces sampling variability even in an ideal simulator; simulated gate or readout noise is a separate effect. Optimizing an expected cost does not guarantee a globally optimal assignment, and the measured assignment returned by a selection policy has its own cost. Simulation results must be identified as such and cannot be presented as measurements from quantum hardware.

## Project Goal

The goal is to develop a reproducible experimental system for exploring how classical and quantum-assisted components work together in a clustering pipeline. The study compares selected combinations of feature scaling, data representation, and clustering method on matched inputs. The QAOA experiments also explore classical optimizer choices and simulated noise under specified conditions. The analysis describes patterns and trade-offs in clustering quality and resource use within the configurations and budgets tested.

A planned interactive application will use a FastAPI backend and React frontend, with prepared experiments and defaults for ordinary use and advanced controls for detailed studies. It will support inspection of configurations and results, while run identifiers, configurations, seeds, and development versions provide traceability. Reusable algorithms will be maintained separately from the interface. A secondary semi-supervised binary classification experiment belongs to a separate application mode and does not replace the core clustering study.

## Project timeline

The project spans three weeks, from Friday 13 November to Friday 4 December 2026. In Figure X, the start and the ends of weeks 1, 2 and 3 correspond to 13 November, 20 November, 27 November and 4 December, respectively. The activities overlap: topic and dataset selection begin first, followed by literature review, notebook-based pipeline development and report drafting. Application work and final report and presentation preparation take place in the later part of the period.

![Project timeline showing overlapping activities over three weeks](01_figures/timeline.jpg)

**Figure X.** Project timeline from 13 November to 4 December 2026.

## Project Objectives

The project objectives and their expected outputs are summarized in Table X.

Table X. Project objectives and expected outputs

| Objective | Expected output |
| --- | --- |
| Formulate the similarity-graph objective as QUBO and Ising representations. | Equivalent objective costs verified on small assignments. |
| Compare classical and quantum PCA on common data. | Matched representation and accuracy checks, with preparation, precision, readout and resource costs documented; scalability remains a separate question. |
| Evaluate QAOA with literature-informed classical optimizers. | Optimizer comparisons recording expected cost, returned assignment cost, sampling, and resource budgets. |
| Explore selected combinations of feature scaling, representation, and clustering method. | Matched comparisons of clustering quality and resource use for K-Means, spectral clustering, and QAOA, with separate fixed-angle noise comparisons. |
| Provide an interactive and reproducible experiment workflow. | Application controls and result views, with traceable experimental exports. |
