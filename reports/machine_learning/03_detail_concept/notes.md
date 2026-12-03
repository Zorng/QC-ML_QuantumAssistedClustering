# Dataset foundation notes

- The UCI record identifies 569 cases, 30 numerical features, and a diagnosis field; the original description specifies the image-level mean, SE, and mean of the three largest values, plus the B/M distribution. The fictional four-value calculation illustrates a conventional SE and is not a reconstruction of UCI's original computation.
- The UCI citation metadata lists both “Nick Street” and “W. Street” separately. Its original dataset description identifies W. Nick Street alongside William H. Wolberg and Olvi L. Mangasarian; reconcile the duplicate listing and publication/donation dates during final bibliography review. The earlier `wolberg1993` key is retained to identify this dataset across topics. The cited original research paper has not been read for this section.
- Table X is a placeholder for final report numbering. The row-level provenance, original ID strings, and implementation feature names should be checked against the actual dataset and development version during final assembly. Labels remain separate and evaluation-only for clustering.


Assembly order after the dataset foundation: `02_pipeline_overview/`, `03_preprocessing_and_representation/`, `04_graph_and_clustering/`, `05_optimization_and_evaluation/`.
