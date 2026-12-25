# Small-component removal on deployed models

Each trajectory's Source-Risk pick; predicted 8-connected components smaller than 0.1% (primary) or 0.41% (sensitivity) of the native image are removed. Δ = after − before, per-group mean with lambdas averaged per base run; 95% interval from 2000 joint bootstrap draws over base runs and image groups. Small Dice = polyps below 2% of the image. Normal FPR = share of normal images with any predicted pixel.

## clinicdb

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 20 videos; small-polyp Dice: 9 videos.

| Algorithm | Picks | Dice | ΔDice 0.1% [95% CI] | ΔDice 0.41% | Small Dice → 0.1% |
|---|---|---|---|---|---|
| source_only | 6 | 0.797 | -0.000 [-0.001, +0.000] | -0.002 | 0.705 → 0.706 |
| continue | 6 | 0.794 | -0.000 [-0.001, +0.000] | -0.002 | 0.712 → 0.712 |
| dacs | 6 | 0.808 | +0.000 [-0.000, +0.001] | -0.000 | 0.722 → 0.723 |
| minent_mmd | 6 | 0.785 | -0.001 [-0.002, +0.000] | -0.003 | 0.705 → 0.705 |
| fda | 6 | 0.784 | -0.000 [-0.000, +0.000] | -0.001 | 0.737 → 0.738 |

## etis

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 196 single images; small-polyp Dice: 100 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Algorithm | Picks | Dice | ΔDice 0.1% [95% CI] | ΔDice 0.41% | Small Dice → 0.1% |
|---|---|---|---|---|---|
| source_only | 6 | 0.577 | -0.001 [-0.002, +0.001] | -0.007 | 0.502 → 0.502 |
| continue | 6 | 0.606 | -0.000 [-0.002, +0.001] | -0.008 | 0.530 → 0.529 |
| dacs | 6 | 0.644 | -0.000 [-0.002, +0.001] | -0.010 | 0.555 → 0.555 |
| minent_mmd | 6 | 0.603 | -0.001 [-0.004, +0.000] | -0.010 | 0.536 → 0.535 |
| fda | 6 | 0.607 | -0.000 [-0.001, +0.001] | -0.008 | 0.521 → 0.521 |

## colondb

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 380 single images; small-polyp Dice: 97 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Algorithm | Picks | Dice | ΔDice 0.1% [95% CI] | ΔDice 0.41% | Small Dice → 0.1% |
|---|---|---|---|---|---|
| source_only | 6 | 0.659 | -0.001 [-0.002, -0.000] | -0.005 | 0.580 → 0.577 |
| continue | 6 | 0.685 | -0.000 [-0.001, +0.000] | -0.004 | 0.567 → 0.565 |
| dacs | 6 | 0.737 | +0.000 [-0.000, +0.001] | -0.001 | 0.593 → 0.593 |
| minent_mmd | 6 | 0.665 | -0.000 [-0.001, +0.000] | -0.006 | 0.556 → 0.556 |
| fda | 6 | 0.616 | -0.000 [-0.001, +0.000] | -0.003 | 0.502 → 0.501 |

## polypgen

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 6 centres; small-polyp Dice: 6 centres; normal-image FPR: 10 negative sequences; empty-mask FPR: 6 centres.

| Algorithm | Picks | Dice | ΔDice 0.1% [95% CI] | ΔDice 0.41% | Small Dice → 0.1% | Normal FPR | ΔFPR 0.1% [95% CI] (points) | ΔFPR 0.41% |
|---|---|---|---|---|---|---|---|---|
| source_only | 6 | 0.739 | +0.000 [-0.000, +0.000] | -0.005 | 0.568 → 0.568 | 14.5% | -3.3 [-4.4, -2.2] | -6.5 |
| continue | 6 | 0.736 | -0.000 [-0.001, +0.000] | -0.004 | 0.567 → 0.567 | 15.7% | -3.5 [-4.6, -2.5] | -6.5 |
| dacs | 6 | 0.741 | -0.000 [-0.001, +0.000] | -0.004 | 0.561 → 0.561 | 16.1% | -3.8 [-4.9, -2.6] | -7.0 |
| minent_mmd | 6 | 0.737 | -0.000 [-0.000, +0.000] | -0.005 | 0.573 → 0.573 | 12.2% | -2.5 [-3.5, -1.6] | -5.3 |
| fda | 6 | 0.733 | +0.000 [-0.001, +0.001] | -0.003 | 0.559 → 0.559 | 24.1% | -4.2 [-5.7, -2.9] | -8.8 |

## far

Levels are image means. Paired differences are averaged per group and bootstrapped jointly over base runs and groups; groups resampled per endpoint: Dice: 186 patients with polyp images; small-polyp Dice: 93 patients; normal-image FPR: 444 patients.

| Algorithm | Picks | Dice | ΔDice 0.1% [95% CI] | ΔDice 0.41% | Small Dice → 0.1% | Normal FPR | ΔFPR 0.1% [95% CI] (points) | ΔFPR 0.41% |
|---|---|---|---|---|---|---|---|---|
| source_only | 6 | 0.685 | +0.001 [-0.001, +0.002] | +0.002 | 0.540 → 0.542 | 46.9% | -6.7 [-7.2, -6.1] | -13.8 |
| continue | 6 | 0.691 | +0.000 [-0.001, +0.001] | -0.002 | 0.560 → 0.561 | 48.8% | -6.5 [-7.2, -5.8] | -13.7 |
| dacs | 6 | 0.699 | +0.001 [-0.001, +0.001] | +0.001 | 0.564 → 0.565 | 46.7% | -6.8 [-7.4, -6.4] | -14.2 |
| minent_mmd | 6 | 0.697 | +0.001 [-0.000, +0.001] | -0.000 | 0.596 → 0.597 | 45.5% | -7.0 [-8.3, -6.0] | -14.2 |
| fda | 6 | 0.674 | +0.000 [-0.000, +0.001] | -0.003 | 0.529 → 0.529 | 53.9% | -6.5 [-7.1, -5.8] | -13.5 |
