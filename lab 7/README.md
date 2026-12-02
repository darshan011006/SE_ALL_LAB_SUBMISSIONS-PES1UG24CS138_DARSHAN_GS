# Lab 7: Fuzz Testing with Hypothesis (Cloud Storage Tier)

Property-based fuzz tests used to find and fix input validation bugs in `processor.py`.

## Functions tested

| Function | Purpose | Example input |
|---|---|---|
| `parse_storage_quota` | Converts a quota to GB | `500MB` |
| `compute_compression_ratio` | Raw bytes divided by compressed bytes | `1024:256` |
| `lookup_bandwidth_tier_rate` | Egress rate per GB for a tier | `HOT_TIER` |

## Fixes

Invalid input now returns a message starting with `Error:` instead of crashing. The fixes cover wrong input types, oversized input, malformed or unsupported quotas, malformed, negative or non-finite byte counts, division by zero, and unknown tiers.

All 10 tests pass.

## Run

```bash
python3 -m venv .venv
.venv/bin/pip install pytest hypothesis
.venv/bin/pytest -v test_processor.py
```

## Files

- [Fixed program](processor.py)
- [Fuzz tests](test_processor.py)
- [Lab report](Lab7_PES1UG24CS138_DarshanGS.pdf)
- [Student handout](Lab_7_FuzzTesting.pdf)
- [Repository assignment list](Lab-6-7-Repo-Assignment-%20C-Sec.pdf)
