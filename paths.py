"""Data and run folders."""
from pathlib import Path

DATA = Path("data/polyp_v2")            # built by scripts/prepare_source_v2.py
SOURCE_RUNS = Path("runs/unet32")       # six source runs
BENCH = Path("runs/benchmark32")        # caches, registries, adapted checkpoints, scores, analysis
