# Paired gains on far: Source-Risk pick per trajectory

Pick Dice and Normal FPR are image means. Gain = per-group Dice difference to the same base run's pick, lambda 0.5; 95% interval from 2000 joint bootstrap draws over base runs and groups. Groups: 186 patients with polyp images.

| Algorithm | Trajectories | Pick Dice | Normal FPR | vs control [95% CI] | Wins | vs SourceOnly [95% CI] | Wins |
|---|---:|---:|---:|---|---:|---|---:|
| dacs_nopaste | 6 | 0.708 | 0.370 | +0.020 [+0.001, +0.041] | 6/6 | +0.027 [+0.010, +0.047] | 6/6 |
| minent | 6 | 0.699 | 0.360 | +0.011 [-0.002, +0.024] | 5/6 | +0.018 [+0.002, +0.036] | 5/6 |
| continue_source | 6 | 0.699 | 0.455 | +0.012 [-0.002, +0.026] | 5/6 | +0.019 [+0.000, +0.039] | 5/6 |
| dacs | 6 | 0.699 | 0.467 | +0.012 [-0.005, +0.027] | 4/6 | +0.019 [-0.001, +0.039] | 5/6 |
| dacs_noweight | 6 | 0.697 | 0.497 | +0.011 [-0.004, +0.026] | 4/6 | +0.018 [-0.000, +0.039] | 5/6 |
| minent_mmd | 6 | 0.697 | 0.455 | +0.006 [-0.013, +0.025] | 3/6 | +0.013 [-0.006, +0.034] | 5/6 |
| continue | 6 | 0.691 | 0.488 | +0.000 [+0.000, +0.000] | 0/6 | +0.007 [-0.010, +0.027] | 3/6 |
| source_only | 6 | 0.685 | 0.469 | -0.007 [-0.026, +0.010] | 3/6 | +0.000 [+0.000, +0.000] | 0/6 |
| mmd | 6 | 0.684 | 0.543 | -0.007 [-0.029, +0.014] | 3/6 | +0.000 [-0.017, +0.018] | 3/6 |
| fda | 6 | 0.674 | 0.539 | -0.011 [-0.038, +0.016] | 0/6 | -0.004 [-0.032, +0.026] | 2/6 |
| adabn | 6 | 0.546 | 0.864 | -0.144 [-0.175, -0.115] | 0/6 | -0.137 [-0.164, -0.109] | 0/6 |
