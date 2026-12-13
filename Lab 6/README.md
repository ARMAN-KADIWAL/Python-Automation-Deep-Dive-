# Lab 06 — Introduction to Web Scraping with Python

## Purpose

Fetch HTML using requests, parse links with BeautifulSoup, save results, summarize links and process multiple URLs.

## Topics

- requests
- BeautifulSoup
- link extraction and reporting

## Files

| File | Purpose |
|---|---|
| [`basic_scraper.py`](basic_scraper.py) | Fetch HTML and extract hyperlinks |
| [`batch_scraper.py`](batch_scraper.py) | Run the basic scraper against multiple URLs |
| [`link_summary.py`](link_summary.py) | Summarize extracted link schemes |
| [`requirements.txt`](requirements.txt) | Python dependencies for this lab |

## Run

```bash
python3 -m pip install -r requirements.txt
python3 basic_scraper.py https://example.com
python3 link_summary.py
python3 batch_scraper.py
```

## Source guide

The complete uploaded lab handout, including objectives, task instructions, examples and expected outputs, is preserved in [`LAB_GUIDE.md`](LAB_GUIDE.md).

## Verification

Python files in this folder were checked for syntax with `py_compile`. That check does not execute network requests, privileged Linux administration actions, scheduled jobs or database workflows. The original Al Nafi cloud environment has not been independently verified.
