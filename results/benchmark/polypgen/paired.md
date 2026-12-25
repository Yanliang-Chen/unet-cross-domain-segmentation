# Paired gains on polypgen: Source-Risk pick per trajectory

Pick Dice and Normal FPR are image means. Gain = per-group Dice difference to the same base run's pick, lambda 0.5; 95% interval from 2000 joint bootstrap draws over base runs and groups. Groups: 6 centres.

| Algorithm | Trajectories | Pick Dice | Normal FPR | vs control [95% CI] | Wins | vs SourceOnly [95% CI] | Wins |
|---|---:|---:|---:|---|---:|---|---:|
| dacs_nopaste | 6 | 0.744 | 0.092 | +0.008 [-0.001, +0.017] | 5/6 | +0.005 [-0.004, +0.015] | 4/6 |
| dacs | 6 | 0.741 | 0.161 | +0.004 [-0.006, +0.015] | 5/6 | +0.001 [-0.004, +0.008] | 3/6 |
| source_only | 6 | 0.739 | 0.145 | +0.003 [-0.011, +0.014] | 3/6 | +0.000 [+0.000, +0.000] | 0/6 |
| minent | 6 | 0.737 | 0.078 | +0.001 [-0.010, +0.009] | 3/6 | -0.003 [-0.010, +0.007] | 2/6 |
| minent_mmd | 6 | 0.737 | 0.122 | -0.001 [-0.013, +0.009] | 3/6 | -0.004 [-0.013, +0.007] | 1/6 |
| continue_source | 6 | 0.736 | 0.133 | -0.001 [-0.013, +0.009] | 4/6 | -0.004 [-0.016, +0.008] | 3/6 |
| continue | 6 | 0.736 | 0.157 | +0.000 [+0.000, +0.000] | 0/6 | -0.003 [-0.014, +0.010] | 3/6 |
| mmd | 6 | 0.735 | 0.154 | -0.001 [-0.010, +0.006] | 3/6 | -0.005 [-0.014, +0.006] | 1/6 |
| fda | 6 | 0.733 | 0.241 | -0.002 [-0.018, +0.015] | 3/6 | -0.006 [-0.020, +0.011] | 1/6 |
| adabn | 6 | 0.672 | 0.533 | -0.063 [-0.082, -0.044] | 0/6 | -0.066 [-0.091, -0.044] | 0/6 |
