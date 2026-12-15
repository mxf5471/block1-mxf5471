"""Compute key stellar distances, transverse speed, and parallax quality counts."""

from pathlib import Path
import sys

# Avoid shadowing stdlib `numbers` with this script when numpy imports `numbers`.
sys.path = [p for p in sys.path if Path(p or ".").resolve() != Path(__file__).resolve().parent]

import numpy as np
import pandas as pd

AU_IN_KM = 149_597_870.7
JULIAN_YEAR_S = 365.25 * 86_400.0
KM_S_PER_AU_YR = AU_IN_KM / JULIAN_YEAR_S  # ~4.74047 km/s
PC_IN_LY = 648_000.0 / np.pi * AU_IN_KM / (299_792.458 * JULIAN_YEAR_S)  # ~3.26156 ly


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    data_path = repo_root / "data" / "gaia_physics1.csv"
    out_path = repo_root / "block2" / "numbers_output.txt"

    df = pd.read_csv(data_path)

    # 1. Nearest star in the file (largest positive parallax)
    valid_plx = df[df["parallax"] > 0].copy()
    nearest = valid_plx.loc[valid_plx["parallax"].idxmax()]
    nearest_dist_pc = 1000.0 / nearest["parallax"]
    nearest_dist_ly = nearest_dist_pc * PC_IN_LY

    # 2. Typical star (median parallax)
    median_plx_mas = df["parallax"].median()
    median_dist_pc = 1000.0 / median_plx_mas
    median_dist_ly = median_dist_pc * PC_IN_LY

    # 3. Speed across the sky for one star with a good parallax
    good = df[
        (df["parallax"] > 10.0)
        & ((df["parallax"] / df["parallax_error"]) > 50.0)
        & (df["ruwe"] < 1.4)
        & df["pmra"].notna()
        & df["pmdec"].notna()
        & df["radial_velocity"].notna()
    ].copy()
    good["snr"] = good["parallax"] / good["parallax_error"]
    sample_star = good.loc[good["snr"].idxmax()]

    mu_tot_mas_yr = float(np.hypot(sample_star["pmra"], sample_star["pmdec"]))
    sample_dist_pc = float(1000.0 / sample_star["parallax"])
    v_trans_km_s = float(KM_S_PER_AU_YR * (mu_tot_mas_yr / sample_star["parallax"]))
    v_rad_km_s = float(sample_star["radial_velocity"])

    # 4. The trouble with parallax
    n_negative = int((df["parallax"] < 0).sum())
    n_missing = int(df["parallax"].isna().sum())
    n_smaller_than_err = int((df["parallax"] < df["parallax_error"]).sum())

    lines = [
        "Gaia DR3 Stellar Measurements Summary",
        "=====================================",
        "",
        "1. Nearest star in the file (largest positive parallax):",
        f"   source_id      : {int(nearest['source_id'])}",
        f"   parallax       : {nearest['parallax']:.6f} mas (error: {nearest['parallax_error']:.6f} mas)",
        f"   distance (pc)  : {nearest_dist_pc:.4f} pc",
        f"   distance (ly)  : {nearest_dist_ly:.4f} ly",
        "",
        "2. Typical star (distance corresponding to the median parallax):",
        f"   median parallax: {median_plx_mas:.6f} mas",
        f"   distance (pc)  : {median_dist_pc:.2f} pc",
        f"   distance (ly)  : {median_dist_ly:.2f} ly",
        "",
        "3. Speed across the sky (example star with good parallax and ruwe < 1.4):",
        f"   source_id          : {int(sample_star['source_id'])}",
        f"   parallax           : {sample_star['parallax']:.4f} +/- {sample_star['parallax_error']:.4f} mas (d = {sample_dist_pc:.2f} pc)",
        f"   pmra, pmdec        : {sample_star['pmra']:.4f}, {sample_star['pmdec']:.4f} mas/yr",
        f"   total proper motion: {mu_tot_mas_yr:.4f} mas/yr",
        f"   transverse speed   : {v_trans_km_s:.4f} km/s (across the sky)",
        f"   radial_velocity    : {v_rad_km_s:.4f} km/s (along the line of sight)",
        "",
        "4. The trouble with parallax:",
        f"   negative parallax (parallax < 0)                 : {n_negative}",
        f"   missing parallax (NaN / none at all)             : {n_missing}",
        f"   parallax smaller than error (parallax < error)   : {n_smaller_than_err}",
        "",
        "Why you cannot just take distance = 1 / parallax for every star:",
        "First, Gaia parallaxes are reported in milliarcseconds (mas), not arcseconds,",
        "so even when inversion applies, d [pc] = 1000 / parallax [mas], not 1 / parallax.",
        "Second, stars with missing parallaxes have no value to invert, and stars with",
        "negative or zero parallaxes would produce unphysical negative or infinite distances.",
        "Negative measured parallaxes happen because distant stars have tiny true parallaxes",
        "and measurement noise can scatter the measured value below zero. Finally, whenever",
        "parallax is comparable to or smaller than parallax_error (low signal-to-noise),",
        "inverting 1/parallax is statistically biased and yields huge, asymmetric distance errors.",
    ]

    output_text = "\n".join(lines) + "\n"
    out_path.write_text(output_text, encoding="utf-8")
    print(output_text)


if __name__ == "__main__":
    main()
