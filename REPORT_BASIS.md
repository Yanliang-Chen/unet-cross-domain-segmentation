# Report basis: does unsupervised domain adaptation help a U-Net segment polyps in new hospitals?

This file collects what the written report needs: the question, the setup, the results with their source tables, the limitations and the references. Numbers are copied from the tables in `results/benchmark/`; each section names its table, which is the authority if a number here ever disagrees.

**Storyline**
1. Does unsupervised domain adaptation (UDA) beat simply training longer? Mostly not. DACS does on three of five targets; AdaBN does on two but fails badly on two others (4.1).
2. What does it cost? Its cross-domain paste raises false positives on normal images (4.2).
3. Where does the gain come from? From polyps the source model misses, but not on every target (4.3).
4. When UDA falls short, is it the adaptation or the selection? It depends on the target (4.4).
5. Do the gains hold on further data? Not by the criteria used here (4.5).

---

## 0. Draft abstract

A U-Net trained on labelled colonoscopy images loses up to 0.32 Dice on images from other hospitals and devices. We ask whether UDA, using only unlabelled target images, makes the U-Net segment polyps better than simply training it longer, and, where it does not, why.

We train six source models on 3,327 labelled images and adapt them to five target domains. Six UDA methods are compared on all five targets, and five supplementary ones on ClinicDB only. Every deployed model is picked by a rule fixed in advance and compared, paired by source run, with a source-only continuation that never sees target data.

- **DACS helps, but not everywhere:** +0.025 Dice on ClinicDB, +0.057 on ETIS and +0.083 on ColonDB. On PolypGen and FAR there is not enough evidence of a gain. MinEnt, MMD, MinEnt+MMD and FDA help on no target, and AdaBN's gains on two targets come with large losses on two others.
- **The gain has a price:** the cross-domain paste in DACS adds 6–9 points of false positives on normal images of PolypGen and FAR. MinEnt shows the opposite profile: no Dice gain, but 9 points fewer false positives on FAR.
- **DACS mainly recovers polyps the source model misses,** but on FAR it does not, although FAR has about as many such images as ColonDB.
- **UDA falls short for different reasons:** on ETIS a good adapted model exists but is hard to select without labels; on PolypGen and FAR even the best adapted model adds little.
- **Neither further evaluation meets its criteria** (another hospital, and new patients of a known hospital).

