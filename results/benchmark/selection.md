# Label-free checkpoint selection

Positive-polyp Dice, image means. This is a supporting analysis: it explains how the deployed checkpoint is chosen without target labels and where that choice fails.

## 1. The deployment rule: Source-Risk inside each trajectory

Each trajectory is one method × base run × λ with its saved checkpoints (SourceOnly: the epochs of a source run). Pick = the checkpoint with the highest source-validation Dice; best = the best saved checkpoint by target Dice (needs labels); regret = best − pick. Failures = trajectories with regret ≥ 0.05 Dice, a descriptive threshold set after the curves analysis (about the size of a typical method gain), not a test. Adapted runs save a checkpoint every 400 steps.

| Target | Method | Trajectories | Pick Dice | Best Dice | Mean regret | Max regret | Failures |
|---|---|---:|---:|---:|---:|---:|---:|
| ClinicDB | DACS | 12 | 0.807 | 0.816 | 0.009 | 0.034 | 0/12 |
| ClinicDB | DACS without paste | 6 | 0.787 | 0.809 | 0.022 | 0.038 | 0/6 |
| ClinicDB | DACS without confidence weight | 6 | 0.806 | 0.817 | 0.012 | 0.040 | 0/6 |
| ClinicDB | MinEnt+MMD | 6 | 0.785 | 0.790 | 0.005 | 0.028 | 0/6 |
| ClinicDB | FDA | 6 | 0.784 | 0.792 | 0.007 | 0.018 | 0/6 |
| ClinicDB | MinEnt | 6 | 0.792 | 0.802 | 0.010 | 0.022 | 0/6 |
| ClinicDB | MMD | 6 | 0.778 | 0.797 | 0.019 | 0.030 | 0/6 |
| ClinicDB | DANN | 6 | 0.785 | 0.803 | 0.018 | 0.043 | 0/6 |
| ClinicDB | AdvEnt | 6 | 0.791 | 0.802 | 0.011 | 0.018 | 0/6 |
| ClinicDB | BNM | 6 | 0.794 | 0.806 | 0.012 | 0.021 | 0/6 |
| ClinicDB | MCC | 6 | 0.781 | 0.803 | 0.022 | 0.041 | 0/6 |
| ClinicDB | Mean Teacher | 6 | 0.781 | 0.792 | 0.011 | 0.026 | 0/6 |
| ClinicDB | AdaBN | 6 | 0.808 | 0.808 | 0.000 | 0.000 | 0/6 |
| ClinicDB | Source-only continuation | 6 | 0.788 | 0.799 | 0.011 | 0.024 | 0/6 |
| ClinicDB | Control | 6 | 0.794 | 0.804 | 0.010 | 0.020 | 0/6 |
| ClinicDB | SourceOnly | 6 | 0.797 | 0.805 | 0.009 | 0.017 | 0/6 |
| ETIS | DACS | 12 | 0.661 | 0.680 | 0.018 | 0.059 | 2/12 |
| ETIS | DACS without paste | 6 | 0.616 | 0.629 | 0.013 | 0.044 | 0/6 |
| ETIS | MinEnt+MMD | 6 | 0.603 | 0.625 | 0.022 | 0.047 | 0/6 |
| ETIS | FDA | 6 | 0.607 | 0.624 | 0.017 | 0.036 | 0/6 |
| ETIS | MinEnt | 6 | 0.598 | 0.610 | 0.013 | 0.042 | 0/6 |
| ETIS | MMD | 6 | 0.607 | 0.622 | 0.015 | 0.040 | 0/6 |
| ETIS | AdaBN | 6 | 0.575 | 0.575 | 0.000 | 0.000 | 0/6 |
| ETIS | Source-only continuation | 6 | 0.588 | 0.603 | 0.015 | 0.033 | 0/6 |
| ETIS | Control | 6 | 0.606 | 0.617 | 0.011 | 0.028 | 0/6 |
| ETIS | SourceOnly | 6 | 0.577 | 0.594 | 0.017 | 0.025 | 0/6 |
| ColonDB | DACS | 12 | 0.744 | 0.753 | 0.009 | 0.022 | 0/12 |
| ColonDB | DACS without paste | 6 | 0.681 | 0.694 | 0.013 | 0.030 | 0/6 |
| ColonDB | MinEnt+MMD | 6 | 0.665 | 0.674 | 0.009 | 0.023 | 0/6 |
| ColonDB | FDA | 6 | 0.616 | 0.643 | 0.027 | 0.052 | 1/6 |
| ColonDB | MinEnt | 6 | 0.655 | 0.665 | 0.011 | 0.026 | 0/6 |
| ColonDB | MMD | 6 | 0.674 | 0.686 | 0.012 | 0.028 | 0/6 |
| ColonDB | AdaBN | 6 | 0.704 | 0.704 | 0.000 | 0.000 | 0/6 |
| ColonDB | Source-only continuation | 6 | 0.654 | 0.667 | 0.013 | 0.033 | 0/6 |
| ColonDB | Control | 6 | 0.685 | 0.688 | 0.003 | 0.012 | 0/6 |
| ColonDB | SourceOnly | 6 | 0.659 | 0.680 | 0.020 | 0.035 | 0/6 |
| PolypGen | DACS | 12 | 0.742 | 0.745 | 0.003 | 0.012 | 0/12 |
| PolypGen | DACS without paste | 6 | 0.744 | 0.748 | 0.005 | 0.009 | 0/6 |
| PolypGen | MinEnt+MMD | 6 | 0.737 | 0.737 | 0.000 | 0.000 | 0/6 |
| PolypGen | FDA | 6 | 0.733 | 0.736 | 0.004 | 0.009 | 0/6 |
| PolypGen | MinEnt | 6 | 0.737 | 0.741 | 0.004 | 0.013 | 0/6 |
| PolypGen | MMD | 6 | 0.735 | 0.736 | 0.001 | 0.005 | 0/6 |
| PolypGen | AdaBN | 6 | 0.672 | 0.672 | 0.000 | 0.000 | 0/6 |
| PolypGen | Source-only continuation | 6 | 0.736 | 0.741 | 0.005 | 0.019 | 0/6 |
| PolypGen | Control | 6 | 0.736 | 0.742 | 0.006 | 0.014 | 0/6 |
| PolypGen | SourceOnly | 6 | 0.739 | 0.743 | 0.004 | 0.006 | 0/6 |
| FAR | DACS | 12 | 0.701 | 0.709 | 0.008 | 0.020 | 0/12 |
| FAR | DACS without paste | 6 | 0.708 | 0.720 | 0.012 | 0.018 | 0/6 |
| FAR | DACS without confidence weight | 6 | 0.697 | 0.706 | 0.008 | 0.014 | 0/6 |
| FAR | MinEnt+MMD | 6 | 0.697 | 0.700 | 0.003 | 0.008 | 0/6 |
| FAR | FDA | 6 | 0.674 | 0.680 | 0.006 | 0.012 | 0/6 |
| FAR | MinEnt | 6 | 0.699 | 0.712 | 0.013 | 0.024 | 0/6 |
| FAR | MMD | 6 | 0.684 | 0.690 | 0.007 | 0.019 | 0/6 |
| FAR | AdaBN | 6 | 0.546 | 0.546 | 0.000 | 0.000 | 0/6 |
| FAR | Source-only continuation | 6 | 0.699 | 0.706 | 0.007 | 0.018 | 0/6 |
| FAR | Control | 6 | 0.691 | 0.700 | 0.009 | 0.027 | 0/6 |
| FAR | SourceOnly | 6 | 0.685 | 0.704 | 0.018 | 0.035 | 0/6 |

