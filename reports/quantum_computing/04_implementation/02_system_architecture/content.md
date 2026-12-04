The runtime architecture connects the hosted interface to the local computation pipeline. Figure X shows the selected deployment design; its configuration and deployment have not yet been verified.

```mermaid
flowchart LR
    subgraph HF[Hugging Face Spaces]
    H[Compiled React frontend]
    end
    subgraph User[User device]
    B[Browser]
    end
    F[Tailscale Funnel public HTTPS endpoint]
    subgraph Mac[Mac]
    A[FastAPI backend]
    J[Local job executor]
    P[Python pipeline and simulators]
    N[Jupyter notebook kernel]
    D[Local dataset files]
    R[Local results and run records]
    A --> J --> P
    N --> P
    D --> P
    P --> R
    A -->|retrieve status and exports| R
    end
    H -->|static assets| B
    B -->|HTTPS API requests| F
    F --> A
```

**Figure X.** Selected deployment architecture for the hosted interface and local computation pipeline.

Hugging Face Spaces serves the compiled frontend to the user's browser. In live mode, the browser sends API requests through the public Tailscale Funnel endpoint to FastAPI on the Mac; the static frontend host does not execute those requests. The backend validates submissions and queues work for the shared Python pipeline. Datasets and results remain on the Mac, while a notebook kernel can invoke the reusable methods separately. Vite's proxy is used for local development rather than as the production connection.

For live computation to be available, the Mac must be awake and online, with the backend and tunnel running. The backend must permit the actual hosted frontend origin through its cross-origin configuration, and public run access requires suitable access controls before deployment. Fixture mode instead replays example records without executing an algorithm; it is distinct from an unavailable live backend.

The live interface supports the existing clustering run workflow. The full-feature PCA and zero-noise-extrapolation studies remain separate notebook workflows and are not represented here as integrated application controls. The reported quantum experiments use simulators.

### Execution environment

The reported local setup is a MacBook Pro with an Apple M5 processor and 24 GB of unified memory. When the application and backend run locally, the backend and its simulator execute on that machine; a notebook may instead run in a different environment. This description does not establish which machine produced every earlier result. Operating system, Python and library versions, and thread settings belong to each run's provenance where available; missing details are not inferred from the machine model. Runtime depends on that environment, while reported logical resource counts have separately defined meanings.

Fixture mode replays example records without executing an algorithm. Synthetic interface fixtures are not benchmark evidence, and a saved real result retains the provenance of the environment in which it was produced.
