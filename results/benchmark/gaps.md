# Adaptation potential, selection gap and deployment gain

Exploratory: designed after the main results were known. Dice on polyp images, image means, so values can differ slightly from the group-mean gains in controls.md. Potential = oracle − baseline; selection gap = oracle − selected; deployment gain = selected − baseline = potential − selection gap. Selected = best source-validation Dice. 95% intervals from 2000 joint bootstrap draws over source runs and groups, with the chosen checkpoints held fixed, so they do not include the optimism of the oracle.

Pools: **UDA only** = adaptation methods including DACS λ=1; **UDA + SourceOnly** adds the SourceOnly epochs; **all candidates** also adds the control, source-only continuation and the DACS ablations. All pools use the six methods run on every target, so AdvEnt, DANN, BNM, MCC and Mean Teacher are left out; the DACS ablation without confidence weight ran only on ClinicDB and FAR.

## 1. One choice per source run

Mean over the 6 source runs. Both baselines are Source-Risk picks.

| Target | Pool | Candidates per run | Oracle Dice | Selected Dice | Selection gap | Potential vs continuation | Deployment gain vs continuation | Potential vs SourceOnly | Deployment gain vs SourceOnly |
|---|---|---:|---:|---:|---|---|---|---|---|
| ClinicDB | UDA only | 31 | 0.818 | 0.809 | +0.009 [-0.001, +0.025] | +0.030 [+0.010, +0.054] | +0.021 [+0.004, +0.044] | +0.021 [+0.004, +0.045] | +0.013 [-0.005, +0.033] |
| ClinicDB | UDA + SourceOnly | 67 | 0.818 | 0.799 | +0.019 [+0.004, +0.042] | +0.030 [+0.010, +0.054] | +0.011 [-0.007, +0.028] | +0.021 [+0.004, +0.045] | +0.002 [+0.000, +0.010] |
| ClinicDB | all candidates | 87 | 0.819 | 0.802 | +0.017 [+0.001, +0.039] | +0.031 [+0.011, +0.056] | +0.014 [-0.004, +0.030] | +0.022 [+0.005, +0.045] | +0.005 [-0.001, +0.017] |
| ETIS | UDA only | 31 | 0.693 | 0.613 | +0.080 [+0.041, +0.127] | +0.105 [+0.068, +0.146] | +0.025 [-0.010, +0.062] | +0.116 [+0.079, +0.156] | +0.036 [+0.010, +0.069] |
| ETIS | UDA + SourceOnly | 67 | 0.693 | 0.581 | +0.112 [+0.076, +0.151] | +0.105 [+0.068, +0.146] | -0.006 [-0.025, +0.010] | +0.116 [+0.079, +0.156] | +0.004 [+0.000, +0.015] |
| ETIS | all candidates | 82 | 0.693 | 0.592 | +0.102 [+0.067, +0.141] | +0.105 [+0.068, +0.146] | +0.004 [-0.011, +0.019] | +0.116 [+0.079, +0.156] | +0.014 [+0.000, +0.035] |
| ColonDB | UDA only | 31 | 0.759 | 0.741 | +0.018 [+0.001, +0.044] | +0.105 [+0.075, +0.133] | +0.087 [+0.045, +0.124] | +0.099 [+0.072, +0.125] | +0.082 [+0.043, +0.116] |
| ColonDB | UDA + SourceOnly | 67 | 0.759 | 0.695 | +0.064 [+0.025, +0.106] | +0.105 [+0.075, +0.133] | +0.041 [+0.006, +0.082] | +0.099 [+0.072, +0.125] | +0.036 [+0.000, +0.080] |
| ColonDB | all candidates | 82 | 0.759 | 0.695 | +0.064 [+0.025, +0.106] | +0.105 [+0.075, +0.133] | +0.041 [+0.006, +0.082] | +0.099 [+0.072, +0.125] | +0.036 [+0.000, +0.080] |
| PolypGen | UDA only | 31 | 0.747 | 0.737 | +0.009 [+0.005, +0.015] | +0.010 [+0.001, +0.019] | +0.001 [-0.009, +0.009] | +0.007 [+0.002, +0.014] | -0.002 [-0.007, +0.005] |
| PolypGen | UDA + SourceOnly | 67 | 0.747 | 0.737 | +0.009 [+0.004, +0.016] | +0.010 [+0.001, +0.020] | +0.001 [-0.011, +0.011] | +0.007 [+0.002, +0.014] | -0.002 [-0.006, +0.002] |
| PolypGen | all candidates | 82 | 0.749 | 0.737 | +0.011 [+0.004, +0.022] | +0.012 [+0.005, +0.023] | +0.001 [-0.011, +0.011] | +0.009 [+0.002, +0.021] | -0.002 [-0.006, +0.002] |
| FAR | UDA only | 31 | 0.715 | 0.701 | +0.013 [+0.004, +0.024] | +0.015 [+0.002, +0.029] | +0.002 [-0.008, +0.013] | +0.029 [+0.012, +0.049] | +0.016 [-0.001, +0.035] |
| FAR | UDA + SourceOnly | 67 | 0.716 | 0.685 | +0.031 [+0.013, +0.049] | +0.017 [+0.003, +0.031] | -0.014 [-0.030, +0.002] | +0.031 [+0.013, +0.049] | +0.000 [+0.000, +0.000] |
| FAR | all candidates | 87 | 0.721 | 0.689 | +0.031 [+0.016, +0.049] | +0.022 [+0.010, +0.034] | -0.010 [-0.023, +0.004] | +0.035 [+0.018, +0.054] | +0.004 [+0.000, +0.015] |

