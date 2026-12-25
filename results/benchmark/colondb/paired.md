# Paired gains on colondb: Source-Risk pick per trajectory

Pick Dice and Normal FPR are image means. Gain = per-group Dice difference to the same base run's pick, lambda 0.5; 95% interval from 2000 joint bootstrap draws over base runs and groups. Groups: 380 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Algorithm | Trajectories | Pick Dice | Normal FPR | vs control [95% CI] | Wins | vs SourceOnly [95% CI] | Wins |
|---|---:|---:|---:|---|---:|---|---:|
| dacs | 6 | 0.737 | – | +0.052 [+0.034, +0.071] | 6/6 | +0.077 [+0.053, +0.101] | 6/6 |
| adabn | 6 | 0.704 | – | +0.019 [-0.001, +0.040] | 6/6 | +0.045 [+0.021, +0.069] | 6/6 |
| continue | 6 | 0.685 | – | +0.000 [+0.000, +0.000] | 0/6 | +0.026 [+0.009, +0.044] | 5/6 |
| dacs_nopaste | 6 | 0.681 | – | -0.004 [-0.020, +0.011] | 2/6 | +0.021 [+0.007, +0.037] | 6/6 |
| mmd | 6 | 0.674 | – | -0.011 [-0.027, +0.006] | 2/6 | +0.014 [-0.004, +0.035] | 5/6 |
| minent_mmd | 6 | 0.665 | – | -0.020 [-0.039, -0.001] | 1/6 | +0.006 [-0.010, +0.025] | 5/6 |
| source_only | 6 | 0.659 | – | -0.026 [-0.043, -0.008] | 1/6 | +0.000 [+0.000, +0.000] | 0/6 |
| minent | 6 | 0.655 | – | -0.030 [-0.052, -0.012] | 1/6 | -0.004 [-0.020, +0.009] | 3/6 |
| continue_source | 6 | 0.654 | – | -0.031 [-0.054, -0.011] | 1/6 | -0.005 [-0.020, +0.009] | 2/6 |
| fda | 6 | 0.616 | – | -0.069 [-0.096, -0.046] | 0/6 | -0.043 [-0.064, -0.022] | 0/6 |
