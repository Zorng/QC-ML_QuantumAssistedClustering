This chapter connects the logical pipeline to the software used to run and inspect experiments. The modules, interface and records have distinct responsibilities, as summarized in Table X. The status described here is based on the recorded development revision [[1]](ref.md#qcluster-software).

### System architecture

**Table X. Software layers and their roles.**

| Layer | Role and implementation |
| --- | --- |
| Reusable methods | `src/quantum_clustering/` contains dataset preparation, scaling, PCA, graph, clustering, QAOA, optimization and evaluation modules. |
| Experiments and records | Configuration files and notebooks select settings; experiment and run-record modules retain configuration, results, status and provenance. |
| Backend | `app/backend/` provides a FastAPI interface over the existing experiment functions and run records. |
| Frontend | `app/frontend/` contains a React interface; its current API client supplies fixture data. Connecting it to the live backend remains future work. |

Notebooks and the backend invoke the reusable experiment functions, which produce the same run-record format. The backend exposes recorded results for retrieval and export through its interface. Classical preprocessing and score construction are performed outside the quantum circuits. The quantum routines in the reported studies use simulators, and their circuit resources are interpreted separately from classical preparation and reconstruction. The result subsections that follow describe the configurations and evidence for each experiment; a completed backend does not by itself imply an integrated live frontend.

### Technology stack

The classical numerical pipeline uses Python with NumPy, SciPy and scikit-learn. Qiskit supplies the circuit simulation used by the two-feature quantum PCA demonstration, while PennyLane supports the QAOA and noise simulations. Pandas, Matplotlib and Jupyter notebooks support inspection, plotting and reproducible experiment workflows. The frontend uses React and TypeScript with Vite; the backend uses FastAPI. These components have different responsibilities and their presence does not establish that the fixture-based frontend is connected to the backend [[1]](ref.md#qcluster-software).