*(Shorten to the report's word limit.)*

---

## 1. Introduction

### 1.1 Problem

Polyp segmentation models trained on one centre fail on other centres, devices and patient cohorts. Labelling every new site is expensive. UDA promises to use the new site's unlabelled images instead, but published gains are often measured against weak baselines, on the same images used for adaptation, and with model selection that quietly uses target labels.

### 1.2 Research question

> Can unsupervised domain adaptation, trained only with unlabelled target images, make a U-Net segment polyps reliably better in new domains than simply training it longer — and can the improved model be chosen without target labels?

The network is the U-Net of Ronneberger et al., base width 32, depth 4, 256×256 input, 7.85 M parameters. The adaptation methods act on the training loss or the pipeline. Discriminators and EMA teachers exist during training only and are not deployed.

### 1.3 Hypotheses and final status

| | Hypothesis | Status | Where |
|---|---|---|---|
| H1 | UDA can consistently improve segmentation performance across target domains compared with equally long source-only training (wording written after the results). | **Partly supported.** DACS does on ClinicDB, ETIS and ColonDB, not on PolypGen or FAR. MinEnt, MMD, MinEnt+MMD and FDA do on no target. | 4.1 |
| H2 | Segmentation-specific methods (MinEnt+MMD, DACS) add to the best single methods. | **Not supported.** DACS beats all three single methods on ColonDB only (1/5 targets); MinEnt+MMD beats both of its parts on none. | 4.1 |
| H3 | Gains hold on further data without more false positives on normal images. | **Not supported.** DACS λ=1 is slightly worse on Hanoi; on new FAR patients the Dice criterion is not met, although false positives do not rise. | 4.2, 4.5 |
| H4 (supporting) | Label-free selection: source validation is a reliable rule. | **Within a run, yes** (mean regret 0.000–0.027). **Across methods, no:** it always picks an unadapted SourceOnly model and loses 0.137 on ETIS and 0.119 on ColonDB. | 4.4 |

### 1.4 Contributions (suggested wording)

1. **A fair comparison.** UDA methods on a U-Net are measured against a target-free model trained equally long, on five targets. Most methods add nothing over that reference.
2. **An explanation of DACS.** Its gain comes mainly from recovering missed polyps; its cross-domain paste raises false positives on normal images.
3. **Two kinds of failure.** For polyp segmentation, the results separate targets where no trained model gains much (PolypGen, FAR) from failed selection (ETIS). Exploratory.

---

## 2. Related work (pointers)

- **Network.** U-Net [1].
- **UDA for segmentation:**
  - entropy-based: MinEnt and AdvEnt [6];
  - Fourier style transfer: FDA [7];
  - adversarial features: DANN [8];
  - kernel alignment: MMD/DAN [9];
  - normalisation statistics: AdaBN [10];
  - output-diversity losses: BNM [11], MCC [12];
  - teacher–student: Mean Teacher [13];
  - cross-domain mixing: DACS [5].
- **Label-free model selection:**
  - importance-weighted validation: IWCV [14], DEV [15];
  - neighbourhood density: SND [16];
  - mixed-sample probes: MixVal [17];
  - consistency ranking for biomedical segmentation: CMR [3].
- **Evaluating the complete UDA pipeline in medical imaging**, including selection and deployment, is argued for in [2]. Do not frame this project as a replication of that grid; it is a methods study that borrows the evaluation discipline.
- **Polyp datasets and reference U-Net numbers on unseen sets:** [4], [18]–[24].

---

## 3. Methods

### 3.1 Data

| Role | Dataset | Images | Setting |
|---|---|---|---|
| Source (labelled) | Kvasir-SEG [18] + PolypDB Simula centre, white light [24] | 800 + 2,527 train / 200 Kvasir-SEG validation | – |
| Target 1 | CVC-ClinicDB [19] | 185 unlabelled for adaptation / 427 labelled test, 20 video groups | inductive (adaptation and test images disjoint) |
| Target 2 | ETIS-LaribPolypDB [21] | 196 | transductive (same unlabelled images for adaptation and test) |
| Target 3 | CVC-ColonDB [20] | 380 | transductive |
| Target 4 | PolypGen C1–C6 [22] | 1,412 polyp + 125 empty-mask (polyp set, no polyp) + 1,755 normal (10 negative sequences) | transductive |
| Target 5 | FAR-POLYP-SEG [23] | 432 polyp + 7,749 normal, 444 duplicate-merged patients | transductive |
| Further evaluation 1 | PolypDB, Hanoi centre, white light [24] | 1,000, 256 patients | transductive |
| Further evaluation 2 | FAR split by patient | adaptation: 222 patients, 4,016 images; test: 222 patients (198 polyp images from 93 patients, 3,967 normal) | inductive by patient |

- Target masks are never used for training or checkpoint selection.
- ETIS and ColonDB have no video ids.
- **Duplicates.** 31 PolypDB Simula images were dropped because they nearly duplicate a Kvasir-SEG image (28) or another PolypDB image (3); see `results/manifests/source_v2_exclusions.csv`. None nearly duplicates an evaluation image of any target.
- PolypDB has no patient ids for these images. Images of the same patient could therefore be in both source training and source validation.

### 3.2 Source models

- Two augmentation settings × three seeds (42/43/44): 6 source runs.
  - A0: flips.
  - A1: flips plus mild brightness, contrast and RGB gain.
- 36 epochs, batch size 8, AdamW, learning rate 3e-4 falling to zero on a cosine schedule, BCE+Dice loss.
- **SourceOnly** = the epoch with the highest source-validation Dice, between epochs 30 and 35 in every run. These six models reach 0.889–0.900 source-validation Dice (mean 0.894).
- The same models score 0.577 (ETIS) to 0.797 (ClinicDB) on the five targets, so a clear domain gap remains.

### 3.3 Adaptation training

- Every method starts from the SourceOnly model of the same run and trains for 2,000 steps.
- Batches hold 8 source and 8 target images; the learning rate is 1e-4, constant. The source BCE+Dice loss is kept.
- The target loss has weight λ=0.5 for every method. There was no λ search. DACS was also run at λ=1, a setting fixed before training.
- A checkpoint is saved every 400 steps for every method, control and target.
- A **trajectory** = method × source run × λ.
- The results in this report use **324 trained trajectories** of 2,000 steps: 234 with an adaptation method, 54 DACS ablations and 36 controls. Of these, 288 belong to the five targets (the 6 source-only continuation runs are shared by all targets) and 36 to the two further tests, PolypDB Hanoi and FAR new patients. The 6 source models and AdaBN, which has no gradient training, are not counted.

| Group | Methods |
|---|---|
| Main reference | **Source-only continuation**: same source batches and steps, no target data at all |
| Second control | **Continued-training control**: same start, steps and joint source+target forward pass (target images enter BatchNorm), no target loss (λ=0) |
| Normalisation | AdaBN |
| Output level | MinEnt (pixel entropy), AdvEnt (adversarial entropy maps), pixel BNM, pixel MCC |
| Feature level | DANN (bottleneck gradient reversal), MMD (bottleneck multi-kernel) |
| Input level | FDA (low-frequency amplitude swap) |
| Teacher | Mean Teacher (EMA 0.99, teacher deployed) |
| Segmentation-specific (this project) | **MinEnt+MMD**: pixel entropy + bottleneck MMD. **DACS**: source polyp pixels pasted onto target images; source labels in the pasted region; EMA-teacher (0.99) hard pseudo-labels elsewhere, weighted by the share of confident teacher pixels (>0.968); colour jitter 0.2; student deployed |
| DACS ablations | **Without paste**: hard teacher pseudo-labels on jittered target images only. **Without confidence weight**: weight fixed at 1 |

AdvEnt, DANN, BNM, MCC and Mean Teacher were run on ClinicDB only; the other methods on all five targets. MinEnt and MMD were at first run on ClinicDB only, as the protocol states. They were extended to the other four targets after the main results were known, with unchanged settings, so that H2 could be tested on all targets. DACS without confidence weight was run on ClinicDB and FAR. Implementation: `benchmark/uda.py`.

### 3.4 Deployment rule (fixed in advance)

- Each trajectory deploys the checkpoint with the best source-validation Dice (**Source-Risk**).
- Each deployed model is paired with the same source run's source-only continuation, control and SourceOnly model.

### 3.5 Metrics

All metrics are computed at native resolution: probabilities are upsampled bilinearly, predictions use > 0.5, and masks use > 127.

- **Primary:** mean per-image Dice on images with a non-empty mask.
- **Secondary:**
  - group-mean Dice and IoU;
  - small-polyp Dice (0 < GT area < 2% of the image);
  - normal-image false-positive rate (FPR): share of normal images with any predicted pixel, and with ≥ 0.1% of the image;
  - empty-mask FPR on PolypGen's 125 empty-mask images, reported separately;
  - image-level AUROC.

### 3.6 Statistics

- **Levels** (deployed Dice, small-polyp Dice, FPR) are per-image means over the test images, averaged over the 6 source runs.
- **Paired differences** compare a method with a reference trained from the same source run. The difference is averaged within each group; the 95% interval comes from 2,000 bootstrap draws over source runs and groups jointly (seed 20261101).
- Only groups that have images in an endpoint's image set enter that endpoint's bootstrap:

| Target | Dice | Small-polyp Dice | Normal FPR | Empty-mask FPR |
|---|---|---|---|---|
| ClinicDB | 20 videos | 9 videos | – | – |
| ETIS | 196 single images | 100 single images | – | – |
| ColonDB | 380 single images | 97 single images | – | – |
| PolypGen | 6 centres | 6 centres | 10 negative sequences | 6 centres |
| FAR | 186 patients with polyp images | 93 | 444 patients | – |
| PolypDB Hanoi | 256 patients | 110 | – | – |
| FAR new patients | 93 held-out patients with polyp images | 47 | 222 held-out patients | – |

- ETIS and ColonDB intervals treat adjacent frames as independent and may be too narrow.
- ClinicDB small-polyp Dice (9 videos) and PolypGen (6 centres) intervals are coarse.
- Because levels are image means and differences are group means, a difference can deviate from the gap between two levels.
- Intervals are not corrected for the number of comparisons.

### 3.7 Decision rules

- **Protocol.** `protocol.yaml` and `benchmark_protocol.yaml` were committed before training (51c2d62).
- **Primary question.** Does a method beat source-only continuation, with the 95% Dice interval above zero?
- **Trade-off.** A normal-FPR rise of more than 5 points is reported as a trade-off, not a success.
- **H2.** A combined method adds to its single methods on a target if its Dice interval is above zero against each of them. H2 counts as supported if this holds on at least 3 of 5 targets. This rule was fixed before the additional MinEnt and MMD runs, but after the main results.
- **Wording.** An interval that includes zero means "not enough evidence", never "no difference".
- **No unseen data.** No target is an untouched test set, including Hanoi and the FAR patient split.

---

## 4. Results

### 4.1 Does UDA beat training longer?

Mean of 6 source runs, λ=0.5. Normal FPR is in brackets. Source: `results/benchmark/<target>/paired.md`; figure `figures/gains.png` (main methods only).

| Method | ClinicDB | ETIS | ColonDB | PolypGen | FAR |
|---|---:|---:|---:|---:|---:|
| DACS | 0.808 | 0.644 | 0.737 | 0.741 (16%) | 0.699 (47%) |
| DACS without paste | 0.787 | 0.616 | 0.681 | 0.744 (9%) | 0.708 (37%) |
| MinEnt+MMD | 0.785 | 0.603 | 0.665 | 0.737 (12%) | 0.697 (46%) |
| MinEnt | 0.792 | 0.598 | 0.655 | 0.737 (8%) | 0.699 (36%) |
| MMD | 0.778 | 0.607 | 0.674 | 0.735 (15%) | 0.684 (54%) |
| FDA | 0.784 | 0.607 | 0.616 | 0.733 (24%) | 0.674 (54%) |
| AdaBN | 0.808 | 0.575 | 0.704 | 0.672 (53%) | 0.546 (86%) |
| Continued-training control | 0.794 | 0.606 | 0.685 | 0.736 (16%) | 0.691 (49%) |
| Source-only continuation | 0.788 | 0.588 | 0.654 | 0.736 (13%) | 0.699 (46%) |
| SourceOnly | 0.797 | 0.577 | 0.659 | 0.739 (15%) | 0.685 (47%) |

**Method − source-only continuation** (primary question; Dice [95% CI]; source: `results/benchmark/controls.md`):

| Target | DACS | DACS without paste | MinEnt+MMD | FDA | AdaBN | MinEnt | MMD |
|---|---|---|---|---|---|---|---|
| ClinicDB | **+0.025** [+0.003, +0.059] | −0.005 [−0.038, +0.021] | −0.004 [−0.027, +0.019] | −0.003 [−0.033, +0.029] | **+0.028** [+0.003, +0.060] | +0.004 [−0.015, +0.023] | −0.007 [−0.032, +0.021] |
| ETIS | **+0.057** [+0.031, +0.083] | **+0.028** [+0.007, +0.049] | +0.015 [−0.014, +0.044] | +0.019 [−0.012, +0.052] | −0.013 [−0.059, +0.029] | +0.010 [−0.011, +0.031] | +0.019 [−0.012, +0.052] |
| ColonDB | **+0.083** [+0.056, +0.112] | **+0.026** [+0.005, +0.049] | +0.011 [−0.011, +0.035] | **−0.038** [−0.060, −0.018] | **+0.050** [+0.025, +0.078] | +0.001 [−0.016, +0.020] | +0.019 [−0.000, +0.040] |
| PolypGen | +0.006 [−0.005, +0.015] | **+0.009** [+0.001, +0.018] | +0.000 [−0.008, +0.007] | −0.001 [−0.015, +0.014] | **−0.062** [−0.087, −0.038] | +0.002 [−0.008, +0.012] | −0.000 [−0.009, +0.007] |
| FAR | −0.000 [−0.014, +0.013] | +0.008 [−0.011, +0.026] | −0.006 [−0.026, +0.013] | −0.023 [−0.051, +0.006] | **−0.156** [−0.192, −0.123] | −0.001 [−0.015, +0.012] | −0.019 [−0.043, +0.003] |

Bold = interval excludes zero.

- **DACS** is above zero on 3/5 targets, and is the best method on ETIS and ColonDB.
- **DACS without paste** is also above zero on 3/5, but on a different set (ETIS, ColonDB, PolypGen) and with smaller gains.
- **MinEnt, MMD, MinEnt+MMD and FDA** are above zero on 0/5. FDA is worse on ColonDB.
- **AdaBN** helps on ClinicDB and ColonDB and fails badly on the two targets with many normal images.
- **ClinicDB-only methods:** none of the five is above zero; their differences lie between −0.008 and +0.005.
- **DACS λ=1** gives the same pattern: ClinicDB +0.029 [+0.001, +0.074], ETIS +0.090 [+0.059, +0.127], ColonDB +0.098 [+0.067, +0.131], PolypGen +0.007 [−0.004, +0.017], FAR +0.007 [−0.008, +0.023].

**Against SourceOnly**, DACS is above zero on two targets: ETIS +0.067 [+0.034, +0.104] and ColonDB +0.077 [+0.053, +0.101]. On ClinicDB it is +0.019 [−0.003, +0.047].

**What the references show** (figure `figures/controls.png`):

| Target | Source-only continuation − SourceOnly (more source training) | Control − source-only continuation (target images in BatchNorm) |
|---|---|---|
| ClinicDB | −0.006 [−0.028, +0.016] | +0.005 [−0.015, +0.029] |
| ETIS | +0.011 [−0.009, +0.033] | +0.018 [−0.002, +0.036] |
| ColonDB | −0.005 [−0.020, +0.009] | **+0.031** [+0.011, +0.053] |
| PolypGen | −0.004 [−0.016, +0.008]; FPR −1.4 | +0.001 [−0.009, +0.013]; FPR +2.8 [−4.5, +10.3] |
| FAR | **+0.019** [+0.001, +0.040]; FPR −1.5 | −0.012 [−0.025, +0.002]; FPR +3.3 [+0.0, +5.7] |

- More source training helps only on FAR.
- Target images in BatchNorm, with no target loss, help on ColonDB. So part of every joint-forward method's gain there needs no adaptation loss: DACS beats this control by +0.052 [+0.034, +0.071], less than its +0.083 over source-only continuation.
- Against the control, DACS is above zero on ETIS (+0.039 [+0.014, +0.071]) and ColonDB only.

**H2, combined against single methods** (`h2.md`): not supported for either method.

| DACS − | ClinicDB | ETIS | ColonDB | PolypGen | FAR |
|---|---|---|---|---|---|
| MinEnt | +0.021 [−0.004, +0.050] | **+0.047** [+0.013, +0.084] | **+0.082** [+0.056, +0.111] | +0.004 [−0.003, +0.010] | +0.001 [−0.014, +0.014] |
| MMD | **+0.032** [+0.006, +0.069] | +0.038 [−0.004, +0.080] | **+0.063** [+0.037, +0.088] | +0.006 [−0.002, +0.014] | +0.019 [−0.003, +0.040] |
| FDA | +0.027 [−0.004, +0.067] | **+0.037** [+0.004, +0.071] | **+0.121** [+0.091, +0.154] | +0.007 [−0.008, +0.020] | +0.023 [−0.002, +0.048] |

- **DACS** beats all three single methods on ColonDB only, 1/5 targets where 3 were needed. Every mean difference is positive, so it is never behind, but the evidence is clear on one target.
- **MinEnt+MMD** beats both of its parts on no target. Its only interval above zero is over MMD on FAR (+0.013 [+0.004, +0.026]). Combining the two adds nothing visible.

### 4.2 What does it cost? False positives and the paste

Sources: `results/benchmark/controls.md`, `ablations.md`; figures `figures/dice_fpr.png`, `figures/ablation.png`.

**Normal-image FPR, method − source-only continuation (points):**

| Target | DACS | DACS λ=1 | DACS without paste | MinEnt+MMD | FDA | AdaBN | MinEnt | MMD |
|---|---|---|---|---|---|---|---|---|
| PolypGen | +3.1 [−1.1, +7.6] | **+5.9** [+2.7, +10.7] | −3.2 [−7.5, +2.2] | −0.8 [−6.6, +5.0] | **+10.2** [+0.7, +21.3] | **+41.4** [+31.7, +50.3] | −4.9 [−9.5, +1.0] | +2.0 [−4.5, +8.7] |
| FAR | +1.3 [−4.8, +7.6] | −0.3 [−5.7, +5.5] | −8.0 [−15.2, +0.4] | +0.2 [−3.7, +4.3] | **+8.4** [+3.2, +13.1] | **+40.1** [+37.0, +43.1] | **−9.3** [−13.8, −5.0] | **+8.9** [+5.2, +12.6] |

- **MinEnt is the only method that clearly lowers FPR:** on FAR by 9.3 points, with no visible change in Dice (−0.001 [−0.015, +0.012]). On PolypGen the interval includes zero. DACS without paste points the same way on FAR.
- **MMD raises FPR on FAR** by about as much, without a Dice gain. MinEnt+MMD ends up in between, at no change.
- DACS λ=1 raises FPR on PolypGen by more than 5 points without a Dice gain.
- On FAR, the method with the lowest mean FPR (MinEnt) still marks something on 36% of normal images, averaged over six runs.

**Small-polyp Dice, method − source-only continuation:**
- above zero only for DACS on ETIS (+0.034 [+0.005, +0.067]; λ=1 +0.063 [+0.022, +0.106]);
- below zero for FDA on ColonDB (−0.058 [−0.111, −0.003]) and for AdaBN on ETIS, PolypGen and FAR.

**The effect of the cross-domain paste**, DACS − DACS without paste, λ=0.5:

| Target | Dice | Small-polyp Dice | Normal FPR (points) |
|---|---|---|---|
| ClinicDB | +0.030 [−0.001, +0.073] | −0.000 [−0.055, +0.074] | – |
| ETIS | +0.028 [−0.001, +0.060] | +0.014 [−0.012, +0.045] | – |
| ColonDB | **+0.056** [+0.034, +0.080] | −0.000 [−0.037, +0.041] | – |
| PolypGen | −0.003 [−0.012, +0.004] | **−0.019** [−0.041, −0.001] | **+6.2** [+4.2, +8.5] |
| FAR | −0.008 [−0.026, +0.006] | −0.025 [−0.057, +0.008] | **+9.4** [+3.2, +16.0] |

- The cross-domain paste raises Dice on ColonDB; on ClinicDB and ETIS the intervals just include zero.
- It raises normal FPR on both targets that have normal images.
- The confidence weight barely matters: ClinicDB Dice +0.003 [−0.003, +0.010], FAR Dice +0.001 [−0.007, +0.008], FAR FPR −2.9 [−5.9, +0.2].
- Removing small predicted regions afterwards does not solve this: with a cutoff of 0.1% of the image, normal FPR falls by only 2.5–4.2 points on PolypGen, below the 5 points required (`postprocessing.md`).

### 4.3 Where does the gain come from? (exploratory)

Source: `results/benchmark/exploratory.md`, section 3. Designed after the main results were known; descriptive.

Images are grouped by how well SourceOnly handles them. For each source run, difficulty is the mean SourceOnly Dice of the **other five** runs, so a run does not define its own groups. Δ is DACS λ=0.5 − source-only continuation, as an image mean; overall values can therefore differ slightly from 4.1.

| Target | SourceOnly Dice | Share of hard images (Dice < 0.5) | Δ Dice, hard | Δ Dice, middle (0.5–0.9) | Δ Dice, easy (≥ 0.9) | Overall Δ |
|---|---:|---:|---|---|---|---:|
| ColonDB | 0.659 | 26% | **+0.283** [+0.204, +0.361] | **+0.032** [+0.004, +0.061] | −0.011 [−0.026, +0.002] | +0.083 |
| ETIS | 0.577 | 36% | **+0.143** [+0.085, +0.211] | +0.023 [−0.025, +0.067] | −0.007 [−0.024, +0.010] | +0.057 |
| ClinicDB | 0.797 | 12% | **+0.092** [+0.024, +0.158] | +0.023 [−0.000, +0.053] | +0.001 [−0.009, +0.014] | +0.020 |
| PolypGen | 0.739 | 19% | +0.025 [−0.000, +0.063] | −0.000 [−0.021, +0.014] | +0.001 [−0.006, +0.006] | +0.005 |
| FAR | 0.685 | 24% | +0.008 [−0.028, +0.041] | −0.003 [−0.020, +0.014] | −0.004 [−0.016, +0.006] | −0.001 |
| Hanoi | 0.884 | 5% | +0.047 [−0.003, +0.105] | −0.007 [−0.020, +0.004] | **−0.004** [−0.008, −0.001] | −0.002 |

- **DACS mainly recovers polyps that SourceOnly misses.** On ETIS and ColonDB, about 90% of the overall gain comes from hard images, through higher recall (+0.18 and +0.29).
- **Hanoi has little room to improve:** only 5% of its images are hard, and the easy 73% get slightly worse.
- **FAR and PolypGen have hard images, but DACS does not recover them.** FAR has almost the same share as ColonDB (24% and 26%), yet gains +0.008 there against +0.283. With the same mix of difficulty on every target, the gains would still differ: ColonDB +0.064, ETIS +0.034, PolypGen +0.005, FAR −0.001.
- DACS λ=1 shows the same pattern. Its gain on PolypGen's hard images is above zero but small (+0.042 [+0.017, +0.086]).
- **The cause is not tested.** One candidate: FAR and PolypGen are the only two targets whose unlabelled adaptation images include many normal ones (95% and 53%). With random sampling, a FAR batch of 8 target images holds on average 0.4 polyp images, against 8 on ETIS and ColonDB. On PolypGen it holds about 3.4, so scarcity alone explains less there. Hospital, device and polyp type differ as well, so these data cannot separate the explanations. Testing it would need adaptation runs on FAR with a controlled share of normal images.

Example images chosen by a fixed rule, including failures: `figures/qualitative_<target>.png`. They illustrate behaviour and are not evidence.

### 4.4 Adaptation or selection: why does UDA fall short? (exploratory)

Sources: `results/benchmark/gaps.md`, `selection.md`. Designed after the main results were known; it changes no verdict.

For each source run and target:
- **Potential** = oracle UDA − baseline. The oracle is the UDA checkpoint with the best target Dice, so it needs labels.
- **Selection gap** = oracle UDA − selected UDA. Selected is the UDA checkpoint with the best source-validation Dice, across all methods.
- **Deployment gain** = selected UDA − baseline = potential − selection gap.

The baseline is source-only continuation. The pool holds adaptation methods only (31 candidates per run on every target, from the six main methods). The five supplementary methods, SourceOnly, the controls and the DACS ablations are left out, so that the oracle measures adaptation and nothing else.

| Target | Potential [95% CI] | Selection gap | Deployment gain [95% CI] | Potential if the baseline also gets an oracle [95% CI] |
|---|---|---:|---|---|
| ClinicDB | **+0.030** [+0.010, +0.054] | 0.009 | **+0.021** [+0.004, +0.044] | **+0.019** [+0.005, +0.035] |
| ETIS | **+0.105** [+0.068, +0.146] | 0.080 | +0.025 [−0.010, +0.062] | **+0.091** [+0.059, +0.126] |
| ColonDB | **+0.105** [+0.075, +0.133] | 0.018 | **+0.087** [+0.045, +0.124] | **+0.092** [+0.064, +0.119] |
| PolypGen | **+0.010** [+0.001, +0.019] | 0.009 | +0.001 [−0.009, +0.009] | +0.006 [−0.002, +0.012] |
| FAR | **+0.015** [+0.002, +0.029] | 0.013 | +0.002 [−0.008, +0.013] | +0.009 [−0.001, +0.019] |

- **PolypGen and FAR: little to select.** Even with target labels, the best UDA checkpoint is hardly better than the best continuation checkpoint. Better selection could not turn these into clear gains with the methods and settings tested here.
- **ETIS: selection matters.** A strong model exists, and Source-Risk loses about three quarters of its potential, so the deployment gain is no longer clear.
- **More candidates can hurt.** Before MinEnt and MMD were added to the ETIS pool, the selection gap was 0.056 and the deployment gain was +0.050 and clearly above zero. The oracle did not change (always DACS), but in 3 of 6 runs Source-Risk switched from DACS to the weaker MinEnt.
- **ColonDB: both steps work,** as long as only UDA models compete.
- **ClinicDB:** the potential is small, and selection loses about a third of it. With the five supplementary methods among the candidates, the gap would be 0.015 and the deployment gain +0.015 [−0.002, +0.038]. The pool was limited to the six main methods after the results were known, so that all targets have the same candidates.
- **The pool decides the answer.** Adding SourceOnly to the pool raises the selection gap from 0.080 to 0.112 on ETIS and from 0.018 to 0.064 on ColonDB, because Source-Risk then often prefers the unadapted model.
- **Against SourceOnly,** the picture is the same except on FAR, where the potential is +0.029 [+0.012, +0.049]. Longer source training explains part of that (4.1).

**H4, the selection rule itself** (`selection.md`):
- **Within one training run, Source-Risk is safe:** the mean loss against the best saved checkpoint is at most 0.027 for every method and target. With five checkpoints per run, this loss is small by construction.
- **Across methods it is not:** with every candidate in one pool it always picks an unadapted SourceOnly model and loses 0.137 on ETIS and 0.119 on ColonDB. None of the nine label-free validators scored is reliable on all targets.

**Cautions.** An oracle over many candidates is optimistic, and the intervals do not include this. The last column gives the baseline an oracle too, but from only 5 candidates. With 5 candidates on both sides (DACS λ=0.5), the result holds: ETIS +0.063 [+0.034, +0.095] and ColonDB +0.080 [+0.055, +0.105], against +0.003 [−0.005, +0.008] on PolypGen and +0.001 [−0.010, +0.013] on FAR. A selection gap can never be negative, so its size matters, not whether its interval excludes zero.

**Relation to Xiong et al. [2].** For medical image *classification*, they find that a capable adapted model usually exists and that selecting it is the main obstacle; they name segmentation as future work. ETIS fits that picture. PolypGen and FAR do not: there even the best adapted model adds little. The comparison is loose, because the task, the methods, the source-only reference and the number of candidates all differ.

### 4.5 Do the gains hold on further data?

Neither set is an untouched test set, so these are not unseen tests.

**Another hospital: PolypDB Hanoi** (`holdout_polypdb.md`; 1,000 images, 256 patients; criterion: DACS λ=1 − SourceOnly above zero).

| Model | Mean Dice (6 runs) | Small-polyp Dice |
|---|---:|---:|
| SourceOnly | 0.884 | 0.772 |
| Source-only continuation | 0.881 | 0.770 |
| DACS λ=1 | 0.876 | 0.756 |
| DACS without paste | 0.886 | 0.780 |

- **Primary test not met:** DACS λ=1 − SourceOnly −0.010 [−0.020, −0.000], better in 1/6 runs; small polyps −0.025 [−0.050, −0.002].
- DACS λ=1 − source-only continuation: −0.007 [−0.015, −0.000].
- DACS without paste: +0.002 [−0.003, +0.008] over SourceOnly, +0.004 [+0.001, +0.008] over source-only continuation.
- SourceOnly is almost as good here as on source validation (0.894), so there is little gap to close. PolypDB's Simula centre is now part of the source data; Hanoi is another hospital, but it comes from the same collection.

**New patients at a known hospital: FAR** (`new_patients_far.md`). Adaptation sees unlabelled images of half of the patients; the other half is the test. Criteria: lower bound of ΔDice > 0, **and** upper bound of the normal-FPR increase ≤ +5 points.

| Model (vs source-only continuation) | Δ Dice [95% CI] | Δ normal FPR, points [95% CI] | Result |
|---|---|---|---|
| DACS λ=1 | +0.012 [−0.009, +0.034] | −1.6 [−5.4, +2.8] | Dice not met, FPR met |
| DACS without paste | +0.016 [−0.004, +0.038] | **−5.7** [−10.0, −1.5] | Dice not met, FPR met |

- **Over SourceOnly** both are better: DACS λ=1 +0.027 [+0.004, +0.053]; DACS without paste +0.030 [+0.007, +0.056] with FPR −7.0 [−12.9, −1.3]. Source-only continuation alone gives +0.014 [−0.008, +0.039] of this.
- Same hospital and device as the adaptation patients, so this tests new patients, not a new centre. Dice rests on 93 patients.

---

## 5. Discussion points

1. **UDA is not a general upgrade.** Against a model trained equally long, only DACS gives clear gains among the main methods. AdaBN's gains on two targets come with large losses on two others.
2. **The reference matters.** On FAR, half or more of the gain over SourceOnly comes from training longer. On ColonDB, part of it comes from target images in BatchNorm alone.
3. **DACS recovers missed polyps, at a price.** Its paste adds Dice on ColonDB and false positives on PolypGen and FAR. For screening with mostly normal frames, DACS without paste or MinEnt is the more cautious choice; MinEnt lowers false positives on FAR but was not tested on new patients.
4. **A weak source model is not enough to predict a gain.** FAR has about as many hard images as ColonDB, but DACS does not recover them. Whether FAR's many normal images are the reason remains open.
5. **UDA fails for different reasons.** Better selection would help mainly on ETIS, where offering more methods to choose from even made the deployed model worse. On PolypGen and FAR even the oracle adds little, so selection is not the main obstacle there. Whether better adaptation could do more is open. This differs from the classification results of [2], where selection was the main obstacle.

---

## 6. Limitations

- **No unseen test data:** no target is an untouched final test set.
- **Few independent runs:** 6 source runs.
- **Exploratory analyses:** the difficulty and gap analyses (4.3, 4.4) were designed after the results were known.
- **Many comparisons:** intervals are not corrected for multiple testing. Those that only just exclude zero (DACS on ClinicDB, DACS without paste on PolypGen and Hanoi) are weak evidence.
- **No upper bound:** the report gives no bound on what adaptation could reach, so small gains on PolypGen and FAR may reflect the methods, the data or the network.
- **Transductive targets:** ETIS, ColonDB, PolypGen, FAR and Hanoi use the same images for adaptation and test.
- **Missing ids:** ETIS and ColonDB intervals may be too narrow, and these are the two targets with the largest DACS gains. PolypGen rests on 6 centres. Same-patient overlap between source training and validation cannot be excluded.
- **One λ:** methods were not tuned, so a method that fails here might work at another setting.
- **Five methods on ClinicDB only.** MinEnt and MMD were extended to all targets after the main results were known, which departs from the protocol.
- **False positives remain high:** 36–54% on FAR for every method except AdaBN (86%).
- **Colonoscopy only:** domains are hospitals, devices and cohorts, not other modalities.
- **One architecture:** the results are for this U-Net and may not carry over to other networks.
- **Reproducibility:** manifests, hashes, deployed-model lists and per-image results are in git. A full rerun on a new machine has not been done. `python -m benchmark.manifest verify` reproduces one paired gain (+0.019) from tracked files only.

---

## 7. Conclusion (draft)

On a U-Net with a well-trained source model, UDA is not a reliable improvement over simply training longer. DACS gives clear gains on ETIS and ColonDB and a small one on ClinicDB, mainly by recovering missed polyps, but no gain can be shown on PolypGen, FAR, new FAR patients or PolypDB Hanoi. Its cross-domain paste raises false positives on normal images. Where UDA falls short, the cause differs: on ETIS a good model exists but is hard to select without labels, while on PolypGen and FAR even the best adapted model adds little.

---

## References

**Network and evaluation**
1. Ronneberger O., Fischer P., Brox T. U-Net: Convolutional Networks for Biomedical Image Segmentation. MICCAI, 2015. https://arxiv.org/abs/1505.04597
2. Xiong Y., Gallée L., Wolf D. S., Hillenhagen H., Götz M. How Far from Clinical Deployment? Evaluating the Complete Unsupervised Domain Adaptation Pipeline in Medical Imaging. arXiv:2608.12035, 2026.
3. Talks J., Marchesini K., Lumetti L., Bolelli F., Kreshuk A. Unsupervised Source-Free Ranking of Biomedical Segmentation Models Under Distribution Shift. arXiv:2503.00450, 2025.
4. Fan D.-P. et al. PraNet: Parallel Reverse Attention Network for Polyp Segmentation. MICCAI, 2020.

**Adaptation methods**

5. Tranheden W., Olsson V., Pinto J., Svensson L. DACS: Domain Adaptation via Cross-domain Mixed Sampling. WACV, 2021.
6. Vu T.-H., Jain H., Bucher M., Cord M., Pérez P. ADVENT: Adversarial Entropy Minimization for Domain Adaptation in Semantic Segmentation. CVPR, 2019.
7. Yang Y., Soatto S. FDA: Fourier Domain Adaptation for Semantic Segmentation. CVPR, 2020.
8. Ganin Y. et al. Domain-Adversarial Training of Neural Networks. JMLR, 2016.
9. Long M., Cao Y., Wang J., Jordan M. Learning Transferable Features with Deep Adaptation Networks. ICML, 2015.
10. Li Y., Wang N., Shi J., Hou X., Liu J. Adaptive Batch Normalization for Practical Domain Adaptation. Pattern Recognition, 2018.
11. Cui S. et al. Towards Discriminability and Diversity: Batch Nuclear-norm Maximization under Label Insufficient Situations. CVPR, 2020.
12. Jin Y., Wang X., Long M., Wang J. Minimum Class Confusion for Versatile Domain Adaptation. ECCV, 2020.
13. Tarvainen A., Valpola H. Mean teachers are better role models. NeurIPS, 2017.

**Label-free validators**

14. Sugiyama M., Krauledat M., Müller K.-R. Covariate Shift Adaptation by Importance Weighted Cross Validation. JMLR, 2007.
15. You K., Wang X., Long M., Jordan M. Towards Accurate Model Selection in Deep Unsupervised Domain Adaptation. ICML, 2019.
16. Saito K. et al. Tune it the Right Way: Unsupervised Validation of Domain Adaptation via Soft Neighborhood Density. ICCV, 2021.
17. Hu D. et al. Mixed Samples as Probes for Unsupervised Model Selection in Domain Adaptation. NeurIPS, 2023.

**Data**

18. Jha D. et al. Kvasir-SEG: A Segmented Polyp Dataset. MMM, 2020.
19. Bernal J. et al. WM-DOVA maps for accurate polyp highlighting in colonoscopy. Computerized Medical Imaging and Graphics, 2015. (CVC-ClinicDB)
20. Bernal J., Sánchez J., Vilariño F. Towards automatic polyp detection with a polyp appearance model. Pattern Recognition, 2012. (CVC-ColonDB)
21. Silva J. et al. Toward embedded detection of polyps in WCE images for early diagnosis of colorectal cancer. IJCARS, 2014. (ETIS-LaribPolypDB)
22. Ali S. et al. A multi-centre polyp detection and segmentation dataset for generalisability assessment. Scientific Data, 2023. (PolypGen)
23. FAR-POLYP-SEG: A Prospective Single-Center Colonoscopy Dataset for Colorectal Polyp Segmentation with Patient-Level Metadata and Baseline Cross-Dataset Evaluation. 2026. https://doi.org/10.1007/s10278-026-02268-5
24. Jha D. et al. PolypDB: A Curated Multi-Center Dataset for Development of AI Algorithms in Colonoscopy. 2024. https://osf.io/pr7ms/
