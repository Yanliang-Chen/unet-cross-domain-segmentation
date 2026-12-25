# Target-supervised reference: the same U-Net with labelled adaptation images

Same warm start, 2,000 steps, learning rate and source batches as every adaptation run, plus a supervised loss on the adaptation images. Uses target labels, so it is a reference and not a method. Test videos and patients are never trained on. Source-Risk picks, mean of 6 source runs; differences are group means with 95% intervals from 2000 joint bootstrap draws over source runs and groups.

## ClinicDB (427 test images, 20 videos; 185 labelled adaptation images)

| Model | Dice | Small-polyp Dice |
|---|---:|---:|
| SourceOnly | 0.797 | 0.705 |
| Source-only continuation | 0.788 | 0.685 |
| DACS λ=0.5 | 0.808 | 0.722 |
| DACS λ=1 | 0.807 | 0.705 |
| DACS without paste λ=0.5 | 0.787 | 0.737 |
| **Target-supervised** | 0.777 | 0.734 |

| Comparison | Δ Dice [95% CI] | Runs better | Δ small-polyp Dice |
|---|---|---:|---|
| Target-supervised − SourceOnly | -0.022 [-0.055, +0.004] | 1/6 | +0.051 [-0.024, +0.171] |
| Target-supervised − source-only continuation | -0.017 [-0.054, +0.013] | 2/6 | +0.052 [-0.019, +0.160] |
| Target-supervised − DACS without paste | -0.012 [-0.037, +0.008] | 2/6 | +0.021 [-0.048, +0.140] |
| Target-supervised − DACS λ=0.5 | -0.041 [-0.085, -0.009] | 0/6 | +0.021 [-0.041, +0.113] |
| Target-supervised − DACS λ=1 | -0.046 [-0.098, -0.003] | 0/6 | +0.037 [-0.049, +0.152] |

Oracle picks, best of 5 checkpoints for every model (image means):

| Model | Oracle Dice | − continuation oracle [95% CI] |
|---|---:|---|
| Source-only continuation | 0.799 | – |
| DACS λ=0.5 | 0.816 | +0.017 [+0.004, +0.032] |
| DACS λ=1 | 0.816 | +0.017 [-0.000, +0.034] |
| DACS without paste λ=0.5 | 0.809 | +0.010 [-0.002, +0.022] |
| **Target-supervised** | 0.801 | +0.002 [-0.020, +0.021] |

Added after seeing the results. Fit = Dice on the labelled adaptation polyps; missed = share of test polyps with Dice 0; outline = Dice of the others:

| Model | Fit | Missed | Outline |
|---|---:|---:|---:|
| SourceOnly | 0.853 | 3.8% | 0.828 |
| Source-only continuation | 0.848 | 3.9% | 0.820 |
| DACS λ=0.5 | 0.853 | 2.7% | 0.831 |
| DACS λ=1 | 0.846 | 2.4% | 0.827 |
| DACS without paste λ=0.5 | 0.861 | 4.4% | 0.824 |
| **Target-supervised** | 0.949 | 4.5% | 0.814 |

## FAR new patients (198 polyp and 3,967 normal test images)

| Model | Dice | Small-polyp Dice | Normal FPR |
|---|---:|---:|---:|
| SourceOnly | 0.693 | 0.552 | 46.2% |
| Source-only continuation | 0.707 | 0.578 | 45.0% |
| DACS λ=0.5 | 0.711 | 0.580 | 43.0% |
| DACS λ=1 | 0.717 | 0.593 | 43.3% |
| DACS without paste λ=0.5 | 0.721 | 0.608 | 38.8% |
| **Target-supervised** | 0.680 | 0.523 | 16.5% |

