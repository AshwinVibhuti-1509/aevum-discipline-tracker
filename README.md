# AEVUM

![Project illustration](docs/media/banner.svg)

**A small Python CLI for recording study and coding sessions.**

Python · Terminal · Learning project

AEVUM is an early programming exercise in multi-day input, aggregation and reporting. It records coding hours, study hours, optional workout completion and a self-reported energy level, then produces a session summary.

## Run

```bash
python main.py
```

Enter a positive number of days, then supply the requested daily entries. The summary reports totals and the highest and lowest computed scores.

## Implementation

The single-file program uses loops, lists, conditional logic, arithmetic and basic aggregation. No external packages are required.

## Limitations

The current version is intentionally small: input validation is limited, entries are held in memory, and invalid or zero-day inputs can fail. The existing scoring formula is a toy programming exercise, not a measure of personal worth, health or productivity. Rest and breaks are not failures.

This repository preserves an early Python learning milestone rather than claiming to be a complete analytics application.
