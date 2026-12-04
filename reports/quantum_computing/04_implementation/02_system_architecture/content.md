The runtime architecture describes where the interface, services, computations and files operate. It complements the logical pipeline by showing how a user or notebook invokes that pipeline. Figure X depicts the local application arrangement; it does not assert a particular hardware specification or cloud deployment.

```mermaid
flowchart LR
    subgraph Local[Local computer]
    B[Browser: React interface] -->|live HTTP requests| V[Vite development server and API proxy]
    V -->|API requests| A[FastAPI backend]
    A --> J[Local job executor]
    J --> P[Reusable Python pipeline]
    N[Jupyter notebook kernel] --> P
    D[Dataset files] --> P
    P --> R[Result and run-record files]
    J --> R
    A -->|retrieve status and exports| R
    end
```

**Figure X.** Local runtime architecture for application and notebook execution. The frontend can also use fixture mode, in which example records are replayed without running the pipeline.

In live mode, the browser sends requests through the Vite proxy or a configured API address to FastAPI. The backend validates submissions and queues work for a local job executor, which invokes the shared Python methods. Dataset files provide inputs; results and job records are stored on the local filesystem and can be retrieved or exported through the API. A notebook kernel is an alternative caller for the same reusable methods. Fixture mode is separate from live execution.

The live interface supports the existing clustering run workflow. The full-feature PCA and zero-noise-extrapolation studies are separate notebook workflows and are not represented here as integrated application controls. The runtime layout does not require a database or quantum processor for the reported simulator experiments.

### Execution environment

The reported local setup is a MacBook Pro with an Apple M5 processor and 24 GB of unified memory. When the application and backend run locally, the backend and its simulator execute on that machine; a notebook may instead run in a different environment. This description does not establish which machine produced every earlier result. Operating system, Python and library versions, and thread settings belong to each run's provenance where available; missing details are not inferred from the machine model. Runtime depends on that environment, while reported logical resource counts have separately defined meanings.

Fixture mode replays example records without executing an algorithm. Synthetic interface fixtures are not benchmark evidence, and a saved real result retains the provenance of the environment in which it was produced.
