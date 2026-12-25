# Qualitative examples

Rule-selected images (benchmark/qualitative.py docstring), chosen with the shown models: base run a0_seed42, Source-Risk pick, λ 0.5. Blue = prediction, white contour = ground truth; titles give that model's native Dice (FP/clean on normal images).

## ClinicDB

| Row | Image | GT fraction | Mean Dice SourceOnly / DACS (all picks) |
|---|---|---:|---|
| gain | 79.png | 1.84% | 0.29 / 0.48 |
| typical | 205.png | 2.74% | 0.00 / 0.00 |
| failure | 155.png | 1.52% | 0.18 / 0.20 |
| small | 374.png | 1.17% | 0.86 / 0.85 |

## ETIS

| Row | Image | GT fraction | Mean Dice SourceOnly / DACS (all picks) |
|---|---|---:|---|
| gain | 151.png | 1.01% | 0.00 / 0.76 |
| typical | 184.png | 2.28% | 0.13 / 0.43 |
| failure | 139.png | 1.38% | 0.94 / 0.85 |
| small | 12.png | 0.88% | 0.40 / 0.42 |

## ColonDB

| Row | Image | GT fraction | Mean Dice SourceOnly / DACS (all picks) |
|---|---|---:|---|
| gain | 127.png | 11.79% | 0.01 / 0.91 |
| typical | 359.png | 0.41% | 0.00 / 0.00 |
| failure | 215.png | 3.29% | 0.90 / 0.46 |
| small | 370.png | 0.79% | 0.76 / 0.78 |

## PolypGen

| Row | Image | GT fraction | Mean Dice SourceOnly / DACS (all picks) |
|---|---|---:|---|
| gain | EndoCV2021_001149.jpg | 3.42% | 0.15 / 0.55 |
| typical | EndoCV2021_001101.jpg | 14.88% | 0.98 / 0.98 |
| failure | C3_EndoCV2021_00135.jpg | 3.82% | 0.37 / 0.40 |
| small | EndoCV2021_001041.jpg | 1.11% | 0.63 / 0.74 |
| normal ok | seq14_neg_00114.jpg | 0.00% | – |
| normal fp | seq14_neg_00131.jpg | 0.00% | – |

## FAR

| Row | Image | GT fraction | Mean Dice SourceOnly / DACS (all picks) |
|---|---|---:|---|
| gain | 1402-02-1713482113-4635.jpg | 2.07% | 0.37 / 0.70 |
| typical | 1403-04-1014373628-6495.jpg | 1.60% | 0.79 / 0.89 |
| failure | 1403-03-271619813-6449.jpg | 6.00% | 0.78 / 0.23 |
| small | 1403-03-271373417-6440.jpg | 1.66% | 0.54 / 0.52 |
| normal ok | 1402-09-051164910-5529.jpg | 0.00% | – |
| normal fp | 1402-09-05115248-5529.jpg | 0.00% | – |
