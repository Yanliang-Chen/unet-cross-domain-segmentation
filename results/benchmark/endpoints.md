# Endpoints vs SourceOnly

Deployed Source-Risk picks; each cell is the method's mean level, then the paired difference to the same base run's SourceOnly pick with its 95% interval (joint bootstrap over base runs and groups). Dice column uses report.py's intervals; the other columns use a fixed seed per comparison. FPR in percentage points. Verdict: Dice interval above zero = Dice better; normal-FPR (any pixel) interval below zero = FPR lower. Levels are image means; differences are group-weighted (video/centre/patient where available), so a difference can disagree with the gap between two levels when groups differ in size (PolypGen empty-mask images come from few groups).

## ClinicDB (427 polyp images, 36 small)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 20 videos; small-polyp Dice: 9 videos.

| Method | Dice | Small-polyp Dice | Verdict |
|---|---|---|---|
| SourceOnly | 0.797 | 0.705 | reference |
| DACS | 0.808 +0.019 [-0.003, +0.047] | 0.722 +0.030 [-0.030, +0.118] | not enough evidence |
| MinEnt+MMD | 0.785 -0.010 [-0.030, +0.011] | 0.705 -0.010 [-0.098, +0.071] | not enough evidence |
| FDA | 0.784 -0.008 [-0.042, +0.025] | 0.737 +0.030 [-0.050, +0.105] | not enough evidence |
| MinEnt | 0.792 -0.002 [-0.019, +0.016] | 0.704 +0.010 [-0.054, +0.101] | not enough evidence |
| MMD | 0.778 -0.013 [-0.043, +0.016] | 0.697 -0.014 [-0.093, +0.062] | not enough evidence |
| DANN | 0.785 -0.011 [-0.033, +0.008] | 0.706 -0.008 [-0.087, +0.082] | not enough evidence |
| Control | 0.794 -0.001 [-0.015, +0.015] | 0.712 +0.011 [-0.037, +0.065] | not enough evidence |
| Source-only continuation | 0.788 -0.006 [-0.029, +0.016] | 0.685 -0.001 [-0.069, +0.076] | not enough evidence |
| AdaBN | 0.808 +0.022 [+0.000, +0.051] | 0.720 +0.043 [-0.030, +0.136] | Dice better |

## ETIS (196 polyp images, 100 small)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 196 single images; small-polyp Dice: 100 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Method | Dice | Small-polyp Dice | Verdict |
|---|---|---|---|
| SourceOnly | 0.577 | 0.502 | reference |
| DACS | 0.644 +0.067 [+0.034, +0.104] | 0.555 +0.053 [+0.013, +0.098] | Dice better |
| MinEnt+MMD | 0.603 +0.026 [+0.007, +0.047] | 0.536 +0.034 [+0.007, +0.062] | Dice better |
| FDA | 0.607 +0.030 [-0.002, +0.063] | 0.521 +0.019 [-0.019, +0.057] | not enough evidence |
| MinEnt | 0.598 +0.020 [+0.006, +0.036] | 0.531 +0.029 [+0.008, +0.052] | Dice better |
| MMD | 0.607 +0.029 [+0.004, +0.055] | 0.523 +0.021 [-0.014, +0.057] | Dice better |
| Control | 0.606 +0.028 [+0.007, +0.055] | 0.530 +0.028 [-0.003, +0.065] | Dice better |
| Source-only continuation | 0.588 +0.011 [-0.009, +0.033] | 0.521 +0.019 [-0.008, +0.050] | not enough evidence |
| AdaBN | 0.575 -0.002 [-0.049, +0.041] | 0.447 -0.055 [-0.124, +0.006] | not enough evidence |

## ColonDB (380 polyp images, 97 small)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 380 single images; small-polyp Dice: 97 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Method | Dice | Small-polyp Dice | Verdict |
|---|---|---|---|
| SourceOnly | 0.659 | 0.580 | reference |
| DACS | 0.737 +0.077 [+0.053, +0.101] | 0.593 +0.013 [-0.028, +0.054] | Dice better |
| MinEnt+MMD | 0.665 +0.006 [-0.010, +0.025] | 0.556 -0.024 [-0.058, +0.004] | not enough evidence |
| FDA | 0.616 -0.043 [-0.064, -0.022] | 0.502 -0.078 [-0.132, -0.029] | Dice worse |
| MinEnt | 0.655 -0.004 [-0.020, +0.009] | 0.574 -0.006 [-0.039, +0.023] | not enough evidence |
| MMD | 0.674 +0.014 [-0.004, +0.035] | 0.572 -0.008 [-0.038, +0.020] | not enough evidence |
| Control | 0.685 +0.026 [+0.009, +0.044] | 0.567 -0.013 [-0.040, +0.008] | Dice better |
| Source-only continuation | 0.654 -0.005 [-0.020, +0.009] | 0.560 -0.020 [-0.053, +0.007] | not enough evidence |
| AdaBN | 0.704 +0.045 [+0.021, +0.069] | 0.579 -0.001 [-0.041, +0.040] | Dice better |

## PolypGen (1412 polyp images, 293 small, 1755 normal, 125 empty-mask)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 6 centres; small-polyp Dice: 6 centres; normal-image FPR: 10 negative sequences; empty-mask FPR: 6 centres.

