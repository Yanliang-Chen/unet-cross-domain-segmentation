"""Target-supervised reference: the fixed U-Net trained with labels for the adaptation images.

Not an adaptation method and never a candidate for deployment. Planned as a ceiling for UDA; it is not
one, because its Dice on new videos and patients is not higher (see the report file).

  python -m benchmark.target_supervised train
  python -m benchmark.score run --pool target_supervised --scenarios source_val clinicdb far_split
  python -m benchmark.target_supervised report      # results/benchmark/target_supervised.md

Fixed before the first run:
- same warm start, steps, learning rate, source batches and checkpoints as every adaptation run;
- loss = source BCE+Dice + BCE+Dice on 8 labelled target images, augmented like the source images;
- target images = the adaptation images of the scenario, so no test video or patient is used;
- FAR batches hold 4 polyp and 4 normal images, because random batches would hold about 0.5 polyps;
- only ClinicDB and the FAR patient split: the other targets have no separate adaptation images;
- compared as Source-Risk picks (like all models) and as oracle picks (best of 5 checkpoints each).
Added after seeing the results, to explain them: Dice on the labelled images themselves, missed polyps,
and FAR Dice at equal normal FPR.
"""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image
import torch
from torch.nn import functional as F
from torch.utils.data import DataLoader

from benchmark.data import build_cache, scenario_rows
from benchmark.score import SCORES, load_models, predict, source_pick
from benchmark.uda import BATCH, EVERY, LR, OUT, RUNS, STEPS, candidate, register
from datasets.segmentation import SegmentationDataset
from paths import DATA
from train import augment
from utils import atomic_torch_save, bce_dice_loss, choose_device, seed_everything

NAME, SCENARIOS = "target_supervised", ("clinicdb", "far_split")
CLINIC = Path("data/CVC/png/CVC-ClinicDB_PNG_datasets")


def labelled_images(scenario):
    """Adaptation images, their 256-pixel masks and the polyp flag; masks are read here only."""
    cache = build_cache(scenario)
    keep = [i for i, r in enumerate(cache["rows"]) if r["role"] == "val"]
    test_groups = {r["group"] for r in cache["rows"] if r["role"] == "test"}
    masks_far = {r["image"]: r["mask"] for r in scenario_rows("far")} if scenario == "far_split" else None
    masks = torch.zeros((len(keep), 1, 256, 256), dtype=torch.uint8)
    for j, i in enumerate(keep):
        row = cache["rows"][i]
        if row["group"] in test_groups:
            raise ValueError("Adaptation and test groups overlap")
        if scenario == "clinicdb":
            name = Path(row["image"]).name
            with Image.open(row["image"]) as a, Image.open(CLINIC/"Original"/name) as b:
                if not np.array_equal(np.asarray(a.convert("RGB")), np.asarray(b.convert("RGB"))):
                    raise ValueError(f"Original differs from {row['image']}")
            path = CLINIC/"Ground Truth"/name
        else:
            path = masks_far[row["image"]]
        if path:
            with Image.open(path) as im:
                y = np.asarray(im.convert("L").resize((256, 256), Image.Resampling.NEAREST)) > 127
            masks[j, 0] = torch.from_numpy(y.astype(np.uint8))
    polyp = masks.bool().flatten(1).any(1)
    return cache["images"][keep], masks, polyp


