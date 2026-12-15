"""Download the required Gaia DR3 stellar subset into data/gaia_physics1.csv."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import time
import requests

TAP_SYNC_URL = "https://gea.esac.esa.int/tap-server/tap/sync"

COLUMNS = [
    "source_id",
    "ra",
    "dec",
    "l",
    "b",
    "parallax",
    "parallax_error",
    "pmra",
    "pmra_error",
    "pmdec",
    "pmdec_error",
    "radial_velocity",
    "radial_velocity_error",
    "phot_g_mean_mag",
    "bp_rp",
    "ruwe",
]

MAX_RANDOM_INDEX = 2_400_000
SLICE_SIZE = 100_000


def fetch_slice(low: int | None, high: int) -> tuple[str, list[str]]:
    """Fetch one random_index slice from ESA Gaia TAP, bisecting on timeout."""
    if low is None:
        cond = f"random_index < {high}"
    else:
        cond = f"random_index >= {low} AND random_index < {high}"

    query = f"""
    SELECT {', '.join(COLUMNS)}
    FROM gaiadr3.gaia_source
    WHERE radial_velocity IS NOT NULL
      AND {cond}
    """.strip()

    payload = {
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "MAXREC": "100000",
        "QUERY": query,
    }

    for attempt in range(3):
        try:
            response = requests.post(TAP_SYNC_URL, data=payload, timeout=90)
            if response.status_code in (408, 429, 500, 502, 503, 504):
                raise requests.HTTPError(
                    f"HTTP {response.status_code}", response=response
                )
            response.raise_for_status()
            lines = response.text.splitlines()
            if not lines:
                raise RuntimeError(f"Empty response for slice ({low}, {high})")
            return lines[0], lines[1:]
        except (requests.RequestException, RuntimeError):
            if attempt == 2 and (high - (0 if low is None else low)) > 20_000:
                mid = ((0 if low is None else low) + high) // 2
                h1, r1 = fetch_slice(low, mid)
                h2, r2 = fetch_slice(mid, high)
                if h1 != h2:
                    raise RuntimeError("Header mismatch during bisection")
                return h1, r1 + r2
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))

    raise RuntimeError(f"Failed to fetch slice ({low}, {high})")


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    out_path = repo_root / "data" / "gaia_physics1.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    edges = [None] + list(range(SLICE_SIZE, MAX_RANDOM_INDEX + 1, SLICE_SIZE))
    slices = list(zip(edges[:-1], edges[1:]))

    print(
        f"Querying ESA Gaia Archive TAP in {len(slices)} slices "
        f"(random_index < {MAX_RANDOM_INDEX:,})..."
    )

    results: dict[int, list[str]] = {}
    header: str | None = None

    with ThreadPoolExecutor(max_workers=6) as pool:
        future_to_idx = {
            pool.submit(fetch_slice, low, high): idx
            for idx, (low, high) in enumerate(slices)
        }
        for future in as_completed(future_to_idx):
            idx = future_to_idx[future]
            low, high = slices[idx]
            slice_header, rows = future.result()
            if header is None:
                header = slice_header
            elif slice_header != header:
                raise RuntimeError("Header mismatch across Gaia TAP slices")
            results[idx] = rows
            label = f"< {high}" if low is None else f"[{low}, {high})"
            print(f"  slice {idx + 1:2d}/{len(slices)} ({label}): {len(rows):,} rows")

    all_rows: list[str] = []
    for idx in range(len(slices)):
        all_rows.extend(results[idx])

    with out_path.open("w", encoding="utf-8", newline="\n") as f:
        assert header is not None
        f.write(header + "\n")
        for row in all_rows:
            f.write(row + "\n")

    print(f"Saved {len(all_rows):,} total rows to {out_path}")


if __name__ == "__main__":
    main()
