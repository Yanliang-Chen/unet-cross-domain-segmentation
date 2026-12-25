# Exploratory analyses

Designed after the main results were known; descriptive, uncorrected for multiple comparisons, and without effect on any criterion. Deployed Source-Risk picks, λ=0.5 unless named, 6 source runs, 2000 bootstrap draws.

## 1. Relative reduction of normal FPR by small-component removal

Share of flagged normal images that are no longer flagged, 1 − FPR after / FPR before, from group means (PolypGen: 10 negative sequences; FAR: 444 patients). Difference = PolypGen − FAR in percentage points; the same source runs are drawn for both targets.

| Method | Cutoff | PolypGen [95% CI] | FAR [95% CI] | Difference [95% CI] |
|---|---|---|---|---|
| SourceOnly | 0.1% | 22.3% [16.9, 29.0] | 13.8% [12.5, 15.0] | +8.6 [+3.4, +14.9] |
| SourceOnly | 0.41% | 44.2% [37.7, 53.3] | 28.5% [26.8, 30.4] | +15.7 [+8.9, +24.7] |
| Control | 0.1% | 21.7% [16.4, 28.3] | 13.0% [11.8, 14.3] | +8.7 [+3.2, +14.9] |
| Control | 0.41% | 40.7% [30.8, 52.3] | 27.4% [25.4, 29.4] | +13.3 [+2.7, +25.2] |
| DACS | 0.1% | 23.1% [16.7, 32.1] | 14.2% [12.9, 15.5] | +8.9 [+2.4, +18.3] |
| DACS | 0.41% | 42.6% [32.2, 53.8] | 29.4% [27.6, 31.1] | +13.2 [+2.8, +25.1] |
| MinEnt+MMD | 0.1% | 19.6% [15.1, 25.6] | 14.8% [12.9, 17.0] | +4.8 [+0.1, +10.9] |
| MinEnt+MMD | 0.41% | 42.6% [36.6, 52.6] | 30.1% [26.7, 33.6] | +12.6 [+5.2, +23.2] |
| FDA | 0.1% | 18.0% [14.4, 22.9] | 11.7% [10.7, 12.9] | +6.2 [+2.8, +11.1] |
| FDA | 0.41% | 37.6% [31.5, 44.9] | 24.4% [22.7, 26.0] | +13.2 [+7.2, +20.4] |

## 2. Cost of small-component removal for small polyps

Small-polyp Dice after − before, per-group mean, joint bootstrap over runs and groups. Lost = share of small polyps that overlapped the prediction before and not after 0.41%, mean over runs. Tiny = small polyps whose whole mask is below 0.41% of the image.