| Method | Dice | Small-polyp Dice | Normal FPR (any) | Normal FPR (area ≥0.1%) | Empty-mask FPR | Verdict |
|---|---|---|---|---|---|---|
| SourceOnly | 0.739 | 0.568 | 14.5% | 11.5% | 43.3% | reference |
| DACS | 0.741 +0.001 [-0.004, +0.008] | 0.561 -0.006 [-0.022, +0.009] | 16.1% +1.6 [-1.3, +4.9] | 12.7% +1.3 [-1.5, +4.6] | 50.4% +4.4 [-15.4, +18.9] | not enough evidence |
| MinEnt+MMD | 0.737 -0.004 [-0.013, +0.007] | 0.573 +0.007 [-0.014, +0.030] | 12.2% -2.2 [-5.8, +1.4] | 10.0% -1.5 [-4.8, +1.9] | 40.1% -4.4 [-27.3, +7.4] | not enough evidence |
| FDA | 0.733 -0.006 [-0.020, +0.011] | 0.559 -0.009 [-0.035, +0.017] | 24.1% +8.8 [+0.1, +18.1] | 20.0% +7.9 [-0.1, +16.5] | 58.7% +5.7 [-20.7, +25.7] | FPR higher |
| MinEnt | 0.737 -0.003 [-0.010, +0.007] | 0.570 +0.002 [-0.021, +0.026] | 7.8% -6.3 [-10.7, -2.0] | 6.1% -5.0 [-9.1, -0.7] | 40.0% +1.4 [-10.8, +14.0] | FPR lower |
| MMD | 0.735 -0.005 [-0.014, +0.006] | 0.567 +0.001 [-0.023, +0.026] | 15.4% +0.6 [-3.9, +5.2] | 12.3% +0.5 [-3.9, +5.1] | 42.8% +1.5 [-10.5, +13.7] | not enough evidence |
| Control | 0.736 -0.003 [-0.014, +0.010] | 0.567 -0.003 [-0.023, +0.022] | 15.7% +1.3 [-4.2, +6.7] | 12.4% +1.1 [-3.9, +5.7] | 45.6% +7.5 [-2.2, +19.9] | not enough evidence |
| Source-only continuation | 0.736 -0.004 [-0.016, +0.008] | 0.566 -0.005 [-0.025, +0.017] | 13.3% -1.4 [-5.6, +2.7] | 10.4% -1.3 [-5.3, +2.7] | 46.1% +4.1 [-9.4, +17.6] | not enough evidence |
| AdaBN | 0.672 -0.066 [-0.091, -0.044] | 0.423 -0.148 [-0.185, -0.110] | 53.3% +39.9 [+32.2, +46.5] | 47.4% +37.2 [+29.5, +43.7] | 84.0% +31.4 [+13.2, +47.7] | worse (Dice ↓, FPR ↑) |

## FAR (432 polyp images, 123 small, 7749 normal)

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 186 patients with polyp images; small-polyp Dice: 93 patients; normal-image FPR: 444 patients.

| Method | Dice | Small-polyp Dice | Normal FPR (any) | Normal FPR (area ≥0.1%) | Verdict |
|---|---|---|---|---|---|
| SourceOnly | 0.685 | 0.540 | 46.9% | 41.0% | reference |
| DACS | 0.699 +0.019 [-0.001, +0.039] | 0.564 +0.023 [-0.013, +0.059] | 46.7% -0.1 [-8.0, +7.4] | 40.5% -0.3 [-7.6, +6.7] | not enough evidence |
| MinEnt+MMD | 0.697 +0.013 [-0.006, +0.034] | 0.596 +0.048 [+0.007, +0.087] | 45.5% -1.3 [-6.2, +2.7] | 39.1% -1.7 [-6.4, +2.0] | not enough evidence |
| FDA | 0.674 -0.004 [-0.032, +0.026] | 0.529 -0.018 [-0.080, +0.038] | 53.9% +6.9 [+0.9, +12.8] | 47.9% +7.2 [+1.2, +12.9] | FPR higher |
| MinEnt | 0.699 +0.018 [+0.002, +0.036] | 0.582 +0.034 [+0.001, +0.069] | 36.0% -10.8 [-16.3, -6.3] | 31.7% -9.0 [-14.7, -4.7] | both |
| MMD | 0.684 +0.000 [-0.017, +0.018] | 0.558 +0.014 [-0.019, +0.047] | 54.3% +7.4 [+2.9, +10.5] | 46.8% +5.8 [+1.6, +8.8] | FPR higher |
| Control | 0.691 +0.007 [-0.010, +0.027] | 0.560 +0.018 [-0.021, +0.057] | 48.8% +1.8 [-3.4, +5.7] | 42.9% +2.0 [-3.2, +5.6] | not enough evidence |
| Source-only continuation | 0.699 +0.019 [+0.000, +0.039] | 0.566 +0.023 [-0.012, +0.057] | 45.5% -1.5 [-4.5, +1.6] | 40.1% -0.8 [-3.6, +2.1] | Dice better |
| AdaBN | 0.546 -0.137 [-0.164, -0.109] | 0.337 -0.201 [-0.249, -0.157] | 86.4% +38.6 [+36.0, +41.4] | 81.1% +39.5 [+37.2, +42.0] | worse (Dice ↓, FPR ↑) |
