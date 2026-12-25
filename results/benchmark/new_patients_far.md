# New patients on FAR

Test patients never used for adaptation: 198 polyp images and 3967 normal images; adaptation used the unlabelled images of the other patients. **Levels** are image means over the test images (mean of 6 base runs). **Differences** are paired by base run and averaged per patient group, with 95% intervals from a joint bootstrap over base runs and patient groups. Groups resampled per endpoint: Dice, the 93 test patients with polyp images; small-polyp Dice, 47; normal-image FPR, all 222 test patients (those with normal images). Criteria fixed before training; the patients were already used during development, so this is not an unseen test.

## Pre-set criteria (reference: source-only continuation)

| Model | Δ Dice [95% CI] | Dice criterion (lower bound > 0) | Δ normal FPR, points [95% CI] | FPR criterion (upper bound ≤ +5) | Both criteria |
|---|---|---|---|---|---|
| DACS λ=1 (deployment rule) | +0.012 [-0.009, +0.034] | not met | -1.6 [-5.4, +2.8] | met | **not met** |
| DACS without paste λ=0.5 | +0.016 [-0.004, +0.038] | not met | -5.7 [-10.0, -1.5] | met | **not met** |

## Levels on the test patients (image means)

| Model | Dice | Small-polyp Dice | Normal FPR (any pixel) | Normal FPR (area ≥ 0.1%) |
|---|---:|---:|---:|---:|
| SourceOnly | 0.693 | 0.552 | 46.2% | 40.5% |
| Source-only continuation | 0.707 | 0.578 | 45.0% | 39.7% |
| DACS λ=1 | 0.717 | 0.593 | 43.3% | 37.3% |
| DACS λ=0.5 | 0.711 | 0.580 | 43.0% | 37.5% |
| DACS without paste λ=0.5 | 0.721 | 0.608 | 38.8% | 33.6% |

## Secondary paired differences (patient groups)

| Comparison | Δ Dice | Δ small-polyp Dice | Δ normal FPR (points) | Δ area FPR (points) |
|---|---|---|---|---|
| DACS λ=1 − SourceOnly | +0.027 [+0.004, +0.053] | +0.041 [+0.003, +0.081] | -2.9 [-7.8, +2.1] | -3.0 [-7.3, +1.1] |
| DACS without paste λ=0.5 − SourceOnly | +0.030 [+0.007, +0.056] | +0.056 [+0.013, +0.101] | -7.0 [-12.9, -1.3] | -6.5 [-12.1, -1.1] |
| Source-only continuation − SourceOnly | +0.014 [-0.008, +0.039] | +0.023 [-0.015, +0.061] | -1.3 [-4.3, +1.6] | -0.8 [-3.8, +2.2] |
| DACS λ=0.5 − source-only continuation | +0.000 [-0.020, +0.021] | +0.002 [-0.035, +0.038] | -2.2 [-5.4, +0.2] | -2.4 [-5.3, -0.1] |
| DACS λ=0.5 − DACS without paste λ=0.5 (effect of the paste) | -0.015 [-0.037, +0.005] | -0.032 [-0.072, +0.007] | +3.5 [-2.3, +8.9] | +3.4 [-2.0, +8.3] |
