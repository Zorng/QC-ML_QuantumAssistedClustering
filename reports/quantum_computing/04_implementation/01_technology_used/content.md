The project combines numerical computation, quantum simulation and an interactive application. Table X identifies the main technologies and their roles in the implementation.

**Table X. Technologies used and their project roles.**

| Technology | Project role |
| --- | --- |
| Python, NumPy and SciPy | Reusable data preparation, numerical transformations, linear algebra and optimization support. |
| scikit-learn | Classical clustering and evaluation functions used in the comparison pipeline. |
| Qiskit | Gate-circuit simulation for the earlier two-feature quantum PCA validation. |
| Structured NumPy/SciPy simulator | Ideal phase-estimation and measured-state reconstruction for the full-feature PCA study; it is not a Qiskit hardware execution. |
| PennyLane | QAOA circuits and ideal or noisy simulation. |
| Pandas, Matplotlib and Jupyter | Notebook-based inspection, experiment tables and figures. |
| React, TypeScript, Vite and Tailwind CSS | Browser interface, typed client, development server and styling. |
| FastAPI | HTTP endpoints for validation, run submission, status and result retrieval. |
| Hugging Face Spaces | Selected host for the compiled React frontend. |
| Tailscale Funnel | Selected public HTTPS tunnel connecting the hosted frontend to the FastAPI backend on the Mac. |

The hosting and tunnel configuration is selected but has not yet been verified as deployed. Quantum experiments reported here use simulators. Classical preparation, measurement processing and projection are included as separate parts of the workflow; the presence of a quantum software library does not imply execution on quantum hardware.
