# CUMCM 2022 C Modeling Idea Report

## 1. Modeling Essence

This problem is a compositional-data analysis task with linked weathering, classification, clustering, unknown identification, and association-analysis stages. The modeling essence is not "choose a machine-learning classifier"; it is to preserve the constant-sum data structure and then connect all downstream models through identical preprocessing and traceable interfaces.

## 2. Candidate Modeling Ideas

| Route | Core idea | Data demand | Implementation difficulty | Interpretability | Main risk |
|---|---|---|---|---|---|
| Conservative and stable | Official validity audit, normalization, CLR/ILR where feasible, simple factor tests, interpretable classifier, clustering with variable-selection checks. | official xlsx only | medium | high | Need careful zero handling and small-sample caveats. |
| Moderate innovation | Composition-aware preprocessing plus bootstrap distribution matching, random forest/PLS-DA classifier, feature importance, cluster stability, transformed association. | official xlsx plus reproducible code | medium-high | medium-high | More model choices require more audit. |
| High-risk high-reward | Full compositional statistical model, Dirichlet/Bayesian restoration, network inference for components. | high-quality assumptions and enough time | high | medium | Overbuilt for small samples and hard to explain. |

## 3. C155 Author Route

C155 follows a moderate route:

```text
valid-row filtering
-> normalization and CLR-like transformation
-> chi-square/Yates tests
-> descriptive weathering statistics
-> clustering-derived weathering stages and trend restoration
-> decision-tree type classification
-> R-type variable clustering and Q-type sample clustering
-> unknown-sample classification with clustering cross-check
-> grey relational analysis
```

This route is coherent and official-aligned on compositional-data awareness, but numerical results and code are not reproduced.

## 4. Official Guidance Contrast

The official guidance emphasizes:

1. compositional data must be handled differently from ordinary independent variables;
2. CLR/ILR transformation is a natural route;
3. weathering restoration has no paired samples and therefore needs distribution-matching assumptions;
4. Q2 type classification is supervised, subclassification is unsupervised;
5. variable selection affects clustering distance;
6. raw compositional correlation can be misleading.

Therefore, future solutions should prioritize transformation, interface consistency, and assumption disclosure before choosing advanced models.

## 5. Models or Routes That Should Not Be Used

1. Raw machine learning directly on unprocessed percentages without explaining composition constraints.
2. Weathering restoration framed as paired supervised prediction when no paired samples exist.
3. Perfect classifier claims without small-sample validation.
4. Clustering all variables without variable-selection or cluster-count justification.
5. Raw Pearson correlation on component percentages without closure-effect discussion.
6. Grey relational analysis used as a decorative association model without explaining what it measures.

## 6. Minimum Feasibility Tests

| Candidate route | Minimum test |
---|---|
| Conservative | Verify sheet schema, invalid rows, transformed matrix, one factor test, and one classifier prediction interface. |
| Moderate | Add bootstrap or perturbation checks for restoration/classification/clustering and compare two feature sets. |
| High-risk | Demonstrate clear improvement or interpretability over the moderate route and show uncertainty estimates. |

## 7. Recommended Route

Recommended main route for future competition use:

```text
official workbook audit
-> compositional preprocessing with zero-handling note
-> factor association tests with applicability checks
-> weathering distribution-matching model with limitations
-> interpretable classifier plus validation
-> variable-selected clustering with cluster metrics
-> unknown prediction through same preprocessing interface
-> transformed-space component association
-> sensitivity and limitation tables
```

Backup route:

```text
normalization
-> simple transformed statistics
-> decision tree/logistic classifier
-> k-means or hierarchical clustering
-> perturbation validation
```

Use complex compositional network or Bayesian models only when the team can implement, explain, and validate them quickly.
