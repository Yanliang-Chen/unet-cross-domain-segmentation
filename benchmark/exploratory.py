"""Exploratory analyses, designed after the main results were known. They change no verdict.

Usage:
  python -m benchmark.exploratory
Writes results/benchmark/exploratory.md:
  1. relative normal-FPR reduction of small-component removal (needs postprocess.py caches)
  2. cost of the same rule for small-polyp Dice (needs postprocess.py caches)
  3. where DACS gains over source-only continuation, by image difficulty
Difficulty of an image for source run r = mean SourceOnly Dice of the other five runs, so the run that
is compared never defines its own bins (no regression to the mean from that run's noise).
"""
import numpy as np

from benchmark.analyze import load_pools
from benchmark.compare import LABELS, NAMES, TARGETS, Target
from benchmark.postprocess import ORDER, OUT as CACHE, POOLS as POST_POOLS
from benchmark.report import RESULTS, SEED

DRAWS = 2000
ALL = (*TARGETS, "polypdb")
TITLES = {**NAMES, "polypdb": "Hanoi"}
BINS = (("hard (< 0.5)", -1, 0.5), ("middle (0.5 to 0.9)", 0.5, 0.9), ("easy (≥ 0.9)", 0.9, 2))
AREA = 0.0041
SUFFIX = ("", "_0.001", "_0.0041")


def grouping(groups):
    if groups.size and all(groups):
        labels, inverse = np.unique(groups, return_inverse=True)
        return inverse, len(labels)
    return np.arange(len(groups)), len(groups)


def weights(rng, n_runs, n_groups):
    """Bootstrap weights: how often each run and each group is drawn."""
    return (rng.multinomial(n_runs, [1/n_runs]*n_runs, DRAWS)/n_runs,
            rng.multinomial(n_groups, [1/n_groups]*n_groups, DRAWS)/n_groups)


def group_means(values, inverse, n):
    return np.bincount(inverse, values.astype(float), n)/np.bincount(inverse, minlength=n)


def ci(draws, scale=1.0, digits=3, sign="+"):
    low, high = np.nanquantile(draws, [0.025, 0.975])*scale
    return f"[{low:{sign}.{digits}f}, {high:{sign}.{digits}f}]"


def deployed(target, algorithm):
    return [np.load(CACHE/target.scenario/f"{target.picks[k]['id']}.npz") for k in target.keys(algorithm)]


def relative_fpr(targets):
    lines = ["## 1. Relative reduction of normal FPR by small-component removal", "",
             "Share of flagged normal images that are no longer flagged, 1 − FPR after / FPR before, from group means "
             "(PolypGen: 10 negative sequences; FAR: 444 patients). Difference = PolypGen − FAR in percentage points; "
             "the same source runs are drawn for both targets.", "",
             "| Method | Cutoff | PolypGen [95% CI] | FAR [95% CI] | Difference [95% CI] |", "|---|---|---|---|---|"]
    rng = np.random.default_rng(SEED)
    for a in ORDER:
        point, draws, runs = {}, {}, None
        for s in ("polypgen", "far"):
            t = targets[s]
            normal = t.sets["normal"]
            inverse, n = grouping(t.meta["group"][normal])
            x = np.stack([[group_means(c[f"any{k}"][normal], inverse, n) for k in SUFFIX] for c in deployed(t, a)])
            run_w, group_w = weights(rng, len(x), n)
            runs = run_w if runs is None else runs
            fpr = np.einsum("br,rkg,bg->bk", runs, x, group_w, optimize=True)
            level = x.mean((0, 2))
            point[s], draws[s] = 1-level[1:]/level[0], 1-fpr[:, 1:]/fpr[:, :1]
        for j, cutoff in enumerate(("0.1%", "0.41%")):
            p, f = point["polypgen"][j], point["far"][j]
            lines.append(f"| {LABELS[a]} | {cutoff} | {100*p:.1f}% {ci(draws['polypgen'][:, j], 100, 1, '')} | "
                         f"{100*f:.1f}% {ci(draws['far'][:, j], 100, 1, '')} | "
                         f"{100*(p-f):+.1f} {ci(draws['polypgen'][:, j]-draws['far'][:, j], 100, 1)} |")
    return lines + [""]


def small_cost(targets):
    lines = ["## 2. Cost of small-component removal for small polyps", "",
             "Small-polyp Dice after − before, per-group mean, joint bootstrap over runs and groups. Lost = share of small "
             "polyps that overlapped the prediction before and not after 0.41%, mean over runs. Tiny = small polyps "
             "whose whole mask is below 0.41% of the image.", "",
             "| Target | Method | Small Dice before | Δ at 0.1% [95% CI] | Δ at 0.41% [95% CI] | Lost at 0.41% | Tiny |",
             "|---|---|---:|---|---|---:|---:|"]
    for s in TARGETS:
        t = targets[s]
        small = t.sets["small"]
        inverse, n = grouping(t.meta["group"][small])
        tiny = (t.meta["gt_fraction"][small] < AREA).sum()
        for a in ORDER:
            caches = deployed(t, a)
            run_w, group_w = weights(np.random.default_rng(SEED), len(caches), n)
            cells = []
            for k in SUFFIX[1:]:
                x = np.stack([group_means(c[f"dice{k}"][small]-c["dice"][small], inverse, n) for c in caches])
                cells.append(f"{x.mean():+.3f} {ci(np.einsum('br,rg,bg->b', run_w, x, group_w, optimize=True))}")
            lost = np.mean([((c["dice"][small] > 0) & (c["dice_0.0041"][small] == 0)).mean() for c in caches])
            before = np.mean([c["dice"][small].mean() for c in caches])
            lines.append(f"| {TITLES[s]} | {LABELS[a]} | {before:.3f} | {cells[0]} | {cells[1]} | {100*lost:.1f}% | "
                         f"{tiny}/{small.sum()} |")
    return lines + [""]


