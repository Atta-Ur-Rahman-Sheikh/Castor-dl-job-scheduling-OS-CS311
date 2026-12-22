[![Castor vs. shortest job first. Mean completion time fell by 24.9% on Philly and 26.2% on Venus at 32 GPUs, then rose by 12.5% and 35.7% at 128 GPUs.](docs/assets/castor.svg)](results/tables/table_novelty_summary.csv)

# Castor: Optimizing Deep Learning Job Scheduling in Multi-Tenant GPU Clusters via Intelligent Colocation

[**Read the report**](docs/report.pdf)　·　[Slides](docs/presentation.pdf)　·　[Notebook](notebooks/castor.ipynb)　·　[Live demo](notebooks/demo.ipynb)　·　[Figures](results/figures)　·　[Data](results/tables)

**When is it better to wait for a free GPU?** Sharing gets a training job started sooner, but both jobs can slow down. We reproduced [Castor](https://doi.org/10.1109/TCC.2025.3624752) to find out when that trade pays off.

We profiled 14 models on Kaggle Tesla T4 GPUs and replayed Philly and Venus job traces in a simulator. On **32 GPUs**, Castor cut mean completion time by about a quarter compared with shortest job first (SJF) using exclusive GPUs. On **128 GPUs**, exclusive SJF won on both traces.

## What we changed

Three experiments on the simulated 128-GPU Philly cluster show how the scheduler’s decisions affected users.

| Experiment | What we found |
| :--- | :--- |
| [Prediction error](results/figures/figN1_robustness_to_prediction_error.pdf) | Random errors of up to ±40% in slowdown estimates increased mean completion time by **10.2%** versus perfect estimates. |
| [Queue aging](results/figures/figN2_aging_tradeoff.pdf) | Giving long-waiting jobs priority under SJF cut the longest wait by **34.8%**, but raised mean completion time by **15.1%**. |
| [Selective sharing](results/figures/figN3_sharing_margin_and_queue_cost.pdf) | Combining a minimum gain with a queue penalty cut mean completion time by **9.8%** versus Castor, within 0.6% of exclusive SJF. |

<details>
<summary><strong>Experiment workflow and paired results</strong></summary>

![GPU profiles and job traces feed a simulator that compares scheduling policies on identical workloads.](docs/assets/workflow.png)

[Mean change in job completion time](results/tables/table_novelty_summary.csv) for Castor relative to exclusive SJF, averaged across paired runs. Lower is better.

| Simulated cluster | Seeds | Philly | Venus |
| :--- | ---: | ---: | ---: |
| 32 GPUs | 10 | −24.9% | −26.2% |
| 128 GPUs | 6 | +12.5% | +35.7% |

</details>

## Build and run

The [v1.0 release](https://github.com/Atta-Ur-Rahman-Sheikh/Castor-dl-job-scheduling-OS-CS311/tree/v1.0) uses Python notebooks on Kaggle. No compilation is needed. The notebooks use PyTorch, NumPy, pandas, SciPy, scikit-learn, XGBoost and Matplotlib.

1. Download the [full notebook](notebooks/castor.ipynb) and import it into a new Kaggle notebook.
2. Enable Internet for the Philly and Venus traces, select **GPU T4 ×2** and choose **Run All**. Allow about an hour for profiling and simulation.
3. Download `/kaggle/working/castor_results.zip`. Compare the [data sources](results/tables/table_data_provenance.csv) first. If a trace fell back to synthetic jobs, attach the missing trace and rerun before comparing the [paired results](results/tables/table_novelty_summary.csv).

<details>
<summary><strong>Run the shorter demo using saved measurements</strong></summary>

From a checkout of this repository, run the following with Python 3.

```sh
git checkout v1.0
python prepare_demo.py
```

Upload `castor-demo-data.zip` as a Kaggle dataset and attach it to the [demo notebook](notebooks/demo.ipynb). Check that the extracted input contains `castor_profile_cache.json` and `full_run/tables/`. Keep Internet on, then choose **Run All**. The demo reruns the main simulations and reads the aging and selective sharing studies from saved tables.

</details>

---

**GIKI** · CS311 Operating Systems　/　[Original paper](https://doi.org/10.1109/TCC.2025.3624752)　/　[MIT license](LICENSE)
