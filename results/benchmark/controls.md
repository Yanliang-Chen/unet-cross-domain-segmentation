# Comparisons with source-only continuation (main reference)

Source-only continuation = the control's source batches without the target forward, so target images never reach the network (one set of 6 runs, scored on every target). Paired differences (same base run; λ 0.5 unless named) with 95% intervals; normal FPR in percentage points.

## ClinicDB (source-only continuation: Dice 0.788, small 0.685)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 20 videos; small-polyp Dice: 9 videos.

| Comparison | Dice | Small-polyp Dice |
|---|---|---|
| Control − source-only continuation (target images in BatchNorm) | +0.005 [-0.015, +0.029] | +0.012 [-0.050, +0.078] |
| Source-only continuation − SourceOnly (more source training) | -0.006 [-0.028, +0.016] | -0.001 [-0.069, +0.076] |
| DACS − source-only continuation | +0.025 [+0.003, +0.059] | +0.031 [-0.025, +0.107] |
| MinEnt+MMD − source-only continuation | -0.004 [-0.027, +0.019] | -0.009 [-0.081, +0.052] |
| FDA − source-only continuation | -0.003 [-0.033, +0.029] | +0.031 [-0.034, +0.098] |
| DACS λ=1 − source-only continuation | +0.029 [+0.001, +0.074] | +0.015 [-0.042, +0.086] |
| DACS without paste − source-only continuation | -0.005 [-0.038, +0.021] | +0.032 [-0.060, +0.110] |
| DACS without confidence weight − source-only continuation | +0.022 [+0.000, +0.052] | +0.041 [-0.020, +0.122] |
| AdaBN − source-only continuation | +0.028 [+0.003, +0.060] | +0.044 [-0.031, +0.132] |
| MinEnt − source-only continuation | +0.004 [-0.015, +0.023] | +0.012 [-0.041, +0.070] |
| AdvEnt − source-only continuation | +0.003 [-0.014, +0.024] | +0.009 [-0.055, +0.070] |
| DANN − source-only continuation | -0.005 [-0.028, +0.017] | -0.006 [-0.065, +0.051] |
| MMD − source-only continuation | -0.007 [-0.032, +0.021] | -0.012 [-0.078, +0.050] |
| BNM − source-only continuation | +0.005 [-0.010, +0.025] | +0.006 [-0.043, +0.056] |
| MCC − source-only continuation | -0.002 [-0.027, +0.029] | +0.002 [-0.038, +0.056] |
| Mean Teacher − source-only continuation | -0.008 [-0.035, +0.017] | +0.026 [-0.052, +0.100] |

## ETIS (source-only continuation: Dice 0.588, small 0.521)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 196 single images; small-polyp Dice: 100 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Comparison | Dice | Small-polyp Dice |
|---|---|---|
| Control − source-only continuation (target images in BatchNorm) | +0.018 [-0.002, +0.036] | +0.009 [-0.011, +0.029] |
| Source-only continuation − SourceOnly (more source training) | +0.011 [-0.009, +0.033] | +0.019 [-0.008, +0.050] |
| DACS − source-only continuation | +0.057 [+0.031, +0.083] | +0.034 [+0.005, +0.067] |
| MinEnt+MMD − source-only continuation | +0.015 [-0.014, +0.044] | +0.016 [-0.017, +0.045] |
| FDA − source-only continuation | +0.019 [-0.012, +0.052] | +0.001 [-0.038, +0.039] |
| DACS λ=1 − source-only continuation | +0.090 [+0.059, +0.127] | +0.063 [+0.022, +0.106] |
| DACS without paste − source-only continuation | +0.028 [+0.007, +0.049] | +0.021 [-0.002, +0.043] |
| AdaBN − source-only continuation | -0.013 [-0.059, +0.029] | -0.073 [-0.144, -0.014] |
| MinEnt − source-only continuation | +0.010 [-0.011, +0.031] | +0.010 [-0.018, +0.037] |
| MMD − source-only continuation | +0.019 [-0.012, +0.052] | +0.002 [-0.036, +0.043] |

## ColonDB (source-only continuation: Dice 0.654, small 0.560)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 380 single images; small-polyp Dice: 97 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Comparison | Dice | Small-polyp Dice |
|---|---|---|
| Control − source-only continuation (target images in BatchNorm) | +0.031 [+0.011, +0.053] | +0.007 [-0.021, +0.038] |
| Source-only continuation − SourceOnly (more source training) | -0.005 [-0.020, +0.009] | -0.020 [-0.053, +0.007] |
| DACS − source-only continuation | +0.083 [+0.056, +0.112] | +0.033 [-0.004, +0.075] |
| MinEnt+MMD − source-only continuation | +0.011 [-0.011, +0.035] | -0.004 [-0.041, +0.040] |
| FDA − source-only continuation | -0.038 [-0.060, -0.018] | -0.058 [-0.111, -0.003] |
| DACS λ=1 − source-only continuation | +0.098 [+0.067, +0.131] | +0.044 [-0.000, +0.098] |
| DACS without paste − source-only continuation | +0.026 [+0.005, +0.049] | +0.033 [-0.011, +0.078] |
| AdaBN − source-only continuation | +0.050 [+0.025, +0.078] | +0.019 [-0.028, +0.072] |
| MinEnt − source-only continuation | +0.001 [-0.016, +0.020] | +0.014 [-0.005, +0.035] |
| MMD − source-only continuation | +0.019 [-0.000, +0.040] | +0.012 [-0.030, +0.060] |

