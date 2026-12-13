# Python Automation Deep Dive

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-Automation-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img alt="Linux" src="https://img.shields.io/badge/Platform-Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" />
  <img alt="Learning" src="https://img.shields.io/badge/Status-In_Progress-1F6FEB?style=for-the-badge" />
</p>

A practical portfolio of Python automation labs covering command-line scripting, file operations, Linux administration, process management and web scraping. The repository separates each lab into its own folder and preserves the supplied lab guide alongside runnable examples where complete code was provided.

## Lab index

| Lab | Topics | Folder |
|---|---|---|
| 01 — Getting Started with Python for Automation | Python basics, CLI arguments, script execution | [Lab 1](Lab%201/) |
| 02 — Automating File Operations with Python | Filesystem operations, file creation and deletion | [Lab 2](Lab%202/) |
| 03 — Automating System Commands with Python | subprocess, logging, CLI arguments | [Lab 3](Lab%203/) |
| 04 — Introduction to System Administration Automation | Linux user management, system file parsing, logging | [Lab 4](Lab%204/) |
| 05 — Automating Linux Process Management | Process discovery, PIDs, signals and monitoring | [Lab 5](Lab%205/) |
| 06 — Introduction to Web Scraping with Python | requests, BeautifulSoup, link extraction | [Lab 6](Lab%206/) |
| 07 — Automating Data Extraction and Storage | Web scraping, pagination, CSV storage and analysis | [Lab 7](Lab%207/) |
| 08 — Case Study: Building a News Scraper | News scraping, CSV and SQLite, scheduling | [Lab 8](Lab%208/) |

## Quick start

```bash
git clone https://github.com/ARMAN-KADIWAL/Python-Automation-Deep-Dive-.git
cd Python-Automation-Deep-Dive-
cd "Lab 6"
python3 -m pip install -r requirements.txt
python3 basic_scraper.py https://example.com
```

Each lab folder contains a concise `README.md` and the complete uploaded source handout as `LAB_GUIDE.md`. Runnable code files are included where the supplied handout contains a complete script. Incomplete final code blocks are documented rather than represented as finished programs.

## Notes

- Lab guides retain the uploaded content and task sequence.
- CSV files, SQLite databases, logs, backups and Python cache files are excluded from version control.
- Web scraping examples are educational. Follow each site's terms, robots policy and rate limits.
- Administrative and process-management examples can affect a Linux host. Review scripts before running and use disposable lab environments for privileged tasks.
- Syntax checks do not confirm behavior in the Al Nafi environment.