| Comparison | Δ Dice [95% CI] | Runs better | Δ small-polyp Dice | Δ normal FPR (points) |
|---|---|---:|---|---|
| Target-supervised − SourceOnly | -0.019 [-0.060, +0.020] | 2/6 | -0.051 [-0.153, +0.036] | -29.2 [-33.1, -25.7] |
| Target-supervised − source-only continuation | -0.033 [-0.075, +0.003] | 0/6 | -0.074 [-0.169, +0.009] | -27.9 [-30.4, -24.9] |
| Target-supervised − DACS without paste | -0.049 [-0.087, -0.016] | 0/6 | -0.107 [-0.186, -0.043] | -22.2 [-25.6, -19.1] |
| Target-supervised − DACS λ=0.5 | -0.034 [-0.074, +0.006] | 0/6 | -0.075 [-0.172, +0.008] | -25.7 [-29.3, -21.9] |
| Target-supervised − DACS λ=1 | -0.045 [-0.090, -0.004] | 0/6 | -0.092 [-0.186, -0.010] | -26.4 [-28.9, -23.7] |

Oracle picks, best of 5 checkpoints for every model (image means):

| Model | Oracle Dice | − continuation oracle [95% CI] |
|---|---:|---|
| Source-only continuation | 0.711 | – |
| DACS λ=0.5 | 0.720 | +0.008 [-0.009, +0.026] |
| DACS λ=1 | 0.722 | +0.011 [-0.005, +0.027] |
| DACS without paste λ=0.5 | 0.728 | +0.017 [+0.002, +0.034] |
| **Target-supervised** | 0.701 | -0.010 [-0.038, +0.014] |

Added after seeing the results. Fit = Dice on the labelled adaptation polyps; missed = share of test polyps with Dice 0; outline = Dice of the others:

| Model | Fit | Missed | Outline |
|---|---:|---:|---:|
| SourceOnly | 0.679 | 5.0% | 0.729 |
| Source-only continuation | 0.692 | 5.9% | 0.752 |
| DACS λ=0.5 | 0.697 | 6.0% | 0.756 |
| DACS λ=1 | 0.701 | 5.3% | 0.757 |
| DACS without paste λ=0.5 | 0.708 | 6.0% | 0.767 |
| **Target-supervised** | 0.758 | 14.6% | 0.796 |

Dice at equal normal FPR. Each model's pixel threshold is set on the test normals, so this needs labels and is only an explanation. At 45% and 30% the target-supervised threshold is close to zero and its masks overflow, so only the 15% column, near its own operating point, is a fair comparison. AUC = peak probability of polyp against normal test images, independent of any threshold. Difference = target-supervised minus the model above [95% CI].

| Model | Image AUC | Median thresholds | Dice at FPR 45% | Dice at FPR 30% | Dice at FPR 15% |
|---|---:|---|---|---|---|
| SourceOnly | 0.936 | 0.604 / 0.955 / 0.994 | 0.696 | 0.704 | 0.605 |
| … difference | higher in 0/6 runs | | -0.377 [-0.415, -0.340] | -0.301 [-0.349, -0.252] | +0.047 [+0.008, +0.086] |
| Source-only continuation | 0.938 | 0.533 / 0.947 / 0.992 | 0.706 | 0.702 | 0.612 |
| … difference | higher in 0/6 runs | | -0.387 [-0.432, -0.345] | -0.300 [-0.352, -0.246] | +0.040 [-0.004, +0.079] |
| DACS λ=0.5 | 0.937 | 0.478 / 0.914 / 0.987 | 0.709 | 0.708 | 0.624 |
| … difference | higher in 0/6 runs | | -0.389 [-0.427, -0.353] | -0.305 [-0.352, -0.255] | +0.028 [-0.015, +0.067] |
| DACS λ=1 | 0.937 | 0.476 / 0.928 / 0.989 | 0.712 | 0.717 | 0.630 |
| … difference | higher in 1/6 runs | | -0.393 [-0.431, -0.355] | -0.314 [-0.366, -0.260] | +0.022 [-0.025, +0.062] |
| DACS without paste λ=0.5 | 0.941 | 0.174 / 0.877 / 0.988 | 0.709 | 0.718 | 0.630 |
| … difference | higher in 0/6 runs | | -0.389 [-0.427, -0.353] | -0.315 [-0.365, -0.265] | +0.022 [-0.030, +0.066] |
| **Target-supervised** | 0.928 | 0.000 / 0.000 / 0.843 | 0.320 | 0.403 | 0.652 |
