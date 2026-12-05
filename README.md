# inference-engine

Learning MLOps & inference engineering in public: 1 hour a day, 24 weeks (Dec 2026 → May 2027).
Daily notes are in [LOG.md](LOG.md).

## Structure

Each week gets its own folder with its code, tests and a recall quiz.

```
weeks/
  week01_python/   uv, type hints, dataclasses, asyncio, NumPy
LOG.md             3 lines a day: did · broke · next
```

## Results

| Week | Topic | Result |
|---|---|---|
| 1 | Python for engineers | NumPy 65× faster than a Python loop on 1M ints (38.5 ms vs 0.6 ms) |

## Run

```bash
uv sync
uv run pytest
uv run python weeks/week01_python/numpy_speed.py
```
