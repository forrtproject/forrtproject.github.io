---
title: "FORRT Replication Database (FReD)"
description: "Explore and download paired effect sizes and other statistics from original studies and their replications in the social and behavioural sciences."
database_name: FReD
lede: "An open database of effect sizes from original studies and their replications, primarily in psychology and related fields."
glance:
  - term: Unit of analysis
    detail: One original effect paired with one replication effect.
  - term: Download formats
    detail: CSV and Excel, with a codebook and release notes.
jump_links:
  - url: "#data-and-coverage"
    label: Data and coverage
  - url: "#using-the-data"
    label: Using the data
  - url: "#how-to-cite"
    label: How to cite
---

## Data and coverage

FReD records how individual findings fared when researchers tested them again with new data. Each record links the original and replication papers and includes effect sizes, sample sizes, and p-values where available. One paper can report several effects or replication studies. [FLoRA](/replication-hub/flora/) tracks reproduction and replication reports across a broader range of disciplines at the level of linked papers.

FReD draws on published replication projects, community submissions, and literature searches. For the SMART Competition dataset, two curators independently coded each FORRT entry and a curator or core team member validated it. Current releases also include effects from the Center for Open Science’s SCORE programme. The Center for Open Science funded part of the work. The dataset remains available for reuse while expansion is paused. See the [SMART Competition data report on Zenodo](https://zenodo.org/records/24461607/files/smart_data_report.html) for the coding process and the [FReD release notes on GitHub](https://github.com/forrtproject/fred-data/tree/main/release/fred) for later changes.

## Using the data

Use the Explorer to compare effect sizes, view forest plots, and see how the same replication can be classified under different definitions of success. The codebook explains how the authors’ reported outcomes and statistical information are represented. The [guide to assessing replication success](https://forrt.org/fred/articles/success_criteria.html) explains what each criterion measures.

Rows can share the same sample or original effect, so account for dependencies when combining results. The entries reflect the studies and effects the collection process found and selected. Replication rates calculated from these entries describe the collection.

## How to cite

Cite the DOI for the version you used. The citation and codebook are included with each [FReD release on Zenodo](https://doi.org/10.5281/zenodo.24461606). For background on the database, see [Röseler et al. (2024)](https://doi.org/10.5334/jopd.101).

If you expect to benefit from using these data, for example in a grant application, please consider [emailing Lukas Röseler](mailto:lukas.roeseler@uni-muenster.de) about involving members of the FORRT community.

{{< license type="cc-by" text="The FReD dataset is available under a [CC BY 4.0 licence](https://creativecommons.org/licenses/by/4.0/)." >}}
