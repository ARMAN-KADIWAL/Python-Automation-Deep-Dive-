# Lab 05 — Automating Linux Process Management

## Purpose

Find processes, inspect PIDs, terminate processes and monitor CPU and memory usage with logging and error handling.

## Topics

- process discovery
- PID and signals
- process monitoring

## Files

| File | Purpose |
|---|---|
| [`proc_auto.py`](proc_auto.py) | Initial Linux process filtering example |

## Run

```bash
python3 proc_auto.py
```

## Source guide

The complete uploaded lab handout, including objectives, task instructions, examples and expected outputs, is preserved in [`LAB_GUIDE.md`](LAB_GUIDE.md).

## Source completeness note

The handout includes a runnable initial process-filtering script. Its final consolidated `ProcessManager` code block is truncated mid-expression (`return self.`), so that incomplete block has not been represented as a finished executable script.

## Verification

Python files in this folder were checked for syntax with `py_compile`. That check does not execute network requests, privileged Linux administration actions, scheduled jobs or database workflows. The original Al Nafi cloud environment has not been independently verified.
