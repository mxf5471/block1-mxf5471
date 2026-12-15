"""Summarize row count, columns, summary statistics, and missing values for data/gaia_physics1.csv."""

from pathlib import Path
import sys

# Avoid shadowing stdlib `numbers` with block2/numbers.py when run as a script.
sys.path = [p for p in sys.path if Path(p or ".").resolve() != Path(__file__).resolve().parent]

import pandas as pd


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    data_path = repo_root / "data" / "gaia_physics1.csv"
    out_path = repo_root / "block2" / "explore_output.txt"

    df = pd.read_csv(data_path)

    lines: list[str] = []
    lines.append(f"File: {data_path.relative_to(repo_root)}")
    lines.append(f"Number of stars (rows): {len(df)}")
    lines.append(f"Number of columns: {len(df.columns)}")
    lines.append("")
    lines.append("Columns:")
    for idx, col in enumerate(df.columns, start=1):
        lines.append(f"  {idx:2d}. {col}")

    lines.append("")
    lines.append("Numerical Column Summary:")
    lines.append(
        f"{'Column':<24} {'Missing':>8} {'Min':>22} {'Median':>22} {'Max':>22}"
    )
    lines.append("-" * 102)

    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        series = df[col]
        missing = int(series.isna().sum())
        col_min = series.min()
        col_med = series.median()
        col_max = series.max()

        if col == "source_id":
            min_str = f"{int(col_min)}"
            med_str = f"{col_med:.1f}"
            max_str = f"{int(col_max)}"
        else:
            min_str = f"{col_min:.6g}"
            med_str = f"{col_med:.6g}"
            max_str = f"{col_max:.6g}"

        lines.append(
            f"{col:<24} {missing:>8d} {min_str:>22} {med_str:>22} {max_str:>22}"
        )

    output_text = "\n".join(lines) + "\n"
    out_path.write_text(output_text, encoding="utf-8")
    print(output_text)


if __name__ == "__main__":
    main()
