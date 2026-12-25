# Unsupervised Domain Adaptation for Polyp Segmentation with a Fixed U-Net

Can a plain U-Net trained on labelled colonoscopy images be adapted to new hospitals, devices and patients, using only their **unlabelled** images, so that it segments polyps better than if it were simply trained longer? And does adaptation raise false positives on normal images?

This repository holds the code, protocol and results of a benchmark that answers this:

- the **U-Net is fixed** (Ronneberger et al.; base width 32, depth 4, 256×256 input, 7.85 M parameters);
- it is trained on 3,327 labelled images: 800 from Kvasir-SEG and 2,527 from PolypDB's Simula centre;
- 11 adaptation methods are compared: all on ClinicDB, the main ones on five target domains;
- every adapted model is paired with **source-only continuation**, the same model trained equally long without seeing target data;
- the protocol was committed before any training of this version; MinEnt and MMD were later extended from ClinicDB to all five targets.

## Key results

Deployed Dice on polyp images, mean of 6 source runs, λ=0.5. Normal-image false-positive rate in brackets.

| Method | ClinicDB | ETIS | ColonDB | PolypGen | FAR |
|---|---:|---:|---:|---:|---:|
| DACS | 0.808 | 0.644 | 0.737 | 0.741 (16%) | 0.699 (47%) |
| DACS without paste | 0.787 | 0.616 | 0.681 | 0.744 (9%) | 0.708 (37%) |
| MinEnt+MMD | 0.785 | 0.603 | 0.665 | 0.737 (12%) | 0.697 (46%) |
| MinEnt | 0.792 | 0.598 | 0.655 | 0.737 (8%) | 0.699 (36%) |
| MMD | 0.778 | 0.607 | 0.674 | 0.735 (15%) | 0.684 (54%) |
| FDA | 0.784 | 0.607 | 0.616 | 0.733 (24%) | 0.674 (54%) |
| AdaBN | 0.808 | 0.575 | 0.704 | 0.672 (53%) | 0.546 (86%) |
| Continued-training control | 0.794 | 0.606 | 0.685 | 0.736 (16%) | 0.691 (49%) |
| Source-only continuation | 0.788 | 0.588 | 0.654 | 0.736 (13%) | 0.699 (46%) |
| SourceOnly | 0.797 | 0.577 | 0.659 | 0.739 (15%) | 0.685 (47%) |

- **DACS helps on three of five targets.** Against source-only continuation:
  - ClinicDB +0.025 [+0.003, +0.059], ETIS +0.057 [+0.031, +0.083], ColonDB +0.083 [+0.056, +0.112];
  - PolypGen +0.006 [−0.005, +0.015] and FAR −0.000 [−0.014, +0.013]: not enough evidence.
- **Most other methods do not help.**
  - MinEnt, MMD, MinEnt+MMD and FDA beat source-only continuation on none of the five targets; FDA is worse on ColonDB and raises false positives.
  - Of the five methods run on ClinicDB only, none beats it.
  - AdaBN helps on ClinicDB and ColonDB but collapses on PolypGen and FAR.
- **The gains do not carry over to the two further evaluations:**
  - **PolypDB Hanoi:** SourceOnly already reaches 0.884. DACS λ=1 is slightly worse, −0.010 [−0.020, −0.000].
  - **New FAR patients**, against source-only continuation: DACS λ=1 +0.012 [−0.009, +0.034] and DACS without paste +0.016 [−0.004, +0.038]. Neither meets the Dice criterion.
- **MinEnt lowers false positives on FAR** by 9.3 points against source-only continuation, with no visible change in Dice.
- **The cross-domain paste is a trade-off.** It adds Dice on ColonDB (+0.056) and 6–9 points of false positives on PolypGen and FAR. Without it, false positives on new FAR patients fall by several points against source-only continuation: −5.7 [−10.0, −1.5].

All target sets were already used during development, so nothing here is a test on unseen data.