| Target | Method | Small Dice before | Δ at 0.1% [95% CI] | Δ at 0.41% [95% CI] | Lost at 0.41% | Tiny |
|---|---|---:|---|---|---:|---:|
| ClinicDB | SourceOnly | 0.705 | +0.001 [-0.000, +0.002] | -0.001 [-0.013, +0.010] | 2.8% | 2/36 |
| ClinicDB | Control | 0.712 | +0.000 [-0.002, +0.002] | -0.002 [-0.013, +0.006] | 3.7% | 2/36 |
| ClinicDB | DACS | 0.722 | +0.001 [-0.000, +0.004] | +0.002 [-0.007, +0.009] | 1.9% | 2/36 |
| ClinicDB | MinEnt+MMD | 0.705 | +0.001 [-0.003, +0.004] | -0.010 [-0.037, +0.009] | 4.6% | 2/36 |
| ClinicDB | FDA | 0.737 | +0.001 [-0.003, +0.005] | +0.000 [-0.009, +0.007] | 2.3% | 2/36 |
| ETIS | SourceOnly | 0.502 | -0.001 [-0.004, +0.001] | -0.012 [-0.030, +0.001] | 5.7% | 14/100 |
| ETIS | Control | 0.530 | -0.000 [-0.004, +0.001] | -0.016 [-0.039, -0.000] | 5.7% | 14/100 |
| ETIS | DACS | 0.555 | -0.000 [-0.003, +0.002] | -0.020 [-0.046, -0.001] | 7.2% | 14/100 |
| ETIS | MinEnt+MMD | 0.536 | -0.002 [-0.006, +0.001] | -0.017 [-0.034, -0.005] | 5.3% | 14/100 |
| ETIS | FDA | 0.521 | -0.000 [-0.002, +0.001] | -0.016 [-0.037, -0.001] | 6.5% | 14/100 |
| ColonDB | SourceOnly | 0.580 | -0.002 [-0.007, +0.000] | -0.015 [-0.031, -0.003] | 4.1% | 4/97 |
| ColonDB | Control | 0.567 | -0.002 [-0.005, +0.000] | -0.017 [-0.036, -0.004] | 4.8% | 4/97 |
| ColonDB | DACS | 0.593 | +0.000 [-0.002, +0.002] | -0.007 [-0.020, +0.002] | 4.0% | 4/97 |
| ColonDB | MinEnt+MMD | 0.556 | -0.001 [-0.002, +0.000] | -0.021 [-0.043, -0.006] | 5.0% | 4/97 |
| ColonDB | FDA | 0.502 | -0.001 [-0.003, +0.000] | -0.010 [-0.023, -0.001] | 5.0% | 4/97 |
| PolypGen | SourceOnly | 0.568 | +0.000 [-0.000, +0.001] | -0.017 [-0.030, -0.004] | 6.4% | 35/293 |
| PolypGen | Control | 0.567 | -0.000 [-0.002, +0.001] | -0.013 [-0.026, -0.000] | 6.0% | 35/293 |
| PolypGen | DACS | 0.561 | -0.000 [-0.002, +0.001] | -0.012 [-0.027, +0.002] | 6.9% | 35/293 |
| PolypGen | MinEnt+MMD | 0.573 | +0.000 [-0.001, +0.001] | -0.015 [-0.030, -0.003] | 6.4% | 35/293 |
| PolypGen | FDA | 0.559 | +0.000 [-0.001, +0.002] | -0.013 [-0.027, -0.000] | 6.5% | 35/293 |
| FAR | SourceOnly | 0.540 | +0.002 [-0.001, +0.004] | +0.003 [-0.007, +0.012] | 5.7% | 6/123 |
| FAR | Control | 0.560 | +0.001 [-0.003, +0.003] | -0.004 [-0.017, +0.006] | 4.6% | 6/123 |
| FAR | DACS | 0.564 | +0.001 [-0.002, +0.002] | -0.002 [-0.011, +0.006] | 5.0% | 6/123 |
| FAR | MinEnt+MMD | 0.596 | +0.001 [-0.000, +0.002] | -0.001 [-0.014, +0.007] | 3.8% | 6/123 |
| FAR | FDA | 0.529 | +0.000 [-0.003, +0.002] | -0.009 [-0.023, +0.002] | 5.6% | 6/123 |

## 3. Where DACS gains over source-only continuation

Images are binned by the mean SourceOnly Dice of the other five source runs. Values are image means with intervals from a joint bootstrap over runs and groups; the overall gain can therefore differ slightly from controls.md, which averages groups. Share = share of polyp images. Contribution = share × change.

### DACS λ=0.5

| Target | SourceOnly Dice | Overall Δ Dice | Bin | Share | Δ Dice [95% CI] | Contribution | Δ recall |
|---|---:|---:|---|---:|---|---:|---:|
| ClinicDB | 0.797 | +0.020 | hard (< 0.5) | 12% | +0.092 [+0.024, +0.158] | +0.011 | +0.098 |
|  | |  | middle (0.5 to 0.9) | 35% | +0.023 [-0.000, +0.053] | +0.008 | +0.031 |
|  | |  | easy (≥ 0.9) | 52% | +0.001 [-0.009, +0.014] | +0.001 | +0.005 |
| ETIS | 0.577 | +0.057 | hard (< 0.5) | 36% | +0.143 [+0.085, +0.211] | +0.051 | +0.177 |
|  | |  | middle (0.5 to 0.9) | 32% | +0.023 [-0.025, +0.067] | +0.007 | +0.088 |
|  | |  | easy (≥ 0.9) | 32% | -0.007 [-0.024, +0.010] | -0.002 | +0.021 |
| ColonDB | 0.659 | +0.083 | hard (< 0.5) | 26% | +0.283 [+0.204, +0.361] | +0.074 | +0.291 |
|  | |  | middle (0.5 to 0.9) | 39% | +0.032 [+0.004, +0.061] | +0.012 | +0.108 |
|  | |  | easy (≥ 0.9) | 35% | -0.011 [-0.026, +0.002] | -0.004 | +0.022 |
| PolypGen | 0.739 | +0.005 | hard (< 0.5) | 19% | +0.025 [-0.000, +0.063] | +0.005 | +0.046 |
|  | |  | middle (0.5 to 0.9) | 36% | -0.000 [-0.021, +0.014] | -0.000 | +0.033 |
|  | |  | easy (≥ 0.9) | 46% | +0.001 [-0.006, +0.006] | +0.000 | +0.010 |
| FAR | 0.685 | -0.001 | hard (< 0.5) | 24% | +0.008 [-0.028, +0.041] | +0.002 | +0.023 |
|  | |  | middle (0.5 to 0.9) | 47% | -0.003 [-0.020, +0.014] | -0.001 | +0.015 |
|  | |  | easy (≥ 0.9) | 29% | -0.004 [-0.016, +0.006] | -0.001 | +0.006 |
| Hanoi | 0.884 | -0.002 | hard (< 0.5) | 5% | +0.047 [-0.003, +0.105] | +0.002 | +0.067 |
|  | |  | middle (0.5 to 0.9) | 22% | -0.007 [-0.020, +0.004] | -0.002 | +0.027 |
|  | |  | easy (≥ 0.9) | 73% | -0.004 [-0.008, -0.001] | -0.003 | +0.007 |

