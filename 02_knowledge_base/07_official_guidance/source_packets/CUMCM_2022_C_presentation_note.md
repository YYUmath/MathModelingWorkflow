# CUMCM 2022 C Presentation Note

## 1. Source

- Source case: `CUMCM_2022_C_case_study`
- Source paper: C155 official excellent paper
- Source guidance: `CUMCM_2022_C_official_guidance_note.md`

## 2. Reusable Presentation Features

| Feature | Why useful | Caution |
|---|---|---|
| Abstract starts with data preprocessing | It signals that composition constraints drive the whole model. | Do not bury validity filtering and transformations as minor details. |
| Q2-to-Q3 reuse is explicit | The unknown-sample task naturally follows the classifier. | Must state identical preprocessing for known and unknown samples. |
| Variable selection is discussed before subclass clustering | It makes clustering more defensible. | Avoid overclaiming subclass meaning with small samples. |
| Model limitations are present | The paper notes assumptions and sensitivity. | Limitations should explicitly mention unpaired weathering data and composition closure. |

## 3. Official Guidance Presentation Warnings

The official guidance suggests future papers should clearly show:

1. official valid-data filtering and rows removed;
2. compositional-data transformation and zero-handling;
3. chi-square applicability or alternative exact tests;
4. unpaired-data assumption for weathering restoration;
5. variable-selection logic for subclass clustering;
6. sensitivity and stability evidence for classification and clustering;
7. composition-aware association analysis for Q4.

## 4. Reusable Abstract Pattern

For compositional-data classification problems, a strong abstract can follow:

```text
data property and cleaning
-> composition-aware transformation
-> factor/weathering analysis
-> classification and subclassification route
-> unknown-sample identification
-> association comparison
-> validation and sensitivity evidence
```

Avoid opening the abstract with a list of model names only. The reader should see why each model is needed and how outputs feed the next task.

## 5. Recommended Figures and Tables

| Artifact | Purpose | Required evidence |
|---|---|---|
| data-audit table | Trace official valid-data rule and removed rows. | sheet dimensions, invalid row IDs, missing-value rule. |
| transformed-space boxplot or distribution plot | Show weathering/type composition differences. | same preprocessing across groups. |
| classifier rule or feature-importance table | Explain type classification. | validation metrics and small-sample caution. |
| subclass clustering plot/table | Explain subclasses. | selected variables and cluster metric. |
| unknown identification table | Report Q3 predictions. | classifier route and sensitivity. |
| association heatmap | Compare component relationships by type. | transformed or composition-aware association. |

## 6. What Should Not Be Generalized

- Do not reuse C155's exact wording.
- Do not copy exact decision-tree thresholds without reproduction.
- Do not present grey relational analysis as the default Q4 answer.
- Do not present restored weathering values as measured truth.
- Do not use perfect classifier metrics without explaining sample size and validation design.