Paired 95% intervals bootstrap jointly over source runs and patient/video/centre groups. See [REPORT_BASIS.md](REPORT_BASIS.md) for the main results with their source tables and the limitations; all tables are in `results/benchmark/`.

![Paired gains per target](results/benchmark/figures/gains.png)

![FAR new patients](results/benchmark/figures/new_patients.png)

## Repository structure

```
├── train.py, select_model.py, utils.py   source U-Net training and source-validation selection
├── models/unet.py                        the fixed U-Net
├── datasets/                             dataset file helpers and readers
├── scripts/                              data preparation, source-run matrix, environment setup
├── benchmark/                            adaptation methods, scoring, validators, analysis, tables, figures
│   ├── uda.py                            11 UDA methods, control, source-only continuation, DACS ablations
│   ├── validators.py                     19 label-free validators
│   ├── splits/                           PolypGen normal hold-out, FAR patient groups and patient split
│   └── ...                               one module per analysis (see Usage)
├── paths.py                              data and run folders
├── protocol.yaml                         source-model protocol and data split hashes
├── benchmark_protocol.yaml               benchmark rules, fixed before training
├── results/
│   ├── benchmark/                        result tables (*.md, candidates.csv) and figures/
│   ├── manifests/                        data manifests with SHA-256, deployed models, environment
│   └── per_image/                        per-image results of every deployed model
└── REPORT_BASIS.md                       full results, discussion and references for the report
```

Datasets, checkpoints and score caches are not in the repository. They live in the git-ignored `data/` and `runs/`.

## Installation

Tested on Windows 11, Python 3.11, PyTorch 2.11 with CUDA 12.8 on an RTX 5070. The full environment is in [results/manifests/environment.txt](results/manifests/environment.txt).

```powershell
.\scripts\setup_windows.ps1
```

