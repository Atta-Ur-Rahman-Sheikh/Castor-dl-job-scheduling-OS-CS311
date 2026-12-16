<img align="right" width="23%" src="docs/assets/gpu.svg" alt="Training jobs scheduled across four GPU lanes">

# Castor · GPU Job Scheduling

![Python](https://img.shields.io/badge/Python-12675C?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-CC5035?style=for-the-badge&logo=pytorch&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-245B99?style=for-the-badge&logo=kaggle&logoColor=white)
[![MIT license](https://img.shields.io/badge/License-MIT-168774?style=for-the-badge&labelColor=142B2A)](LICENSE)

*Should a training job share a busy GPU now or wait for one of its own?*

[**Report**](docs/report.pdf) · [**Slides**](docs/presentation.pdf) · [**Full notebook**](notebooks/castor.ipynb) · [**Demo**](notebooks/demo.ipynb) · [**Graphs**](results/figures) · [**Tables**](results/tables)

<br clear="right">

We reproduced [Castor](https://doi.org/10.1109/TCC.2025.3624752) for CS311 Operating Systems at GIKI. We profiled 14 models on Kaggle Tesla T4 GPUs and replayed jobs from the Philly and Venus traces in a cluster simulator.

![Workflow from GPU measurements and job traces through simulation, three scheduling studies and paired evaluation](docs/assets/workflow.png)

## When did sharing pay off?

In our [paired experiments](results/tables/table_novelty_summary.csv), Castor reduced mean job completion time on 32 GPUs. On 128 GPUs, shortest job first (SJF) with exclusive GPU access finished jobs faster on average.

| Mean completion time vs. SJF | Philly | Venus |
|:--|--:|--:|
| 32 GPUs · 10 seeds | **24.9% lower** | **26.2% lower** |
| 128 GPUs · 6 seeds | 12.5% higher | 35.7% higher |

## Our three extensions

On the simulated **128-GPU Philly** cluster, we tested three ways scheduling decisions could go wrong.

- **[Prediction error](results/figures/figN1_robustness_to_prediction_error.pdf)** — Random errors of up to ±40% raised mean completion time by 10.2% compared with perfect slowdown estimates.
- **[Queue aging](results/figures/figN2_aging_tradeoff.pdf)** — Giving long-waiting jobs priority cut the maximum wait under SJF by 34.8%, but increased mean completion time by 15.1%.
- **[Selective sharing](results/figures/figN3_sharing_margin_and_queue_cost.pdf)** — We tested a minimum gain for sharing and a penalty for delaying queued jobs. The best margin setting matched exclusive SJF, cutting mean completion time by 10.4% versus Castor.

## Run on Kaggle

Import the [full notebook](notebooks/castor.ipynb), enable Internet, select **GPU T4 ×2**, and choose **Run All**. Check [data provenance](results/tables/table_data_provenance.csv) against your run to confirm both public traces loaded.

For the [demo](notebooks/demo.ipynb), attach a Kaggle dataset with the [profile cache](results/castor_profile_cache.json) at its root and the [CSVs](results/tables) under `full_run/tables/`. Keep Internet enabled for trace downloads.
