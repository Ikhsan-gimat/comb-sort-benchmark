"""Comb sort experiment for the supplied datasets or a new, seeded collection."""

import argparse
import csv
from hashlib import sha256
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter_ns

DATA = Path(__file__).resolve().parent / "data"
COUNT = 100


def generate_test_files(directory, seed):
    """Create a new sample without overwriting an earlier run."""
    directory.mkdir(parents=True, exist_ok=False)
    rng = Random(seed)
    for i in range(1, COUNT + 1):
        size = rng.randint(100, 10_000)
        values = (str(rng.randint(-10_000, 10_000)) for _ in range(size))
        (directory / f"data_{i}.txt").write_text(" ".join(values), encoding="utf-8")


def comb_sort(arr):
    """Sort in place and count value comparisons, including the final pass."""
    gap = len(arr)
    swapped = True
    steps = 0
    while gap > 1 or swapped:
        gap = max(1, int(gap / 1.3))
        swapped = False
        for i in range(len(arr) - gap):
            steps += 1
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
    return arr, steps


def measure(path, repeats):
    # File I/O, list copies and the reference sort stay outside the timer.
    raw = path.read_bytes()
    values = list(map(int, raw.split()))
    expected = sorted(values)
    timings = []
    for _ in range(repeats):
        sample = values.copy()
        start = perf_counter_ns()
        result, steps = comb_sort(sample)
        timings.append(perf_counter_ns() - start)
        if result != expected:
            raise ValueError(f"Incorrect sort for {path.name}")
    return path.name, len(values), steps, median(timings), repeats, sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=Path, help="create a fresh input directory")
    parser.add_argument("--seed", type=int, help="required for --generate")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--output", type=Path, default=Path("results.csv"))
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error("--repeats must be positive")
    if (args.generate is None) != (args.seed is None):
        parser.error("use --generate and --seed together")
    if args.output.exists():
        parser.error("output already exists, choose another --output")
    directory = args.generate or DATA
    if args.generate:
        if directory.exists():
            parser.error("choose a new input directory")
        generate_test_files(directory, args.seed)
    rows = [measure(directory / f"data_{i}.txt", args.repeats)
            for i in range(1, COUNT + 1)]
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["file", "size", "comparisons", "median_ns", "repeats", "sha256", "seed"])
        for row in rows:
            writer.writerow([*row, args.seed])
    print(f"Verified {len(rows)} inputs. Wrote {args.output}")


if __name__ == "__main__":
    main()