Or manually: install PyTorch for your CUDA version from [pytorch.org](https://pytorch.org/get-started/locally/), then:

```bash
pip install -r requirements.txt
```

## Data

Download the archives below into `data/`. Their sizes and SHA-256 hashes are in [results/manifests/archives.csv](results/manifests/archives.csv). Every image used per scenario (path, group, role, SHA-256) is listed in `results/manifests/<scenario>.csv`.

| Dataset | Role | Source | Archive |
|---|---|---|---|
| Kvasir-SEG | source (800 train, 200 validation) | [Simula](https://datasets.simula.no/kvasir-seg/) | `kvasir-seg.zip` |
| CVC-ClinicDB | target (inductive split) | [CVC](https://pages.cvc.uab.es/CVC-Colon/index.php/databases/) | `CVC/CVC-ClinicDB_datasets.zip` |
| CVC-ColonDB, ETIS-LaribPolypDB | targets | PraNet test set ([PraNet](https://github.com/DengPingFan/PraNet)) | `TestDataset.zip` |
| PolypGen (C1–C6 + negative sequences) | target | Ali et al., [Scientific Data 2023](https://www.nature.com/articles/s41597-023-01981-y) | `PolypGen2021_MultiCenterData_v3.zip` |
| FAR-POLYP-SEG | target, new-patient evaluation | [Zenodo](https://doi.org/10.5281/zenodo.20284781) | `FAR-POLYP-SEG/Dataset.zip` |
| PolypDB (white light only) | source (Simula centre), further evaluation (Hanoi centre) | [OSF](https://osf.io/pr7ms/), no licence stated, research use only | `PolypDB/PolypDB.zip` |

Splits:
- **Kvasir-SEG and ClinicDB:** generated by `scripts/prepare_polyp_data.py`.
- **Expanded source set:** `scripts/prepare_source_v2.py` adds the PolypDB Simula images and drops 31 near-duplicates, listed in [source_v2_exclusions.csv](results/manifests/source_v2_exclusions.csv). The result is locked by SHA-256 in `protocol.yaml`.
- **PolypGen and FAR:** the normal-image hold-out and patient groups are in [benchmark/splits/](benchmark/splits/).

## Usage

Build the source set and the scenario caches:

```bash
python -m scripts.prepare_source_v2
```

```bash
python -m benchmark.data
```

Then train the six source models, run every adaptation and score everything. This took about 30 hours on an RTX 5070. It can be restarted; finished work is kept:

```bash
bash benchmark/run_all.sh
```

The tables and figures are built separately:

| Command | Purpose |
|---|---|
| `python -m benchmark.uda grid --scenario <s> --algorithms <m...>` | Adapt every source run with the given methods and λ values |
| `python -m benchmark.uda train --algorithm continue --scenario <s> --lams 0` | Matched continued-training control |
| `python -m benchmark.uda train --algorithm continue_source --scenario all --lams 0` | Source-only continuation (no target data) |
| `python -m benchmark.uda train --algorithm dacs_nopaste\|dacs_noweight --scenario <s> --lams 0.5` | DACS ablations |
| `python -m benchmark.score run --pool <pool> --scenarios source_val <s>` | Native-resolution metrics and validator scores |
| `python -m benchmark.analyze --pools <pools...> --name <name>` | Oracle, selection loss, label budget |
| `python -m benchmark.report --scenario <s>` | Paired-gain table for one target |
| `python -m benchmark.compare` | Comparison with source-only continuation, endpoints, single model, ablations |
| `python -m benchmark.selection` | Checkpoint selection (needs `analyze` runs `v2_source_only`, `v2_all`, `v2_full`) |
| `python -m benchmark.postprocess` | Small-component post-processing of deployed models |
| `python -m benchmark.exploratory` | Exploratory: relative FPR reduction, small-polyp cost, DACS gain by image difficulty (after `postprocess`) |
| `python -m benchmark.gaps` | Exploratory: adaptation potential, selection gap and deployment gain |
| `python -m benchmark.curves` | λ and training-length curves, small-polyp Dice (after `report`) |
| `python -m benchmark.holdout` | PolypDB Hanoi evaluation |
| `python -m benchmark.newpatients` | FAR new-patient evaluation |
| `python -m benchmark.summary_figures` | Summary figures from the tables in git |
| `python -m benchmark.qualitative` | Rule-chosen qualitative examples |
| `python -m benchmark.manifest data\|deployed` | Data manifests; deployed models with hashes and per-image results |
| `python -m benchmark.extra --pool <pool>` | Optional feature-based and second-round validators |

## Reproducing the results

`benchmark/run_all.sh` holds the full GPU sequence, and [benchmark_protocol.yaml](benchmark_protocol.yaml) the settings it follows.

**Without a GPU.** The checkpoints deployed by every trajectory, with their SHA-256, are in [results/manifests/deployed_models.csv](results/manifests/deployed_models.csv). Their per-image scores are in `results/per_image/`. This recomputes ClinicDB's paired DACS gain over SourceOnly (+0.019) from tracked files only:

```bash
python -m benchmark.manifest verify
```

A complete rerun on a new machine has not been done. The checks so far:
- the split files read from `benchmark/splits/` match the originals line by line;
- `verify` reproduces the published gain.

## Methods compared

| Group | Methods |
|---|---|
| References | SourceOnly; continued-training control (joint forward, λ=0); source-only continuation (no target forward) |
| Normalisation | AdaBN |
| Output level | MinEnt, AdvEnt, pixel BNM, pixel MCC |
| Feature level | DANN, multi-kernel MMD |
| Input level | FDA |
| Teacher | Mean Teacher |
| Segmentation-specific | MinEnt+MMD; DACS (cross-domain paste + EMA-teacher pseudo-labels); DACS without paste; DACS without confidence weight |

Each deployed model is the checkpoint with the best source-validation Dice within its training run. This rule was fixed in advance; target labels are used only for evaluation.

## Citation

If you use this code or the results, please cite the datasets and methods listed in [REPORT_BASIS.md](REPORT_BASIS.md#references). The datasets keep their own licences; no medical images are distributed in this repository.
