#!/usr/bin/env python3
"""
prepare_mascot.py — Crops a 2x3 hand-drawn mascot sheet (pure white #FFFFFF background)
into 6 transparent PNG poses + creates matched _closed and _open mouth pairs by
transplanting real hand-drawn mouth/beak pixels (zero fake geometric overlays!).

Usage:
  python scripts/prepare_mascot.py path/to/sheet_2x3.jpg --out-dir remotion-app/public/mascot
"""
import argparse
import cv2
import numpy as np
from pathlib import Path
from PIL import Image

POSE_SPECS = [
    ("mascot_1_curious", "closed", (0.50, 0.42)),
    ("mascot_2_shocked", "open",   (0.45, 0.44)),
    ("mascot_3_pointing", "open",  (0.45, 0.41)),
    ("mascot_4_magnifier", "closed", (0.54, 0.43)),
    ("mascot_5_eureka", "open",    (0.44, 0.43)),
    ("mascot_6_sign", "open",      (0.50, 0.43)),
]


def cutout_outer_white(crop_bgr: np.ndarray) -> np.ndarray:
    ch, cw = crop_bgr.shape[:2]
    mask = np.zeros((ch + 2, cw + 2), np.uint8)
    flags = 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY
    for seed in [(2, 2), (cw - 3, 2), (2, ch - 3), (cw - 3, ch - 3), (cw // 2, 2), (cw // 2, ch - 3)]:
        if crop_bgr[seed[1], seed[0]].mean() > 235:
            cv2.floodFill(crop_bgr, mask, seed, (0, 0, 0), (18, 18, 18), (18, 18, 18), flags)
    alpha = 255 - mask[1:-1, 1:-1]
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    alpha = np.clip((alpha.astype(np.float32) - 40.0) * (255.0 / 215.0), 0, 255).astype(np.uint8)
    ys, xs = np.where(alpha > 20)
    pad = 12
    y0, y1 = max(0, ys.min() - pad), min(ch, ys.max() + pad)
    x0, x1 = max(0, xs.min() - pad), min(cw, xs.max() + pad)
    rgba = cv2.cvtColor(crop_bgr[y0:y1, x0:x1], cv2.COLOR_BGR2RGBA)
    rgba[:, :, 3] = alpha[y0:y1, x0:x1]
    return rgba


def find_mouth_center(rgba: np.ndarray, approx_xy: tuple[float, float]) -> tuple[int, int]:
    h, w = rgba.shape[:2]
    ax, ay = int(approx_xy[0] * w), int(approx_xy[1] * h)
    x0, x1 = max(0, ax - 42), min(w, ax + 42)
    y0, y1 = max(0, ay - 36), min(h, ay + 36)
    roi = rgba[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi[:, :, :3], cv2.COLOR_RGB2HSV)
    mask = ((hsv[:, :, 0] >= 12) & (hsv[:, :, 0] <= 36) & (hsv[:, :, 1] >= 85) & (hsv[:, :, 2] >= 145) & (roi[:, :, 3] > 200)).astype(np.uint8)
    num, _, stats, centroids = cv2.connectedComponentsWithStats(mask)
    best, best_d = (ax, ay), 1e9
    for i in range(1, num):
        if 35 <= stats[i, cv2.CC_STAT_AREA] <= 500:
            cx, cy = centroids[i][0] + x0, centroids[i][1] + y0
            d = (cx - ax) ** 2 + (cy - ay) ** 2
            if d < best_d:
                best_d, best = d, (int(round(cx)), int(round(cy)))
    return best


def blend_patch(base: np.ndarray, patch: np.ndarray, cx: int, cy: int) -> np.ndarray:
    out = base.copy()
    ph, pw = patch.shape[:2]
    x0, y0 = cx - pw // 2, cy - ph // 2
    yy, xx = np.ogrid[:ph, :pw]
    dist = ((xx - pw / 2.0) / (pw * 0.48)) ** 2 + ((yy - ph / 2.0) / (ph * 0.48)) ** 2
    w_mask = np.clip((1.0 - dist) * 2.5, 0.0, 1.0)[:, :, None]
    roi = out[y0:y0 + ph, x0:x0 + pw].astype(np.float32)
    out[y0:y0 + ph, x0:x0 + pw] = np.clip(roi * (1.0 - w_mask) + patch.astype(np.float32) * w_mask, 0, 255).astype(np.uint8)
    return out


def main():
    parser = argparse.ArgumentParser(description="Prepare 6-pose mascot sprites + closed/open mouth pairs")
    parser.add_argument("sheet", help="Path to 2x3 mascot character sheet on white background")
    parser.add_argument("--out-dir", default="remotion-app/public/mascot", help="Output folder for PNGs")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    img_bgr = cv2.imread(args.sheet)
    H, W = img_bgr.shape[:2]
    ch, cw = H // 2, W // 3

    imgs, centers = {}, {}
    idx = 0
    for r in range(2):
        for c in range(3):
            name, _, approx = POSE_SPECS[idx]
            crop = img_bgr[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw].copy()
            rgba = cutout_outer_white(crop)
            imgs[name] = rgba
            centers[name] = find_mouth_center(rgba, approx)
            idx += 1

    c_cx, c_cy = centers["mascot_1_curious"]
    closed_patch = imgs["mascot_1_curious"][c_cy - 13:c_cy + 15, c_cx - 12:c_cx + 12].copy()
    o_cx, o_cy = centers["mascot_6_sign"]
    open_patch = imgs["mascot_6_sign"][o_cy - 12:o_cy + 18, o_cx - 12:o_cx + 12].copy()

    previews = []
    for name, orig_state, _ in POSE_SPECS:
        rgba = imgs[name]
        cx, cy = centers[name]
        closed_im = rgba.copy() if orig_state == "closed" else blend_patch(rgba, closed_patch, cx, cy + 2)
        open_im = rgba.copy() if orig_state == "open" else blend_patch(rgba, open_patch, cx, cy + 3)
        Image.fromarray(closed_im).save(out_dir / f"{name}_closed.png")
        Image.fromarray(open_im).save(out_dir / f"{name}_open.png")
        h, w = rgba.shape[:2]
        fy0, fy1 = max(0, cy - 80), min(h, cy + 70)
        fx0, fx1 = max(0, cx - 80), min(w, cx + 80)
        previews.append((Image.fromarray(closed_im[fy0:fy1, fx0:fx1]), Image.fromarray(open_im[fy0:fy1, fx0:fx1])))

    qc = Image.new("RGB", (1200, 440), (245, 241, 232))
    cell = 200
    for i, (ci, oi) in enumerate(previews):
        ci.thumbnail((cell - 16, 195))
        oi.thumbnail((cell - 16, 195))
        qc.paste(ci, (i * cell + (cell - ci.width) // 2, 16), ci)
        qc.paste(oi, (i * cell + (cell - oi.width) // 2, 224), oi)
    qc_path = out_dir / "mascot_beak_pairs_qc.jpg"
    qc.save(qc_path, quality=95)
    print(f"[OK] Saved 12 mascot sprites + 1:1 QC sheet: {qc_path}")


if __name__ == "__main__":
    main()
