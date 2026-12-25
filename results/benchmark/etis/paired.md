# Paired gains on etis: Source-Risk pick per trajectory

Pick Dice and Normal FPR are image means. Gain = per-group Dice difference to the same base run's pick, lambda 0.5; 95% interval from 2000 joint bootstrap draws over base runs and groups. Groups: 196 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow).

| Algorithm | Trajectories | Pick Dice | Normal FPR | vs control [95% CI] | Wins | vs SourceOnly [95% CI] | Wins |
|---|---:|---:|---:|---|---:|---|---:|
| dacs | 6 | 0.644 | – | +0.039 [+0.014, +0.071] | 6/6 | +0.067 [+0.034, +0.104] | 6/6 |
| dacs_nopaste | 6 | 0.616 | – | +0.011 [-0.012, +0.031] | 4/6 | +0.039 [+0.020, +0.058] | 6/6 |
| fda | 6 | 0.607 | – | +0.001 [-0.033, +0.037] | 3/6 | +0.030 [-0.002, +0.063] | 5/6 |
| mmd | 6 | 0.607 | – | +0.001 [-0.028, +0.032] | 3/6 | +0.029 [+0.004, +0.055] | 6/6 |
| continue | 6 | 0.606 | – | +0.000 [+0.000, +0.000] | 0/6 | +0.028 [+0.007, +0.055] | 6/6 |
| minent_mmd | 6 | 0.603 | – | -0.003 [-0.034, +0.023] | 3/6 | +0.026 [+0.007, +0.047] | 6/6 |
| minent | 6 | 0.598 | – | -0.008 [-0.033, +0.012] | 4/6 | +0.020 [+0.006, +0.036] | 6/6 |
| continue_source | 6 | 0.588 | – | -0.018 [-0.036, +0.000] | 1/6 | +0.011 [-0.009, +0.033] | 4/6 |
| source_only | 6 | 0.577 | – | -0.028 [-0.055, -0.007] | 0/6 | +0.000 [+0.000, +0.000] | 0/6 |
| adabn | 6 | 0.575 | – | -0.031 [-0.078, +0.012] | 1/6 | -0.002 [-0.049, +0.041] | 4/6 |