## 2. Potential when the baseline also gets an oracle

The UDA pool offers many more candidates than the baseline, which alone raises its oracle. DACS λ=0.5 and source-only continuation both have five checkpoints per run, so the last column is a like-for-like comparison.

| Target | UDA oracle − continuation oracle (candidates) | DACS λ=0.5 oracle − continuation oracle (5 vs 5) |
|---|---|---|
| ClinicDB | +0.019 [+0.005, +0.035] (31 vs 5) | +0.017 [+0.004, +0.032] |
| ETIS | +0.091 [+0.059, +0.126] (31 vs 5) | +0.063 [+0.034, +0.095] |
| ColonDB | +0.092 [+0.064, +0.119] (31 vs 5) | +0.080 [+0.055, +0.105] |
| PolypGen | +0.006 [-0.002, +0.012] (31 vs 5) | +0.003 [-0.005, +0.008] |
| FAR | +0.009 [-0.001, +0.019] (31 vs 5) | +0.001 [-0.010, +0.013] |

## 3. One choice for the whole pool

All source runs pooled and one model deployed, as in selection.md. Baseline = Source-Risk pick among all source-only continuation checkpoints. Point values only.

| Target | Pool | Candidates | Oracle | Selected | Selection gap | Potential | Deployment gain |
|---|---|---:|---|---|---:|---:|---:|
| ClinicDB | UDA only | 186 | 0.822 (DACS) | 0.788 (DACS) | 0.034 | +0.058 | +0.024 |
| ClinicDB | UDA + SourceOnly | 402 | 0.822 (DACS) | 0.802 (SourceOnly) | 0.020 | +0.058 | +0.037 |
| ClinicDB | all candidates | 522 | 0.823 (DACS without confidence weight) | 0.802 (SourceOnly) | 0.022 | +0.059 | +0.037 |
| ETIS | UDA only | 186 | 0.701 (DACS) | 0.587 (MinEnt) | 0.114 | +0.134 | +0.020 |
| ETIS | UDA + SourceOnly | 402 | 0.701 (DACS) | 0.564 (SourceOnly) | 0.137 | +0.134 | -0.002 |
| ETIS | all candidates | 492 | 0.701 (DACS) | 0.564 (SourceOnly) | 0.137 | +0.134 | -0.002 |
| ColonDB | UDA only | 186 | 0.773 (DACS) | 0.771 (DACS) | 0.002 | +0.158 | +0.156 |
| ColonDB | UDA + SourceOnly | 402 | 0.773 (DACS) | 0.654 (SourceOnly) | 0.119 | +0.158 | +0.039 |
| ColonDB | all candidates | 492 | 0.773 (DACS) | 0.654 (SourceOnly) | 0.119 | +0.158 | +0.039 |
| PolypGen | UDA only | 186 | 0.752 (DACS) | 0.736 (MinEnt) | 0.016 | +0.024 | +0.008 |
| PolypGen | UDA + SourceOnly | 402 | 0.752 (DACS) | 0.738 (SourceOnly) | 0.014 | +0.024 | +0.010 |
| PolypGen | all candidates | 492 | 0.752 (Control) | 0.738 (SourceOnly) | 0.014 | +0.024 | +0.010 |
| FAR | UDA only | 186 | 0.723 (MinEnt) | 0.694 (DACS) | 0.029 | +0.031 | +0.003 |
| FAR | UDA + SourceOnly | 402 | 0.723 (MinEnt) | 0.687 (SourceOnly) | 0.036 | +0.031 | -0.004 |
| FAR | all candidates | 522 | 0.731 (DACS without paste) | 0.687 (SourceOnly) | 0.043 | +0.039 | -0.004 |