def train(scenario, run, data, device):
    folder = OUT/NAME/scenario/run
    rows = [candidate(NAME, scenario, run, 1.0, s, folder/f"step_{s:04d}.pt") for s in range(EVERY, STEPS+1, EVERY)]
    if all(Path(r["checkpoints"][0]).exists() for r in rows):
        return rows
    images, masks, polyp = data
    with_polyp, without = polyp.nonzero()[:, 0], (~polyp).nonzero()[:, 0]
    start = source_pick(run)
    cfg = torch.load(start, map_location="cpu", weights_only=True)["config"]
    seed = int(cfg["seed"])
    seed_everything(seed)
    model = load_models([start], device)[0].train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=float(cfg["weight_decay"]))
    loader = DataLoader(SOURCE, batch_size=BATCH, shuffle=True, drop_last=True,
                        generator=torch.Generator().manual_seed(seed+1000))
    geometry, photometric = torch.Generator().manual_seed(seed+2000), torch.Generator().manual_seed(seed+3000)
    target_rng = torch.Generator().manual_seed(seed+4000)
    t_geometry, t_photometric = torch.Generator().manual_seed(seed+6000), torch.Generator().manual_seed(seed+7000)
    draw = lambda index, n: index[torch.randint(len(index), (n,), generator=target_rng)]
    step, iterator = 0, iter(loader)
    while step < STEPS:
        try:
            x, y = next(iterator)
        except StopIteration:
            iterator = iter(loader)
            x, y = next(iterator)
        x, y = augment(x, y, cfg["augmentation"], geometry, photometric)
        pick = draw(with_polyp, BATCH) if not len(without) else \
            torch.cat((draw(with_polyp, BATCH//2), draw(without, BATCH//2)))
        t, m = augment(images[pick].float()/255, masks[pick].float(), cfg["augmentation"], t_geometry, t_photometric)
        logits = model(torch.cat((x, t)).to(device))
        ls, lt = logits.split(BATCH)
        loss = bce_dice_loss(ls, y.to(device)) + bce_dice_loss(lt, m.to(device))
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
        step += 1
        if step % EVERY == 0:
            atomic_torch_save({"config": cfg, "model_state_dict": model.state_dict(), "source_checkpoint": str(start),
                               "algorithm": NAME, "lam": 1.0, "step": step}, folder/f"step_{step:04d}.pt")
    print(NAME, scenario, run, "final loss", round(float(loss.detach()), 4), flush=True)
    return rows


def probabilities(row, images, device):
    model = load_models(row["checkpoints"], device)[0]
    with torch.inference_mode():
        return torch.cat([predict([model], images[i:i+64].to(device).float()/255).sigmoid()
                          for i in range(0, len(images), 64)])


def fit(picks, scenario, device):
    """Mean Dice at 256 pixels on the labelled polyp images that the supervised model was trained on."""
    images, masks, polyp = labelled_images(scenario)
    images, y, out = images[polyp], masks[polyp].to(device).bool(), []
    for row in picks:
        p = probabilities(row, images, device) > 0.5
        out.append((2*(p & y).sum((1, 2, 3))/(p.sum((1, 2, 3))+y.sum((1, 2, 3)))).mean().item())
    return np.mean(out)


def matched(picks, rates, device):
    """FAR: per-image Dice with each model's own threshold set so that a given share of the normal test
    images has any pixel above it. Returns {rate: rows usable by gaps.Difference}."""
    cache, meta = build_cache("far_split"), np.load(SCORES/"meta_far_split.npz")
    index = np.flatnonzero(meta["kind"] == "polyp")
    images, masks = cache["images"][index], [cache["masks"][i].to(device) for i in index]
    out = {r: [] for r in rates}
    for row in picks:
        peak = np.load(SCORES/row["pool"]/"far_split"/f"{row['id']}.npz")["max_prob"][meta["kind"] == "normal"]
        probs = probabilities(row, images, device)
        up = [F.interpolate(p[None], size=m.shape, mode="bilinear", align_corners=False)[0, 0] for p, m in zip(probs, masks)]
        for r in rates:
            t = float(np.quantile(peak, 1-r))
            dice = torch.stack([2*((u > t) & m).sum()/((u > t).sum()+m.sum()) for u, m in zip(up, masks)])
            out[r].append({"_dice": dice.cpu().numpy(), "threshold": t})
    return out


def detection_auc(row):
    """FAR: probability that a polyp image has a higher peak probability than a normal test image."""
    kind = np.load(SCORES/"meta_far_split.npz")["kind"]
    peak = np.load(SCORES/row["pool"]/"far_split"/f"{row['id']}.npz")["max_prob"]
    normal, polyp = np.sort(peak[kind == "normal"]), peak[kind == "polyp"]
    return (np.searchsorted(normal, polyp, "left")+np.searchsorted(normal, polyp, "right")).mean()/(2*len(normal))


def report():
    from benchmark.analyze import load_pools
    from benchmark.compare import Target, interval
    from benchmark.gaps import Difference, oracle
    from benchmark.report import RESULTS, base_run

    pools = ("source_only", "uda_continue_source", "uda_dacs", "uda_dacs_nopaste", NAME)
    table, units = load_pools(pools, features=False)
    title = {"clinicdb": "ClinicDB (427 test images, 20 videos; 185 labelled adaptation images)",
             "far_split": "FAR new patients (198 polyp and 3,967 normal test images)"}
    models = (("source_only", None, "SourceOnly"), ("continue_source", None, "Source-only continuation"),
              ("dacs", 0.5, "DACS λ=0.5"), ("dacs", 1.0, "DACS λ=1"), ("dacs_nopaste", 0.5, "DACS without paste λ=0.5"),
              (NAME, 1.0, "**Target-supervised**"))
    lines = ["# Target-supervised reference: the same U-Net with labelled adaptation images", "",
             "Same warm start, 2,000 steps, learning rate and source batches as every adaptation run, plus a supervised loss "
             "on the adaptation images. Uses target labels, so it is a reference and not a method. Test videos and patients are "
             "never trained on. Source-Risk picks, mean of 6 source runs; differences are group means with 95% intervals from "
             "2000 joint bootstrap draws over source runs and groups.", ""]
    for s in SCENARIOS:
        t = Target(s, table[s], units[s])
        fpr = t.has("fpr_any")
        lines += [f"## {title[s]}", "", "| Model | Dice | Small-polyp Dice |" + (" Normal FPR |" if fpr else ""),
                  "|---|---:|---:|" + ("---:|" if fpr else "")]
        for a, lam, label in models:
            lines.append(f"| {label} | {t.level(a, 'dice', lam):.3f} | {t.level(a, 'small', lam):.3f} |"
                         + (f" {100*t.level(a, 'fpr_any', lam):.1f}% |" if fpr else ""))
        lines += ["", "| Comparison | Δ Dice [95% CI] | Runs better | Δ small-polyp Dice |" + (" Δ normal FPR (points) |" if fpr else ""),
                  "|---|---|---:|---|" + ("---|" if fpr else "")]
        pairs = [(NAME, 1.0, r, f"Target-supervised − {n}") for r, n in (("source_only", "SourceOnly"),
                 ("continue_source", "source-only continuation"), ("dacs_nopaste", "DACS without paste"))]
        # pair it with each DACS strength by relabelling, since Target pairs by lambda
        for lam in (0.5, 1.0):
            alias = f"dacs_l{lam:g}"
            for (a, b, l), row in list(t.picks.items()):
                if a == "dacs" and l == lam:
                    t.picks[(alias, b, 0.0)] = row
            pairs.append((NAME, 1.0, alias, f"Target-supervised − DACS λ={lam:g}"))
        for (a, b, l), row in list(t.picks.items()):
            if a == "dacs_nopaste":
                t.picks[(a, b, 0.0)] = row
        for a, lam, ref, label in pairs:
            g = t.gain(a, ref, "dice", lam)
            lines.append(f"| {label} | {interval(g)} | {g[3]}/{g[4]} | {interval(t.gain(a, ref, 'small', lam))} |"
                         + (f" {interval(t.gain(a, ref, 'fpr_any', lam), 100, 1)} |" if fpr else ""))
        difference, best = Difference(units[s]), {}
        for a, lam in (("continue_source", 0.0), ("dacs", 0.5), ("dacs", 1.0), ("dacs_nopaste", 0.5), (NAME, 1.0)):
            sets = [[r for r in table[s] if r["algorithm"] == a and r["lam"] == lam and base_run(r) == b] for b in RUNS]
            assert {len(x) for x in sets} == {5}
            best[a, lam] = [oracle(x) for x in sets]
        lines += ["", "Oracle picks, best of 5 checkpoints for every model (image means):", "",
                  "| Model | Oracle Dice | − continuation oracle [95% CI] |", "|---|---:|---|"]
        names = {(a, l): n for a, l, n in models if l is not None}
        for k, v in best.items():
            reference = best["continue_source", 0.0]
            lines.append(f"| {names.get(k, 'Source-only continuation')} | {np.mean([r['dice'] for r in v]):.3f} | "
                         + ("– |" if v is reference else f"{difference(v, reference)} |"))
        chosen = {n: [t.picks[k] for k in t.keys(a, lam)] for a, lam, n in models}
        assert {len(v) for v in chosen.values()} == {6}
        polyps = np.load(SCORES/f"meta_{s}.npz")["kind"] == "polyp"
        lines += ["", "Added after seeing the results. Fit = Dice on the labelled adaptation polyps; missed = share of test "
                  "polyps with Dice 0; outline = Dice of the others:", "",
                  "| Model | Fit | Missed | Outline |", "|---|---:|---:|---:|"]
        for n, picks in chosen.items():
            d = [np.load(SCORES/r["pool"]/s/f"{r['id']}.npz")["dice"][polyps] for r in picks]
            lines.append(f"| {n} | {fit(picks, s, 'cuda'):.3f} | {100*np.mean([(x == 0).mean() for x in d]):.1f}% | "
                         f"{np.mean([x[x > 0].mean() for x in d]):.3f} |")
        if fpr:
            rates = (0.45, 0.30, 0.15)
            equal = {n: matched(picks, rates, "cuda") for n, picks in chosen.items()}
            ours = equal["**Target-supervised**"]
            lines += ["", "Dice at equal normal FPR. Each model's pixel threshold is set on the test normals, so this needs labels and is "
                      "only an explanation. At 45% and 30% the target-supervised threshold is close to zero and its masks "
                      "overflow, so only the 15% column, near its own operating point, is a fair comparison. AUC = peak "
                      "probability of polyp against normal test images, independent of any threshold. Difference = "
                      "target-supervised minus the model above [95% CI].", "",
                      "| Model | Image AUC | Median thresholds | "+" | ".join(f"Dice at FPR {100*r:.0f}%" for r in rates)+" |",
                      "|---|---:|---|"+"---|"*len(rates)]
            auc = {n: [detection_auc(r) for r in picks] for n, picks in chosen.items()}
            better = {n: sum(x > y for x, y in zip(auc["**Target-supervised**"], v)) for n, v in auc.items()}
            for n, e in equal.items():
                cut = " / ".join(f"{np.median([x['threshold'] for x in e[r]]):.3f}" for r in rates)
                lines.append(f"| {n} | {np.mean(auc[n]):.3f} | {cut} | "+" | ".join(f"{np.mean([x['_dice'].mean() for x in e[r]]):.3f}" for r in rates)+" |")
                if e is not ours:
                    lines.append(f"| … difference | higher in {better[n]}/6 runs | | "+" | ".join(difference(ours[r], e[r]) for r in rates)+" |")
        lines.append("")
    (RESULTS/"target_supervised.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", RESULTS/"target_supervised.md")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["train", "report"])
    parser.add_argument("--scenarios", nargs="+", default=SCENARIOS)
    args = parser.parse_args()
    if args.command == "report":
        report()
    else:
        SOURCE = SegmentationDataset(DATA, "source_train", 256, 3)
        for scenario in args.scenarios:
            data = labelled_images(scenario)
            print(scenario, len(data[0]), "images,", int(data[2].sum()), "with polyp", flush=True)
            for run in RUNS:
                register(NAME, train(scenario, run, data, choose_device("cuda")))
