# Lab 08 — Case Study: Building a News Scraper

## Purpose

Build a Hacker News scraper with CSV and SQLite storage, scheduling, logging, configuration, data viewing and status checks.

## Topics

- news scraping
- CSV and SQLite
- scheduled collection

## Files

| File | Purpose |
|---|---|
| [`check_status.py`](check_status.py) | Check files, database and log status |
| [`config.py`](config.py) | News scraper configuration |
| [`enhanced_scraper.py`](enhanced_scraper.py) | Enhanced scraper implementation |
| [`news_scraper.py`](news_scraper.py) | Basic Hacker News scraper |
| [`requirements.txt`](requirements.txt) | Python dependencies for this lab |
| [`start_scraper.sh`](start_scraper.sh) | Start the enhanced news scraper |
| [`test_scraper.py`](test_scraper.py) | Scraper test script |
| [`view_data.py`](view_data.py) | View CSV, database and log data |

## Run

```bash
python3 -m pip install -r requirements.txt
python3 news_scraper.py
python3 view_data.py
python3 check_status.py
./start_scraper.sh
```

## Source guide

The complete uploaded lab handout, including objectives, task instructions, examples and expected outputs, is preserved in [`LAB_GUIDE.md`](LAB_GUIDE.md).

## Verification

Python files in this folder were checked for syntax with `py_compile`. That check does not execute network requests, privileged Linux administration actions, scheduled jobs or database workflows. The original Al Nafi cloud environment has not been independently verified.
