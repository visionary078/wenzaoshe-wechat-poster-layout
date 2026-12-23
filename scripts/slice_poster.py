#!/usr/bin/env python3
"""Smart vertical poster slicer for Wenzaoshe Lab WeChat posters.

Automatically estimates the canvas background color (works across warm grid paper,
blueprint tint, cream, or clean white themes), detects blank gaps between cards,
and prefers slicing cleanly above horizontal section dividers without orphaning headings.
"""

import argparse
from pathlib import Path
import numpy as np
from PIL import Image


def estimate_canvas_bg(arr: np.ndarray, margin_x: int = 10) -> np.ndarray:
    """Estimate dominant canvas background RGB from left/right outer margins."""
    left = arr[:, :margin_x, :3].reshape(-1, 3)
    right = arr[:, -margin_x:, :3].reshape(-1, 3)
    samples = np.concatenate([left, right], axis=0)
    return np.median(samples, axis=0)


def find_blank_gaps(arr: np.ndarray, margin_x: int = 20, tol: float = 22.0, min_gap: int = 12):
    """Return list of (start_y, end_y) blank canvas stretches tolerant of subtle grid lines."""
    bg = estimate_canvas_bg(arr)
    mid = arr[:, margin_x : arr.shape[1] - margin_x, :3].astype(float)
    diff = np.abs(mid - bg).max(axis=2)
    non_bg = (diff > tol).sum(axis=1)

    gaps = []
    in_gap = False
    start = 0
    for y, count in enumerate(non_bg):
        if count == 0 and not in_gap:
            in_gap = True
            start = y
        elif count > 0 and in_gap:
            in_gap = False
            if y - start >= min_gap:
                gaps.append((start, y - 1))
    if in_gap and len(non_bg) - start >= min_gap:
        gaps.append((start, len(non_bg) - 1))
    return gaps


def is_section_divider_below(arr: np.ndarray, gap_end: int, margin_x: int = 20, tol: float = 22.0) -> bool:
    """Detect a thin horizontal section rule below a gap (followed by blank padding, not a card border)."""
    h = arr.shape[0]
    bg = estimate_canvas_bg(arr)
    rule_end = None
    for y in range(gap_end + 1, min(gap_end + 5, h)):
        row = arr[y, margin_x : arr.shape[1] - margin_x, :3].astype(float)
        dev = np.abs(row - bg).max(axis=1)
        is_rule_px = (dev > 16) & (dev < 90)
        if is_rule_px.mean() > 0.75 and row.std(axis=0).max() < 15:
            rule_end = y
        elif rule_end is not None:
            break

    if rule_end is None:
        return False

    # Confirm the rows right beneath the thin rule return to blank canvas (not a dark/bordered card edge)
    check_slice = arr[rule_end + 1 : min(rule_end + 8, h), margin_x : arr.shape[1] - margin_x, :3].astype(float)
    if check_slice.shape[0] < 4:
        return False
    below_dev = np.abs(check_slice - bg).max(axis=2)
    return (below_dev > tol).mean() < 0.02


def choose_cuts(arr: np.ndarray, num_strips: int, search_window: int = 450):
    h = arr.shape[0]
    gaps = find_blank_gaps(arr)
    if not gaps:
        return [int(round(h * i / num_strips)) for i in range(1, num_strips)]

    cuts = []
    for i in range(1, num_strips):
        target = int(round(h * i / num_strips))
        candidates = [g for g in gaps if abs((g[0] + g[1]) // 2 - target) <= search_window]
        if not candidates:
            candidates = gaps

        section_gaps = [g for g in candidates if is_section_divider_below(arr, g[1])]
        pool = section_gaps if section_gaps else candidates
        best = min(pool, key=lambda g: abs((g[0] + g[1]) // 2 - target))
        cuts.append((best[0] + best[1]) // 2)
    return cuts


def main() -> None:
    parser = argparse.ArgumentParser(description="Slice a long poster PNG into clean strips.")
    parser.add_argument("input_png", type=Path, help="Path to the full-height poster PNG.")
    parser.add_argument("--strips", type=int, default=4, help="Number of vertical strips (default: 4).")
    parser.add_argument("--prefix", type=str, default="问造社Lab_海报", help="Output filename prefix.")
    parser.add_argument("--out-dir", type=Path, default=Path("./slices"), help="Output directory.")
    args = parser.parse_args()

    im = Image.open(args.input_png).convert("RGB")
    arr = np.array(im)
    h, w, _ = arr.shape
    cuts = choose_cuts(arr, args.strips)
    bounds = [0] + cuts + [h]

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for idx in range(args.strips):
        y1, y2 = bounds[idx], bounds[idx + 1]
        out_file = args.out_dir / f"{args.prefix}_{idx + 1:02d}.png"
        crop = im.crop((0, y1, w, y2))
        crop.save(out_file, format="PNG", optimize=True)
        print(f"Saved {out_file}: {crop.size[0]}x{crop.size[1]} (y={y1}..{y2})")


if __name__ == "__main__":
    main()