## PolypGen (source-only continuation: Dice 0.736, small 0.566, normal FPR 13.3%)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 6 centres; small-polyp Dice: 6 centres; normal-image FPR: 10 negative sequences; empty-mask FPR: 6 centres.

| Comparison | Dice | Small-polyp Dice | Normal FPR (points) |
|---|---|---|---|
| Control − source-only continuation (target images in BatchNorm) | +0.001 [-0.009, +0.013] | +0.002 [-0.013, +0.019] | +2.8 [-4.5, +10.3] |
| Source-only continuation − SourceOnly (more source training) | -0.004 [-0.016, +0.008] | -0.005 [-0.025, +0.017] | -1.4 [-5.6, +2.7] |
| DACS − source-only continuation | +0.006 [-0.005, +0.015] | -0.001 [-0.025, +0.018] | +3.1 [-1.1, +7.6] |
| MinEnt+MMD − source-only continuation | +0.000 [-0.008, +0.007] | +0.012 [-0.005, +0.029] | -0.8 [-6.6, +5.0] |
| FDA − source-only continuation | -0.001 [-0.015, +0.014] | -0.005 [-0.030, +0.020] | +10.2 [+0.7, +21.3] |
| DACS λ=1 − source-only continuation | +0.007 [-0.004, +0.017] | -0.005 [-0.033, +0.018] | +5.9 [+2.7, +10.7] |
| DACS without paste − source-only continuation | +0.009 [+0.001, +0.018] | +0.017 [-0.001, +0.036] | -3.2 [-7.5, +2.2] |
| AdaBN − source-only continuation | -0.062 [-0.087, -0.038] | -0.143 [-0.180, -0.108] | +41.4 [+31.7, +50.3] |
| MinEnt − source-only continuation | +0.002 [-0.008, +0.012] | +0.006 [-0.015, +0.024] | -4.9 [-9.5, +1.0] |
| MMD − source-only continuation | -0.000 [-0.009, +0.007] | +0.006 [-0.021, +0.028] | +2.0 [-4.5, +8.7] |

## FAR (source-only continuation: Dice 0.699, small 0.566, normal FPR 45.5%)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 186 patients with polyp images; small-polyp Dice: 93 patients; normal-image FPR: 444 patients.

| Comparison | Dice | Small-polyp Dice | Normal FPR (points) |
|---|---|---|---|
| Control − source-only continuation (target images in BatchNorm) | -0.012 [-0.025, +0.002] | -0.006 [-0.034, +0.022] | +3.3 [+0.0, +5.7] |
| Source-only continuation − SourceOnly (more source training) | +0.019 [+0.001, +0.040] | +0.023 [-0.012, +0.057] | -1.5 [-4.5, +1.6] |
| DACS − source-only continuation | -0.000 [-0.014, +0.013] | +0.000 [-0.025, +0.024] | +1.3 [-4.8, +7.6] |
| MinEnt+MMD − source-only continuation | -0.006 [-0.026, +0.013] | +0.024 [-0.004, +0.055] | +0.2 [-3.7, +4.3] |
| FDA − source-only continuation | -0.023 [-0.051, +0.006] | -0.041 [-0.097, +0.014] | +8.4 [+3.2, +13.1] |
| DACS λ=1 − source-only continuation | +0.007 [-0.008, +0.023] | +0.012 [-0.016, +0.039] | -0.3 [-5.7, +5.5] |
| DACS without paste − source-only continuation | +0.008 [-0.011, +0.026] | +0.025 [-0.010, +0.058] | -8.0 [-15.2, +0.4] |
| DACS without confidence weight − source-only continuation | -0.001 [-0.015, +0.013] | -0.004 [-0.031, +0.025] | +4.2 [-2.4, +10.2] |
| AdaBN − source-only continuation | -0.156 [-0.192, -0.123] | -0.225 [-0.278, -0.173] | +40.1 [+37.0, +43.1] |
| MinEnt − source-only continuation | -0.001 [-0.015, +0.012] | +0.011 [-0.011, +0.034] | -9.3 [-13.8, -5.0] |
| MMD − source-only continuation | -0.019 [-0.043, +0.003] | -0.010 [-0.045, +0.027] | +8.9 [+5.2, +12.6] |
