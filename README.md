# Comb sort · a reproducible Python benchmark

**Academic project** · [Original assignment in Russian](docs/assignment.ru.txt) · [Measured data](docs/benchmark.csv)

How much work does comb sort perform on 100 arrays of different sizes?
I implemented the sort, counted comparisons and measured elapsed time.
The experiment separates algorithm work from reading data and checking the answer.

## Run the experiment

Python 3.11+ and its standard library are sufficient. Start in the repository root.

```bash
python3 -m unittest -v
python3 main.py --output runs/original.csv
python3 main.py --generate runs/sample --seed 42 --output runs/sample.csv
```

The first benchmark reads the [100 committed arrays](data). The second
generates 100 more, each with 100–10,000 integers in the range −10,000 to
10,000. Pick unused paths on each run. Both commands refuse to overwrite
outputs, and importing [main.py](main.py) does not start an experiment.

## Method

```text
read file ──→ copy input ──→ [start clock → comb_sort → stop clock]
                  ↑                         │
                  └── repeat after checking against sorted()
                                            ↓
                             record median and input digest
```

The gap starts at the input length and shrinks by a factor of 1.3, rounded
down to at least one. The loop ends after a gap-one pass without swaps.
Each comparison of array values counts once, regardless of whether it
leads to a swap. Counts include the final pass. Timing uses
`perf_counter_ns()` around the instrumented algorithm, excluding file I/O,
input copying, verification and CSV writing.

## Results on the committed inputs

All 100 arrays matched Python's `sorted()` on each of three repetitions.
The stored runs used CPython 3.11 on macOS arm64. These are local timings,
sensitive to hardware and system load. Use comparison counts for repeatable
checks on the same inputs.

| Across 100 files | Minimum | Median | Maximum |
|---|---:|---:|---:|
| Elements | 199 | 4,874.5 | 9,939 |
| Value comparisons | 3,145 | 145,576.5 | 351,625 |
| Per-file median, milliseconds | 0.089 | 5.108 | 12.473 |

Each CSV row includes the filename, size, comparison count, median in
nanoseconds, repetition count, SHA-256 of the input bytes and generation
seed if known. For instance, `data_1.txt` contains 4,103 numbers and requires
113,570 comparisons. Use `--repeats 5` to change the number of trials.

The [original measurements](docs/original-results.txt) are retained for
provenance. Their sizes do not match the stored files in numeric order.
The original script regenerated random data on startup. The current report
was measured afresh. [Tests](test_comb_sort.py) cover small arrays, duplicate
values, comparison counts, deterministic generation and input preservation.