## 2. Selection across methods (not used for deployment)

Each pool holds every saved checkpoint of the listed methods on that target (all lambdas and base runs). **Main pool** = 13 methods (SourceOnly, 11 methods, the continued-training control) restricted to those run on the target. **Complete pool** = the main pool plus the source-only continuation and DACS ablations (no paste; no confidence weight on ClinicDB and FAR). Oracle = best candidate by target labels. Loss = Oracle Dice − picked Dice, 95% interval from the group bootstrap in analyze.py. Rank = Source-Risk's position among the validators scored for every candidate (1 = smallest loss). The loss interval resamples the Dice groups: ClinicDB: 20 videos; ETIS: 196 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow); ColonDB: 380 single images (no video ids, so adjacent frames count as independent and intervals may be too narrow); PolypGen: 6 centres; FAR: 186 patients with polyp images.

| Target | Pool | Methods | Candidates | Validators scored | Oracle Dice | Source-Risk pick | Source-Risk loss [95% CI] | Source-Risk rank | Best other validator | Worst validator |
|---|---|---:|---:|---|---|---|---|---:|---|---|
| ClinicDB | SourceOnly only | 1 | 216 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.810 (source_only) | source_only 0.802 | 0.009 [-0.005, 0.046] | 4/9 | mcc: source_only 0.805 (loss 0.006) | bnm: source_only 0.672 (loss 0.139) |
| ClinicDB | main pool | 13 | 582 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.822 (dacs) | source_only 0.802 | 0.020 [0.008, 0.055] | 1/9 | cmr_ei_gauss: mcc 0.800 (loss 0.023) | infomax: source_only 0.672 (loss 0.150) |
| ClinicDB | complete pool (+ later controls and ablations) | 16 | 672 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.823 (dacs_noweight) | source_only 0.802 | 0.022 [0.009, 0.068] | 1/9 | cmr_ei_gauss: mcc 0.800 (loss 0.024) | infomax: source_only 0.672 (loss 0.152) |
| ETIS | SourceOnly only | 1 | 216 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.611 (source_only) | source_only 0.564 | 0.047 [0.017, 0.079] | 2/9 | mcc: source_only 0.586 (loss 0.025) | cmr_ei_gauss: source_only 0.256 (loss 0.356) |
| ETIS | main pool | 8 | 432 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.701 (dacs) | source_only 0.564 | 0.137 [0.090, 0.187] | 3/9 | cmr_nhd_fg_gauss: dacs 0.692 (loss 0.009) | cmr_ei_gauss: source_only 0.256 (loss 0.445) |
| ETIS | complete pool (+ later controls and ablations) | 10 | 492 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.701 (dacs) | source_only 0.564 | 0.137 [0.091, 0.181] | 3/9 | cmr_nhd_fg_gauss: dacs 0.692 (loss 0.009) | cmr_ei_gauss: source_only 0.256 (loss 0.445) |
| ColonDB | SourceOnly only | 1 | 216 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.697 (source_only) | source_only 0.654 | 0.042 [0.022, 0.063] | 3/9 | mcc: source_only 0.666 (loss 0.031) | bnm: source_only 0.555 (loss 0.142) |
| ColonDB | main pool | 8 | 432 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.773 (dacs) | source_only 0.654 | 0.119 [0.090, 0.150] | 7/9 | infomax: dacs 0.739 (loss 0.034) | cmr_ei_gauss: minent 0.639 (loss 0.134) |
| ColonDB | complete pool (+ later controls and ablations) | 10 | 492 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.773 (dacs) | source_only 0.654 | 0.119 [0.090, 0.148] | 7/9 | infomax: dacs 0.739 (loss 0.034) | cmr_ei_gauss: minent 0.639 (loss 0.134) |
| PolypGen | SourceOnly only | 1 | 216 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.747 (source_only) | source_only 0.738 | 0.008 [0.002, 0.021] | 2/9 | mcc: source_only 0.743 (loss 0.004) | cmr_ei_fg_gauss: source_only 0.431 (loss 0.316) |
| PolypGen | main pool | 8 | 432 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.752 (continue) | source_only 0.738 | 0.014 [0.001, 0.042] | 1/9 | cmr_nhd_gauss: source_only 0.734 (loss 0.018) | cmr_ei_fg_gauss: source_only 0.431 (loss 0.322) |
| PolypGen | complete pool (+ later controls and ablations) | 10 | 492 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.752 (continue) | source_only 0.738 | 0.014 [0.001, 0.042] | 1/9 | cmr_nhd_gauss: source_only 0.734 (loss 0.018) | cmr_ei_fg_gauss: source_only 0.431 (loss 0.322) |
| FAR | SourceOnly only | 1 | 216 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.722 (source_only) | source_only 0.687 | 0.035 [0.016, 0.059] | 2/9 | entropy: source_only 0.722 (loss 0.000) | cmr_ei_fg_gauss: source_only 0.256 (loss 0.466) |
| FAR | main pool | 8 | 432 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.723 (minent) | source_only 0.687 | 0.036 [0.015, 0.068] | 3/9 | entropy: minent 0.700 (loss 0.023) | cmr_ei_fg_gauss: source_only 0.256 (loss 0.467) |
| FAR | complete pool (+ later controls and ablations) | 11 | 522 | 9/19 (missing: iwcv, dev, devn, snd, mixval, mixval_fg, cmr_nhd_ttd, cmr_ei_ttd, cmr_nhd_fg_ttd, cmr_ei_fg_ttd) | 0.731 (dacs_nopaste) | source_only 0.687 | 0.043 [0.029, 0.089] | 3/9 | entropy: minent 0.700 (loss 0.031) | cmr_ei_fg_gauss: source_only 0.256 (loss 0.475) |
