# Runtime architecture verification

Checked the development repository at commit `01921e54ffebdee35a05ec8953ce2b8d8277627f` on Dec. 4, 2026: `app/frontend/README.md`, `app/frontend/src/api/index.ts`, `app/frontend/vite.config.ts`, `app/backend/README.md`, `app/backend/qcluster_api/app.py` and `jobs.py`. The default frontend mode is fixture replay; live mode uses the HTTP client and the local Vite proxy or configured API base. The backend queues work on one local worker and keeps job and result records in files. The diagram is a conceptual local runtime topology, not a hardware inventory or deployment claim. Online GitHub and Cambodia access were not independently tested.

The MacBook Pro, Apple M5 and 24 GB unified-memory specification was supplied by the user as the local setup. It has not been independently verified as the host for every earlier run; consult each experiment record for available environment details.

The selected design serves the compiled frontend from Hugging Face Spaces and routes browser API requests to the Mac through Tailscale Funnel. This deployment, its cross-origin configuration and public access controls have not been verified; the earlier local Vite proxy remains a development arrangement.
