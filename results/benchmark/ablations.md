# DACS ablations

λ = 0.5 only; a checkpoint every 400 steps. Without paste: teacher pseudo-label loss on jittered target images. Without confidence weight: weight 1 outside the pasted polyp. Paired differences DACS − variant, same base run; 95% intervals.

## ClinicDB

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 20 videos; small-polyp Dice: 9 videos.

| Model (λ 0.5) | Dice | Small-polyp Dice |
|---|---:|---:|
| DACS | 0.808 | 0.722 |
| DACS without paste | 0.787 | 0.737 |
| DACS without confidence weight | 0.806 | 0.729 |

| Comparison | Dice | Small-polyp Dice |
|---|---|---|
| DACS − DACS without paste | +0.030 [-0.001, +0.073] | -0.000 [-0.055, +0.074] |
| DACS − DACS without confidence weight | +0.003 [-0.003, +0.010] | -0.010 [-0.057, +0.020] |

## ETIS

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 196 single images; small-polyp Dice: 100 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Model (λ 0.5) | Dice | Small-polyp Dice |
|---|---:|---:|
| DACS | 0.644 | 0.555 |
| DACS without paste | 0.616 | 0.541 |

| Comparison | Dice | Small-polyp Dice |
|---|---|---|
| DACS − DACS without paste | +0.028 [-0.001, +0.060] | +0.014 [-0.012, +0.045] |

## ColonDB

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 380 single images; small-polyp Dice: 97 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Model (λ 0.5) | Dice | Small-polyp Dice |
|---|---:|---:|
| DACS | 0.737 | 0.593 |
| DACS without paste | 0.681 | 0.593 |

| Comparison | Dice | Small-polyp Dice |
|---|---|---|
| DACS − DACS without paste | +0.056 [+0.034, +0.080] | -0.000 [-0.037, +0.041] |

## PolypGen

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 6 centres; small-polyp Dice: 6 centres; normal-image FPR: 10 negative sequences; empty-mask FPR: 6 centres.

| Model (λ 0.5) | Dice | Small-polyp Dice | Normal FPR |
|---|---:|---:|---:|
| DACS | 0.741 | 0.561 | 16.1% |
| DACS without paste | 0.744 | 0.582 | 9.2% |

| Comparison | Dice | Small-polyp Dice | Normal FPR (points) |
|---|---|---|---|
| DACS − DACS without paste | -0.003 [-0.012, +0.004] | -0.019 [-0.041, -0.001] | +6.2 [+4.2, +8.5] |

## FAR

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 186 patients with polyp images; small-polyp Dice: 93 patients; normal-image FPR: 444 patients.

| Model (λ 0.5) | Dice | Small-polyp Dice | Normal FPR |
|---|---:|---:|---:|
| DACS | 0.699 | 0.564 | 46.7% |
| DACS without paste | 0.708 | 0.594 | 37.0% |
| DACS without confidence weight | 0.697 | 0.561 | 49.7% |

| Comparison | Dice | Small-polyp Dice | Normal FPR (points) |
|---|---|---|---|
| DACS − DACS without paste | -0.008 [-0.026, +0.006] | -0.025 [-0.057, +0.008] | +9.4 [+3.2, +16.0] |
| DACS − DACS without confidence weight | +0.001 [-0.007, +0.008] | +0.004 [-0.010, +0.018] | -2.9 [-5.9, +0.2] |
