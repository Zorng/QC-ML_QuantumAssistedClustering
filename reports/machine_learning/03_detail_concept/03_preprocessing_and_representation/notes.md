# Method notes

The software is a two-feature, ideal finite-shot QPE and tomography demonstration with a classically constructed covariance operator. Its feature-space covariance and target qubit differ from sample-space Gram encoding or a QAOA assignment register. Preprocessing fit population, input IDs, feature order, scaling, and the retained dimension must be matched. Classical PCA signs and degenerate subspaces are not unique. The two arXiv papers provide theoretical context; the software does not implement density-matrix exponentiation.

Resource framing: Lloyd et al., [open preprint](https://arxiv.org/html/1307.0401v2), especially paragraphs on state copies, accuracy and vector access, was rechecked Dec. 3, 2026. Feature-register size alone omits access, precision and output costs. This is a comparison rationale, not a measured runtime scaling result; access from Cambodia was not tested.
