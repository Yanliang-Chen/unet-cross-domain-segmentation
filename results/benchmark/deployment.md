# Single deployed model

Rule: DACS, λ=1, fixed before training; checkpoint = Source-Risk pick per trajectory; single model = the base run whose pick has the highest Source-Risk. Every target had been seen when the rule was written, so this is not an independent confirmation. Dice, Small Dice and FPR columns are image means; the gain column is paired and bootstrapped over base runs and groups (ClinicDB: 20 videos; ETIS: 196 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow); ColonDB: 380 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow); PolypGen: 6 centres; FAR: 186 patients with polyp images).

| Target | λ used | Single model (run, step) | Dice | Small Dice | Normal FPR | Empty FPR | 6-run mean Dice [min, max] | Gain vs SourceOnly, 6 runs [95% CI] | SourceOnly single model Dice / FPR |
|---|---:|---|---:|---:|---:|---:|---|---|---|
| ClinicDB | 1 | a0_seed43 step 800 | 0.788 | 0.742 | – | – | 0.807 [0.788, 0.820] | +0.023 [-0.007, +0.063] (5/6) | 0.802 / – |
| ETIS | 1 | a0_seed43 step 400 | 0.670 | 0.580 | – | – | 0.678 [0.632, 0.701] | +0.101 [+0.063, +0.141] (6/6) | 0.564 / – |
| ColonDB | 1 | a0_seed43 step 2000 | 0.771 | 0.645 | – | – | 0.752 [0.731, 0.773] | +0.092 [+0.065, +0.123] (6/6) | 0.654 / – |
| PolypGen | 1 | a0_seed43 step 400 | 0.744 | 0.573 | 16.5% | 52.0% | 0.743 [0.740, 0.745] | +0.003 [-0.003, +0.008] (6/6) | 0.738 / 13.7% |
| FAR | 1 | a1_seed42 step 1600 | 0.720 | 0.609 | 37.5% | – | 0.704 [0.693, 0.720] | +0.026 [+0.008, +0.046] (5/6) | 0.687 / 42.8% |
