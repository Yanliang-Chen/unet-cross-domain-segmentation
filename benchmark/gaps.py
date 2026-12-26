"""Exploratory: does UDA fail because of the adaptation or because of the selection?

Usage:
  python -m benchmark.gaps
Writes results/benchmark/gaps.md. For each source run and candidate pool:
  oracle    = candidate with the best target Dice (needs labels)
  selected  = candidate with the best source-validation Dice (Source-Risk)
  baseline  = Source-Risk pick of SourceOnly or of source-only continuation, same source run
  potential = oracle - baseline; selection gap = oracle - selected; deployment gain = selected - baseline
so deployment gain = potential - selection gap. An oracle over many candidates is optimistic, hence the
second table, where the baseline gets its own oracle.
"""
import numpy as np

from benchmark.analyze import load_pools
from benchmark.compare import LABELS, NAMES, TARGETS
from benchmark.exploratory import DRAWS, ci, grouping, weights
from benchmark.report import POOLS as ALL_POOLS, RESULTS, SEED, base_run

REFERENCES = ("source_only", "continue", "continue_source")
ABLATIONS = ("dacs_nopaste", "dacs_noweight")
SUPPLEMENTARY = ("advent", "dann", "bnm", "mcc", "meanteacher")    # ClinicDB only; not in any pool
POOLS = {"UDA only": lambda a: a not in REFERENCES+ABLATIONS,
         "UDA + SourceOnly": lambda a: a not in ("continue", "continue_source", *ABLATIONS),
         "all candidates": lambda a: True}
POOLS = {name: (lambda a, keep=keep: a not in SUPPLEMENTARY and keep(a)) for name, keep in POOLS.items()}


def oracle(rows):
    return max(rows, key=lambda r: r["dice"])


def selected(rows):
    return max(rows, key=lambda r: r["validators"]["source_risk"])


class Difference:
    """Image-mean Dice differences, averaged over source runs; joint bootstrap over runs and groups."""

    def __init__(self, groups):
        self.inverse, self.n = grouping(groups)
        self.runs, self.groups = weights(np.random.default_rng(SEED), 6, self.n)
        self.count = np.bincount(self.inverse, minlength=self.n)

    def __call__(self, first, second):
        diff = np.stack([a["_dice"].astype(float)-b["_dice"] for a, b in zip(first, second)])
        total = np.stack([np.bincount(self.inverse, d, self.n) for d in diff])
        draws = np.einsum("br,rg,bg->b", self.runs, total, self.groups, optimize=True)/(self.groups @ self.count)
        return f"{diff.mean():+.3f} {ci(draws)}"


def main():
    table, units = load_pools(ALL_POOLS, features=False)
    one = ["## 1. One choice per source run", "",
           "Mean over the 6 source runs. Both baselines are Source-Risk picks.", "",
           "| Target | Pool | Candidates per run | Oracle Dice | Selected Dice | Selection gap | Potential vs continuation | "
           "Deployment gain vs continuation | Potential vs SourceOnly | Deployment gain vs SourceOnly |",
           "|---|---|---:|---:|---:|---|---|---|---|---|"]
    fair = ["## 2. Potential when the baseline also gets an oracle", "",
            "The UDA pool offers many more candidates than the baseline, which alone raises its oracle. DACS λ=0.5 and "
            "source-only continuation both have five checkpoints per run, so the last column is a like-for-like comparison.",
            "", "| Target | UDA oracle − continuation oracle (candidates) | DACS λ=0.5 oracle − continuation oracle (5 vs 5) |",
            "|---|---|---|"]
    single = ["## 3. One choice for the whole pool", "",
              "All source runs pooled and one model deployed, as in selection.md. Baseline = Source-Risk pick among all "
              "source-only continuation checkpoints. Point values only.", "",
              "| Target | Pool | Candidates | Oracle | Selected | Selection gap | Potential | Deployment gain |",
              "|---|---|---:|---|---|---:|---:|---:|"]
    for s in TARGETS:
        rows, difference = table[s], Difference(units[s])
        runs = sorted({base_run(r) for r in rows})
        assert len(runs) == 6
        of = lambda keep, b: [r for r in rows if keep(r["algorithm"]) and base_run(r) == b]
        base = {a: [selected(of(lambda x: x == a, b)) for b in runs] for a in ("continue_source", "source_only")}
        whole = selected([r for r in rows if r["algorithm"] == "continue_source"])
        for name, keep in POOLS.items():
            sets = [of(keep, b) for b in runs]
            best, pick = [oracle(x) for x in sets], [selected(x) for x in sets]
            mean = lambda x: np.mean([r["dice"] for r in x])
            cells = [difference(best, pick)]
            for a in ("continue_source", "source_only"):
                cells += [difference(best, base[a]), difference(pick, base[a])]
            one.append(f"| {NAMES[s]} | {name} | {len(sets[0])} | {mean(best):.3f} | {mean(pick):.3f} | "
                       + " | ".join(cells) + " |")
            pool = [r for r in rows if keep(r["algorithm"])]
            o, p = oracle(pool), selected(pool)
            single.append(f"| {NAMES[s]} | {name} | {len(pool)} | {o['dice']:.3f} ({LABELS[o['algorithm']]}) | "
                          f"{p['dice']:.3f} ({LABELS[p['algorithm']]}) | {o['dice']-p['dice']:.3f} | "
                          f"{o['dice']-whole['dice']:+.3f} | {p['dice']-whole['dice']:+.3f} |")
        reference = [oracle(of(lambda x: x == "continue_source", b)) for b in runs]
        uda = [of(POOLS["UDA only"], b) for b in runs]
        dacs = [[r for r in x if r["algorithm"] == "dacs" and r["lam"] == 0.5] for x in uda]
        assert {len(x) for x in dacs} == {5} == {len(of(lambda x: x == "continue_source", b)) for b in runs}
        fair.append(f"| {NAMES[s]} | {difference([oracle(x) for x in uda], reference)} ({len(uda[0])} vs 5) | "
                    f"{difference([oracle(x) for x in dacs], reference)} |")
    lines = ["# Adaptation potential, selection gap and deployment gain", "",
             "Exploratory: designed after the main results were known. Dice on polyp images, image means, so values can "
             "differ slightly from the group-mean gains in controls.md. Potential = oracle − baseline; selection gap = "
             "oracle − selected; deployment gain = selected − baseline = potential − selection gap. Selected = best "
             f"source-validation Dice. 95% intervals from {DRAWS} joint bootstrap draws over source runs and groups, with the "
             "chosen checkpoints held fixed, so they do not include the optimism of the oracle.", "",
             "Pools: **UDA only** = adaptation methods including DACS λ=1; **UDA + SourceOnly** adds the SourceOnly epochs; "
             "**all candidates** also adds the control, source-only continuation and the DACS ablations. All pools use the six "
             "methods run on every target, so AdvEnt, DANN, BNM, MCC and Mean Teacher are left out; the DACS ablation without confidence weight ran only on ClinicDB and FAR.", "", *one, "", *fair, "", *single, ""]
    (RESULTS/"gaps.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", RESULTS/"gaps.md")


if __name__ == "__main__":
    main()
