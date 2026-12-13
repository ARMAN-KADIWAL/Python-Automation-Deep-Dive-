# Lab 07 — Automating Data Extraction and Storage

## Purpose

Scrape book data, handle pagination and errors, store results in CSV and analyze extracted records.

## Topics

- web scraping
- pagination
- CSV storage and analysis

## Files

| File | Purpose |
|---|---|
| [`analyze_data.py`](analyze_data.py) | Analyze extracted CSV data |
| [`data_scraper.py`](data_scraper.py) | Scrape book titles, prices and availability |
| [`enhanced_scraper.py`](enhanced_scraper.py) | Enhanced scraper implementation |
| [`requirements.txt`](requirements.txt) | Python dependencies for this lab |
| [`test_error_handling.py`](test_error_handling.py) | Exercise scraper error-handling paths |

## Run

```bash
python3 -m pip install -r requirements.txt
python3 data_scraper.py
python3 enhanced_scraper.py
python3 analyze_data.py
python3 test_error_handling.py
```

## Source guide

The complete uploaded lab handout, including objectives, task instructions, examples and expected outputs, is preserved in [`LAB_GUIDE.md`](LAB_GUIDE.md).

## Source completeness note

The master `automate_scraping.py` example at the end of the handout is truncated inside a CSV filename check, so it is preserved only in `LAB_GUIDE.md` and is not marked as runnable.

## Verification

Python files in this folder were checked for syntax with `py_compile`. That check does not execute network requests, privileged Linux administration actions, scheduled jobs or database workflows. The original Al Nafi cloud environment has not been independently verified.