Standardised gain: each target's bin changes applied to the average bin mix of the six targets (20% / 35% / 44%). Observed differences that remain here are not explained by the share of hard images.

| | ClinicDB | ETIS | ColonDB | PolypGen | FAR | Hanoi |
|---|---:|---:|---:|---:|---:|---:|
| Observed | +0.020 | +0.057 | +0.083 | +0.005 | -0.001 | -0.002 |
| Same mix | +0.027 | +0.034 | +0.064 | +0.005 | -0.001 | +0.005 |

### DACS λ=1

| Target | SourceOnly Dice | Overall Δ Dice | Bin | Share | Δ Dice [95% CI] | Contribution | Δ recall |
|---|---:|---:|---|---:|---|---:|---:|
| ClinicDB | 0.797 | +0.019 | hard (< 0.5) | 12% | +0.117 [+0.034, +0.215] | +0.014 | +0.125 |
|  | |  | middle (0.5 to 0.9) | 35% | +0.020 [-0.007, +0.050] | +0.007 | +0.043 |
|  | |  | easy (≥ 0.9) | 52% | -0.005 [-0.019, +0.008] | -0.002 | +0.007 |
| ETIS | 0.577 | +0.090 | hard (< 0.5) | 36% | +0.241 [+0.172, +0.322] | +0.087 | +0.305 |
|  | |  | middle (0.5 to 0.9) | 32% | +0.019 [-0.032, +0.068] | +0.006 | +0.115 |
|  | |  | easy (≥ 0.9) | 32% | -0.007 [-0.025, +0.012] | -0.002 | +0.028 |
| ColonDB | 0.659 | +0.098 | hard (< 0.5) | 26% | +0.354 [+0.263, +0.435] | +0.092 | +0.391 |
|  | |  | middle (0.5 to 0.9) | 39% | +0.030 [+0.001, +0.060] | +0.012 | +0.131 |
|  | |  | easy (≥ 0.9) | 35% | -0.019 [-0.039, -0.002] | -0.007 | +0.023 |
| PolypGen | 0.739 | +0.007 | hard (< 0.5) | 19% | +0.042 [+0.017, +0.086] | +0.008 | +0.072 |
|  | |  | middle (0.5 to 0.9) | 36% | -0.003 [-0.028, +0.015] | -0.001 | +0.041 |
|  | |  | easy (≥ 0.9) | 46% | -0.001 [-0.008, +0.003] | -0.000 | +0.011 |
| FAR | 0.685 | +0.005 | hard (< 0.5) | 24% | +0.030 [-0.005, +0.069] | +0.007 | +0.033 |
|  | |  | middle (0.5 to 0.9) | 47% | -0.003 [-0.021, +0.016] | -0.001 | +0.015 |
|  | |  | easy (≥ 0.9) | 29% | -0.004 [-0.018, +0.007] | -0.001 | +0.006 |
| Hanoi | 0.884 | -0.005 | hard (< 0.5) | 5% | +0.059 [+0.009, +0.114] | +0.003 | +0.093 |
|  | |  | middle (0.5 to 0.9) | 22% | -0.012 [-0.030, +0.005] | -0.003 | +0.040 |
|  | |  | easy (≥ 0.9) | 73% | -0.008 [-0.014, -0.003] | -0.006 | +0.010 |

Standardised gain: each target's bin changes applied to the average bin mix of the six targets (20% / 35% / 44%). Observed differences that remain here are not explained by the share of hard images.

| | ClinicDB | ETIS | ColonDB | PolypGen | FAR | Hanoi |
|---|---:|---:|---:|---:|---:|---:|
| Observed | +0.019 | +0.090 | +0.098 | +0.007 | +0.005 | -0.005 |
| Same mix | +0.029 | +0.052 | +0.074 | +0.007 | +0.003 | +0.004 |
