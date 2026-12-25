# PolypDB Hanoi 

1000 WLI polyp images from Hanoi Medical University / IGH (Fujinon). The set was already used during development, so this is not an unseen test; transductive like the other targets; bootstrap over patient groups (Dice: 256 patients; small-polyp Dice: the 110 patients with small polyps). Rule fixed before training.

## Primary test

DACS λ=1, Source-Risk pick per trajectory, paired Dice gain over the same base run's SourceOnly pick: **-0.010 [-0.020, -0.000]** (1/6 runs better) → **criterion not met** (criterion: interval above zero).

## Levels

| Model | Mean Dice (6 runs) | Small-polyp Dice | Single deployed model (run, step): Dice |
|---|---:|---:|---|
| SourceOnly | 0.884 | 0.772 | a0_seed43 step 33: 0.889 |
| Source-only continuation | 0.881 | 0.770 | a1_seed43 step 1600: 0.878 |
| DACS λ=1 | 0.876 | 0.756 | a1_seed42 step 1200: 0.881 |
| DACS without paste λ=0.5 | 0.886 | 0.780 | a0_seed43 step 400: 0.887 |

## Secondary comparisons

| Comparison | Dice [95% CI] | Small-polyp Dice [95% CI] |
|---|---|---|
| DACS λ=1 − Source-only continuation | -0.007 [-0.015, -0.000] | -0.019 [-0.042, +0.000] |
| DACS without paste λ=0.5 − SourceOnly | +0.002 [-0.003, +0.008] | +0.003 [-0.014, +0.022] |
| DACS without paste λ=0.5 − Source-only continuation | +0.004 [+0.001, +0.008] | +0.009 [-0.005, +0.025] |
| Source-only continuation − SourceOnly | -0.003 [-0.008, +0.004] | -0.006 [-0.024, +0.013] |
| Primary small-polyp gain (DACS λ=1 − SourceOnly) | – | -0.025 [-0.050, -0.002] |
