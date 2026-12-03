This chapter first explains the dataset and the meaning of its measurements, providing the foundation for the methods that follow. Understanding the observation unit and feature summaries helps interpret the representations and clustering results described later. The chapter next presents the pipeline, its representations, clustering branches, and evaluation protocol.

### The WDBC dataset and its observation unit

The Wisconsin Diagnostic Breast Cancer (WDBC) dataset contains 569 records derived from digitized images of fine-needle aspirates of breast masses. A fine-needle aspirate is a sample of cells collected from a breast mass using a thin needle. A cell nucleus is a structure containing genetic material. Each record represents a case/image and summarizes measurements of cell nuclei visible in that image; it is not a measurement of a single nucleus or a sequence of measurements over time. UCI reports 30 numerical features, an identifier, and a reference diagnosis for each record: 357 benign (B, noncancerous) and 212 malignant (M, cancerous) [[1]](ref.md#wolberg1993).

An identifier keeps a sample traceable but is not a numerical feature. For the core unsupervised clustering experiment, the diagnosis is also excluded from feature inputs, preprocessing, graph construction, and tuning. It may be retained separately for external evaluation. The resulting groups describe patterns in the selected measurements; a cluster label is not a diagnosis, and this research system is not a diagnostic tool.

### From nuclei to thirty features

Figure X provides qualitative examples of stained cell nuclei from fine-needle aspirate smears. The left image shows nuclei that appear more uniform, while the right shows greater variation in shape and size within the image. These examples illustrate the kinds of visual properties described by the features; they are not a diagnostic rule and are not mapped to specific WDBC rows.

![Examples of benign and malignant fine-needle aspirate smears with stained nuclei](03_figures/benign-vs-malignant.jpg)

**Figure X.** Examples of stained breast-mass aspirate smears. Source: Fig. 3 of Sizilio *et al.* [[2]](ref.md#sizilio2012-fna-fuzzy), reproduced under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).

UCI lists ten measurements for each nucleus, summarized in Table X. They describe size, shape, boundary, and image texture; the source does not specify physical units for these values [[1]](ref.md#wolberg1993).

Table X. Ten per-nucleus feature families in WDBC [[1]](ref.md#wolberg1993)

| Feature | What it describes |
| --- | --- |
| Radius | Average distance from the nucleus center to points on its boundary. |
| Texture | Variation of grayscale intensity within the nucleus, measured by standard deviation. |
| Perimeter | Length of the nucleus boundary. |
| Area | Area enclosed by the nucleus boundary. |
| Smoothness | Local variation in boundary radius. |
| Compactness | A measure relating perimeter to area. |
| Concavity | Extent of inward portions of the contour. |
| Concave points | Count of inward portions of the contour. |
| Symmetry | Degree of symmetry in the nucleus shape. |
| Fractal dimension | A measure related to boundary complexity. |

For each feature family, the dataset gives three image-level summaries: the **mean** across nuclei, the **standard error** (SE), and the **worst** value. The mean describes a typical level; SE expresses uncertainty in that mean and is influenced by both variation and the number of nuclei measured. The upper-end summary can reveal large values within a subset that the mean alone may conceal. SE describes uncertainty in an estimated mean; it is not the standard deviation itself or a measurement of instrument failure. As a general statistical illustration, for independent observations with sample standard deviation $s$ and count $m$, the conventional estimated SE of their mean is $\frac{s}{\sqrt{m}}$. The UCI description does not establish the exact extraction and SE calculation pipeline, so this formula is explanatory rather than a verified reconstruction of its values.

“Worst” is UCI's name for the mean of the three largest nucleus-level values for that feature. It is not a malignant verdict, the single maximum, or necessarily a summary of the same three nuclei for every feature. The released table contains these summaries rather than the original individual nucleus measurements, so those underlying measurements cannot be reconstructed from a row alone [[1]](ref.md#wolberg1993).

The two levels of averaging can be easy to confuse. A nucleus's radius is itself an average of distances from its center to boundary points; **mean radius** then summarizes nucleus radii across the image. Likewise, texture is already a standard deviation of grayscale values within one nucleus; the mean, SE, and worst texture fields summarize nucleus-level texture values across the image. These are different operations on different collections of values.

As a fictional example, suppose four nucleus-level radii are 10, 12, 14, and 16 in arbitrary units. Their mean is 13; the sample standard deviation is $\sqrt{\frac{20}{3}}$, and the conventional SE is approximately 1.291. The worst summary is $\frac{12+14+16}{3}=14$. This example illustrates the definitions only; it is not an actual patient record or evidence of the dataset's precise SE procedure.

The UCI fields `radius1`, `radius2`, and `radius3` represent mean, SE, and worst radius respectively. The development data loader uses the clearer ordered names `mean_radius`, `se_radius`, and `worst_radius`; the same three-block pattern applies to the other feature families. Naming and feature order must be preserved with fitted transforms and sample identifiers.

### Implications for the quantum-assisted pipeline

The 30 summaries have different ranges and can be correlated: several, for example, describe related aspects of nucleus size. Scaling determines how strongly each feature contributes to a distance. Principal component analysis (PCA) can compress correlated variation into fewer coordinates, but the resulting representation changes the distances used to construct similarity weights. The graph and the clustering objective therefore depend on the fitted scaling, retained dimensions, and selected samples. Retaining variation alone does not establish that the resulting groups are meaningful.

Table X. Roles of dataset fields in the quantum-assisted pipeline

| Dataset field | Role in the pipeline |
| --- | --- |
| Case or image record | One sample becomes one graph vertex and one QAOA assignment bit. |
| Numerical feature | A coordinate used in scaling and, when selected, PCA and graph construction. |
| Diagnosis | A separate reference label reserved for evaluation; excluded from clustering inputs. |

For $n$ selected cases and $d$ retained feature coordinates, the feature matrix has shape $n\times d$. Its rows represent cases and its columns represent features; PCA can reduce the number of columns without removing cases. For example, selecting eight cases with 30 features gives an $8\times30$ input matrix. Reducing it to two coordinates gives an $8\times2$ matrix, while the QAOA assignment problem still uses eight logical assignment qubits, one for each case. These numbers illustrate the mapping and do not describe a new experiment.

The separate quantum PCA demonstration has a different purpose and register. It selects two original features, constructs their $2\times2$ feature covariance matrix classically, and supplies an operator derived from that matrix through controlled gates. The two-dimensional feature space uses one target qubit; the default phase-estimation circuit adds eight phase qubits, for nine qubits in that demonstration. Individual cases are not loaded as amplitude-encoded input states in this circuit. The illustrative eight-qubit QAOA register and the nine-qubit quantum PCA circuit belong to separate stages, so their counts should not be treated as the same register. Neither a PCA coordinate nor a cluster label is a medical diagnosis.
