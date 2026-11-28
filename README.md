# Colorectal cancer miRNA biomarker analysis

Research reproduction portfolio | Deveshwar Naskar | 2026

## Objective
Explore the reproducibility of a published nine-miRNA colorectal cancer biomarker signature across independent public gene-expression datasets.

## Methodology
- Harmonize probe identifiers, expression orientation and sample annotations.
- Compare differential expression across studies and combine statistical evidence using Fisher's method.
- Explore regularized feature selection and recursive feature elimination.
- Evaluate classification using ROC-AUC and cross-validation, recognizing that selecting features before splitting can produce optimistic results.

## Public references
- Original study: https://doi.org/10.3389/fgene.2020.00192
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE28364
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE38389
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE48267

This is a portfolio overview of the completed reproduction exercise, not a clinical validation or a release of the underlying research pipeline, raw data or unpublished results. The accompanying example demonstrates Fisher p-value aggregation with synthetic numbers, not patient data or original results.

The example was prepared for this portfolio. The original authors and data providers retain their respective rights; obtain datasets directly from GEO subject to applicable terms.
