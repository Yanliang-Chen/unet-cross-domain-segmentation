"""Build data/polyp_v2: the original split plus the PolypDB Simula-centre white-light images as
extra labelled source training images.

  python -m scripts.prepare_source_v2

source_val, target_select and target_test are copied unchanged from data/polyp_png. A PolypDB image is
dropped if it nearly duplicates (thumbnail correlation above THRESHOLD, full frame or centre crop, dark
borders removed) any Kvasir-SEG image, any evaluation image of any target, or an earlier kept PolypDB image.
Writes data/polyp_v2/split_manifest.csv and results/manifests/source_v2_exclusions.csv.
"""
import csv
import io
import shutil
import threading
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import torch
from PIL import Image

from benchmark.data import scenario_rows
from datasets.files import index_images
from scripts.prepare_polyp_data import file_hash

OLD, NEW = Path("data/polyp_png"), Path("data/polyp_v2")
ARCHIVE = Path("data/PolypDB/PolypDB.zip")
PREFIX = "PolypDB/PolypDB_center_wise/Simula/WLI/"
EXCLUSIONS = Path("results/manifests/source_v2_exclusions.csv")
THRESHOLD = 0.98
LOCAL = threading.local()


def archive():
    if not hasattr(LOCAL, "zip"):
        LOCAL.zip = zipfile.ZipFile(ARCHIVE)
    return LOCAL.zip


def unit(a):
    a = a.ravel() - a.mean()
    return a/(np.linalg.norm(a) + 1e-9)


def thumbnails(opened):
    """Unit vectors of the whole frame and of its centre, after removing dark borders."""
    opened.draft("RGB", (400, 400))
    image = opened.convert("RGB")
    image.thumbnail((200, 200))
    grey = image.convert("L")
    bright = np.asarray(grey) > 25
    rows, cols = np.where(bright.mean(1) > 0.3)[0], np.where(bright.mean(0) > 0.3)[0]
    if len(rows) and len(cols):
        grey = grey.crop((cols[0], rows[0], cols[-1]+1, rows[-1]+1))
    whole = np.asarray(grey.resize((32, 24), Image.Resampling.BILINEAR), np.float32)
    centre = np.asarray(grey.resize((48, 36), Image.Resampling.BILINEAR), np.float32)[6:30, 8:40]
    return unit(whole), unit(centre)


def file_thumbnails(path):
    with Image.open(path) as opened:
        return thumbnails(opened)


def member(name):
    """Thumbnails and foreground share of one PolypDB image; checks that its mask fits."""
    data = archive().read(name)
    stem = Path(name).stem
    mask = np.asarray(Image.open(io.BytesIO(archive().read(MASKS[stem]))).convert("L")) > 127
    with Image.open(io.BytesIO(data)) as opened:
        if opened.size != mask.shape[::-1]:
            raise ValueError(f"Mask size differs: {name}")
        return (*thumbnails(opened), float(mask.mean()))


def stack(pairs):
    return tuple(torch.from_numpy(np.stack([p[i] for p in pairs])) for i in (0, 1))


def similarity(a, b):
    return torch.maximum(a[0] @ b[0].T, a[1] @ b[1].T)


def main():
    global MASKS
    if NEW.exists():
        raise FileExistsError(f"{NEW} exists; remove it yourself to rebuild")
    names = [n for n in zipfile.ZipFile(ARCHIVE).namelist() if n.startswith(PREFIX) and not n.endswith("/")]
    images = sorted(n for n in names if n.startswith(PREFIX+"images/"))
    MASKS = {Path(n).stem: n for n in names if n.startswith(PREFIX+"masks/")}
    if len(images) != 2558 or {Path(n).stem for n in images} != set(MASKS):
        raise ValueError("Unexpected PolypDB Simula WLI content")

    with ThreadPoolExecutor(8) as pool:
        members = list(pool.map(member, images))
        new = stack(members)
        reason = {n: "empty mask" for n, m in zip(images, members) if m[2] == 0}
        references = {"kvasir_train": index_images(OLD/"source_train/images")}
        for name in ("source_val", "clinicdb", "colondb", "etis", "polypgen", "far", "polypdb"):
            references[name] = [r["image"] for r in scenario_rows(name)]
        for name, paths in references.items():
            best, index = similarity(new, stack(list(pool.map(file_thumbnails, paths)))).max(1)
            print(f"{name}: {len(paths)} images, {int((best > THRESHOLD).sum())} PolypDB matches, "
                  f"max r {best.max():.3f}", flush=True)
            for n, b, j in zip(images, best.tolist(), index.tolist()):
                if b > THRESHOLD:
                    reason.setdefault(n, f"{name}: {Path(paths[j]).name} (r={b:.3f})")
    own, kept = similarity(new, new), []
    for i, n in enumerate(images):
        if n in reason:
            continue
        twins = [j for j in kept if own[i, j] > THRESHOLD]
        if twins:
            reason[n] = f"polypdb_simula: {Path(images[twins[0]]).name} (r={own[i, twins[0]]:.3f})"
        else:
            kept.append(i)

    temporary = NEW.with_name(".polyp_v2-staging")
    if temporary.exists():
        raise FileExistsError(f"{temporary} is left from an interrupted build; remove it yourself")
    shutil.copytree(OLD, temporary, ignore=shutil.ignore_patterns("*.legacy.csv"))
    with (OLD/"split_manifest.csv").open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    known = {r["image_sha256"] for r in rows}
    for i in kept:
        n = images[i]
        for source, kind in ((n, "images"), (MASKS[Path(n).stem], "masks")):
            target = temporary/"source_train"/kind/f"polypdb_{Path(source).name}"
            target.write_bytes(archive().read(source))
            if kind == "images":
                digest = file_hash(target)
        if digest in known:
            raise ValueError(f"Exact duplicate: {n}")
        known.add(digest)
        rows.append({"split": "source_train", "sample_id": f"polypdb_{Path(n).stem}", "group_id": "",
                     "image_sha256": digest})
    with (temporary/"split_manifest.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, ["split", "sample_id", "group_id", "image_sha256"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    temporary.rename(NEW)
    with EXCLUSIONS.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["polypdb_image", "reason"])
        writer.writerows((Path(n).name, reason[n]) for n in sorted(reason))
    print(f"kept {len(kept)}, excluded {len(reason)}; source_train {800+len(kept)}")
    print("split_manifest_sha256", file_hash(NEW/"split_manifest.csv"))


if __name__ == "__main__":
    main()
