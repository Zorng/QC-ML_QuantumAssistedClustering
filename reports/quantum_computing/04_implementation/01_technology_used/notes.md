# Technology verification

Checked the development repository at commit `01921e54ffebdee35a05ec8953ce2b8d8277627f` on Dec. 4, 2026: `pyproject.toml`, `app/frontend/package.json`, `docs/full_feature_quantum_pca.md` and the PCA and QAOA source modules. The structured full-feature simulator uses NumPy/SciPy; Qiskit is used for independent small-circuit validation. The source commit was verified locally; online GitHub and Cambodia access were not independently tested.

Selected deployment technologies: Hugging Face Spaces for the static frontend and Tailscale Funnel for public HTTPS access to the Mac backend. Their configuration and deployment have not yet been verified. Official documentation: [Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel) and [Hugging Face static Spaces](https://huggingface.co/docs/hub/spaces-sdks-static).
