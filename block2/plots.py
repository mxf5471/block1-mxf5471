"""Generate parallax histogram and Galactic sky map plots in block2/."""

from pathlib import Path
import sys

# Avoid shadowing stdlib `numbers` with block2/numbers.py when run as a script.
sys.path = [p for p in sys.path if Path(p or ".").resolve() != Path(__file__).resolve().parent]

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    data_path = repo_root / "data" / "gaia_physics1.csv"
    out_dir = repo_root / "block2"

    df = pd.read_csv(data_path)
    plx = df["parallax"].dropna().to_numpy()
    min_plx = float(np.min(plx))
    max_plx = float(np.max(plx))
    n_neg = int(np.sum(plx < 0))

    # 1. Histogram of parallax (two panels: full range log-y + zoomed around 0 mas)
    fig, (ax_full, ax_zoom) = plt.subplots(2, 1, figsize=(9, 8))

    left_edge = min(min_plx - 0.5, -2.0)
    bins_full = np.linspace(left_edge, max_plx + 1.0, 120)
    ax_full.hist(plx, bins=bins_full, color="steelblue", edgecolor="none")
    ax_full.axvline(0.0, color="crimson", linestyle="--", linewidth=1.2, label="parallax = 0 mas")
    ax_full.set_yscale("log")
    ax_full.set_xlim(left_edge, max_plx + 1.0)
    ax_full.set_xlabel("Parallax (mas)")
    ax_full.set_ylabel("Number of Stars (log scale)")
    ax_full.set_title(f"Gaia DR3 Parallax Distribution — Full Range (N = {len(plx):,}, negative: {n_neg:,})")
    ax_full.legend(loc="upper right")
    ax_full.grid(alpha=0.25)

    zoom_right = 10.0
    bins_zoom = np.linspace(left_edge, zoom_right, 100)
    n_above_zoom = int(np.sum(plx > zoom_right))
    ax_zoom.hist(plx[(plx >= left_edge) & (plx <= zoom_right)], bins=bins_zoom, color="steelblue", edgecolor="white", linewidth=0.3)
    ax_zoom.axvline(0.0, color="crimson", linestyle="--", linewidth=1.2, label="parallax = 0 mas")
    ax_zoom.set_xlim(left_edge, zoom_right)
    ax_zoom.set_xlabel("Parallax (mas)")
    ax_zoom.set_ylabel("Number of Stars")
    ax_zoom.set_title(
        f"Zoomed Near Zero ({left_edge:.2f} to {zoom_right:.1f} mas; {n_above_zoom:,} stars > {zoom_right:.0f} mas not shown here)"
    )
    ax_zoom.legend(loc="upper right")
    ax_zoom.grid(alpha=0.25)

    fig.tight_layout()
    hist_path = out_dir / "parallax_histogram.png"
    fig.savefig(hist_path, dpi=200)
    plt.close(fig)
    print(f"Saved {hist_path}")

    # 2. Map of the sky in Galactic coordinates (l vs b)
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.scatter(df["l"], df["b"], s=0.4, alpha=0.25, color="midnightblue", rasterized=True)
    ax.axhline(0.0, color="gray", linestyle="--", linewidth=0.8, alpha=0.7)
    ax.set_xlim(0, 360)
    ax.set_ylim(-90, 90)
    ax.set_xticks(np.arange(0, 361, 60))
    ax.set_yticks(np.arange(-90, 91, 30))
    ax.set_xlabel("Galactic Longitude l (deg)")
    ax.set_ylabel("Galactic Latitude b (deg)")
    ax.set_title(f"Sky Map of Gaia DR3 Sample in Galactic Coordinates (N = {len(df):,} stars)")
    ax.grid(alpha=0.25)

    fig.tight_layout()
    sky_path = out_dir / "sky_map.png"
    fig.savefig(sky_path, dpi=200)
    plt.close(fig)
    print(f"Saved {sky_path}")


if __name__ == "__main__":
    main()
