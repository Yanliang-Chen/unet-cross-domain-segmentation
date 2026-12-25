# Lambda, training length and small polyps

From results/benchmark/<target>/candidates.csv (benchmark/curves.py). Figures: `figures/step_curves.png`, `figures/step_fpr.png`.

## 1. DACS strength (deployed Source-Risk pick, mean over 6 base runs)

| Target | Dice λ 0.5 | Dice λ 1 | Normal FPR λ 0.5 | Normal FPR λ 1 |
|---|---:|---:|---:|---:|
| ClinicDB | 0.808 | 0.807 | – | – |
| ETIS | 0.644 | 0.678 | – | – |
| ColonDB | 0.737 | 0.752 | – | – |
| PolypGen | 0.741 | 0.743 | 16.1% | 18.7% |
| FAR | 0.699 | 0.704 | 46.7% | 44.9% |

## 2. Training length (λ=0.5)

Per trajectory: start = warm start (SourceOnly pick); last = step 2000; pick = Source-Risk pick; best = best saved checkpoint by target Dice (needs labels); regret = best − pick. Means over trajectories.

| Target | Method | Start | Last | Pick | Best | Regret | Mean pick step | Pick = last |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ClinicDB | DACS | 0.797 | 0.796 | 0.808 | 0.816 | 0.008 | 1267 | 1/6 |
| ClinicDB | MinEnt+MMD | 0.797 | 0.749 | 0.785 | 0.790 | 0.005 | 733 | 0/6 |
| ClinicDB | FDA | 0.797 | 0.775 | 0.784 | 0.792 | 0.007 | 1267 | 1/6 |
| ClinicDB | Control | 0.797 | 0.795 | 0.794 | 0.804 | 0.010 | 1000 | 1/6 |
| ETIS | DACS | 0.577 | 0.662 | 0.644 | 0.666 | 0.021 | 1333 | 2/6 |
| ETIS | MinEnt+MMD | 0.577 | 0.577 | 0.603 | 0.625 | 0.022 | 533 | 0/6 |
| ETIS | FDA | 0.577 | 0.608 | 0.607 | 0.624 | 0.017 | 1400 | 2/6 |
| ETIS | Control | 0.577 | 0.587 | 0.606 | 0.617 | 0.011 | 1067 | 1/6 |
| ColonDB | DACS | 0.659 | 0.735 | 0.737 | 0.747 | 0.011 | 1333 | 1/6 |
| ColonDB | MinEnt+MMD | 0.659 | 0.633 | 0.665 | 0.674 | 0.009 | 533 | 0/6 |
| ColonDB | FDA | 0.659 | 0.617 | 0.616 | 0.643 | 0.027 | 1200 | 1/6 |
| ColonDB | Control | 0.659 | 0.677 | 0.685 | 0.688 | 0.003 | 1600 | 3/6 |
| PolypGen | DACS | 0.739 | 0.734 | 0.741 | 0.744 | 0.002 | 1333 | 2/6 |
| PolypGen | MinEnt+MMD | 0.739 | 0.708 | 0.737 | 0.737 | 0.000 | 400 | 0/6 |
| PolypGen | FDA | 0.739 | 0.727 | 0.733 | 0.736 | 0.004 | 1000 | 0/6 |
| PolypGen | Control | 0.739 | 0.734 | 0.736 | 0.742 | 0.006 | 1333 | 1/6 |
| FAR | DACS | 0.685 | 0.695 | 0.699 | 0.707 | 0.008 | 1667 | 2/6 |
| FAR | MinEnt+MMD | 0.685 | 0.672 | 0.697 | 0.700 | 0.003 | 600 | 0/6 |
| FAR | FDA | 0.685 | 0.669 | 0.674 | 0.680 | 0.006 | 1400 | 2/6 |
| FAR | Control | 0.685 | 0.687 | 0.691 | 0.700 | 0.009 | 1667 | 4/6 |

## 3. Small-polyp Dice (GT below 2% of the image; deployed picks, λ=0.5)

Cells: small-polyp Dice (all-polyp Dice). Gain columns: mean over trajectories of the difference to the same base run's SourceOnly pick, with wins.

| Method | ClinicDB (n=36) | ETIS (n=100) | ColonDB (n=97) | PolypGen (n=293) | FAR (n=123) |
|---|---:|---:|---:|---:|---:|
| SourceOnly | 0.705 (0.797) | 0.502 (0.577) | 0.580 (0.659) | 0.568 (0.739) | 0.540 (0.685) |
| Control | 0.712 (0.794) | 0.530 (0.606) | 0.567 (0.685) | 0.567 (0.736) | 0.560 (0.691) |
| AdaBN | 0.720 (0.808) | 0.447 (0.575) | 0.579 (0.704) | 0.423 (0.672) | 0.337 (0.546) |
| DACS | 0.722 (0.808) | 0.555 (0.644) | 0.593 (0.737) | 0.561 (0.741) | 0.564 (0.699) |
| MinEnt+MMD | 0.705 (0.785) | 0.536 (0.603) | 0.556 (0.665) | 0.573 (0.737) | 0.596 (0.697) |
| FDA | 0.737 (0.784) | 0.521 (0.607) | 0.502 (0.616) | 0.559 (0.733) | 0.529 (0.674) |
| MinEnt | 0.704 (0.792) | 0.531 (0.598) | 0.574 (0.655) | 0.570 (0.737) | 0.582 (0.699) |
| MMD | 0.697 (0.778) | 0.523 (0.607) | 0.572 (0.674) | 0.567 (0.735) | 0.558 (0.684) |
| DANN | 0.706 (0.785) | – | – | – | – |

| Method | ClinicDB | ETIS | ColonDB | PolypGen | FAR |
|---|---|---|---|---|---|
| DACS gain vs SourceOnly | +0.017 (4/6; all +0.011) | +0.053 (6/6; all +0.067) | +0.013 (4/6; all +0.077) | -0.006 (1/6; all +0.002) | +0.024 (5/6; all +0.013) |
| MinEnt+MMD gain vs SourceOnly | -0.001 (4/6; all -0.012) | +0.034 (6/6; all +0.026) | -0.024 (1/6; all +0.006) | +0.006 (4/6; all -0.003) | +0.055 (6/6; all +0.012) |
| FDA gain vs SourceOnly | +0.032 (5/6; all -0.012) | +0.019 (5/6; all +0.030) | -0.078 (0/6; all -0.043) | -0.009 (1/6; all -0.007) | -0.012 (2/6; all -0.012) |
| Control gain vs SourceOnly | +0.007 (5/6; all -0.003) | +0.028 (5/6; all +0.028) | -0.013 (1/6; all +0.026) | -0.001 (3/6; all -0.003) | +0.020 (4/6; all +0.005) |