def difficulty(targets, lam):
    """Per target: bin masks per run, and per-image Dice / recall / precision changes."""
    out = {}
    for s in ALL:
        t = targets[s]
        polyp = t.sets["polyp"]
        gt = t.meta["gt_fraction"][polyp]
        source = np.stack([t.measure(t.picks[k], "dice") for k in t.keys("source_only")])
        level = (source.sum(0)-source)/(len(source)-1)
        keys = t.keys("dacs", lam)
        assert [k[1] for k in keys] == [k[1] for k in t.keys("source_only")]
        change = {m: [] for m in ("dice", "recall", "precision")}
        for k in keys:
            pair = []
            for row in (t.picks[k], t.partner(k, "continue_source")):
                d, p = t.measure(row, "dice"), t.load(row)["fg_native"][polyp]
                hit = d*(p+gt)/2
                pair.append({"dice": d, "recall": np.clip(hit/gt, 0, 1),
                             "precision": np.clip(np.divide(hit, p, out=np.full_like(hit, np.nan), where=p > 0), 0, 1)})
            for m in change:
                change[m].append(pair[0][m]-pair[1][m])
        out[s] = {"level": level, "groups": t.meta["group"][polyp], "source": source.mean(),
                  **{m: np.stack(v) for m, v in change.items()}}
    return out


def by_difficulty(targets):
    lines = ["## 3. Where DACS gains over source-only continuation", "",
             "Images are binned by the mean SourceOnly Dice of the other five source runs. Values are image means with "
             "intervals from a joint bootstrap over runs and groups; the overall gain can therefore differ slightly from "
             "controls.md, which averages groups. Share = share of polyp images. Contribution = share × change.", ""]
    for lam in (0.5, 1.0):
        data = difficulty(targets, lam)
        lines += [f"### DACS λ={lam:g}", "",
                  "| Target | SourceOnly Dice | Overall Δ Dice | Bin | Share | Δ Dice [95% CI] | Contribution | Δ recall |",
                  "|---|---:|---:|---|---:|---|---:|---:|"]
        rates = {}
        for s, d in data.items():
            inverse, n = grouping(d["groups"])
            run_w, group_w = weights(np.random.default_rng(SEED), len(d["dice"]), n)
            shares, gains = [], []
            for b, (name, low, high) in enumerate(BINS):
                inside = (d["level"] >= low) & (d["level"] < high)
                total = np.stack([np.bincount(inverse, r*i, n) for r, i in zip(d["dice"], inside)])
                count = np.stack([np.bincount(inverse, i.astype(float), n) for i in inside])
                draws = (np.einsum("br,rg,bg->b", run_w, total, group_w, optimize=True)
                         / np.einsum("br,rg,bg->b", run_w, count, group_w, optimize=True))
                share, gain = inside.mean(), total.sum()/count.sum()
                shares.append(share)
                gains.append(gain)
                first = f"{TITLES[s]} | {d['source']:.3f} | {d['dice'].mean():+.3f}" if b == 0 else " | | "
                lines.append(f"| {first} | {name} | {100*share:.0f}% | {gain:+.3f} {ci(draws)} | {share*gain:+.3f} | "
                             f"{d['recall'][inside].mean():+.3f} |")
            rates[s] = (np.array(shares), np.array(gains))
        mix = np.mean([r[0] for r in rates.values()], 0)
        lines += ["", "Standardised gain: each target's bin changes applied to the average bin mix of the six targets "
                  f"({' / '.join(f'{100*m:.0f}%' for m in mix)}). Observed differences that remain here are not explained by "
                  "the share of hard images.", "", "| | " + " | ".join(TITLES[s] for s in rates) + " |",
                  "|---|" + "---:|"*len(rates),
                  "| Observed | " + " | ".join(f"{(a*g).sum():+.3f}" for a, g in rates.values()) + " |",
                  "| Same mix | " + " | ".join(f"{(mix*g).sum():+.3f}" for _, g in rates.values()) + " |", ""]
    return lines


def main():
    pools = tuple(dict.fromkeys((*POST_POOLS, "uda_continue_source")))
    table, units = load_pools(pools, features=False)
    targets = {s: Target(s, table[s], units[s]) for s in ALL}
    lines = ["# Exploratory analyses", "",
             "Designed after the main results were known; descriptive, uncorrected for multiple comparisons, and without "
             "effect on any criterion. Deployed Source-Risk picks, λ=0.5 unless named, 6 source runs, "
             f"{DRAWS} bootstrap draws.", ""]
    lines += relative_fpr(targets) + small_cost(targets) + by_difficulty(targets)
    (RESULTS/"exploratory.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", RESULTS/"exploratory.md")


if __name__ == "__main__":
    main()
