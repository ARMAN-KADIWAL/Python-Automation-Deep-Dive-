"""
Configuration file for the news scraper
"""

# Scraping configuration
SCRAPE_INTERVAL_MINUTES = 5
MAX_ARTICLES_PER_RUN = 30
REQUEST_TIMEOUT = 10

# File paths
CSV_FILE = 'news.csv'
DATABASE_FILE = 'news.db'
LOG_FILE = 'scraper.log'

# Request headers
USER_AGENT = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'

# Target website
BASE_URL = 'https://news.ycombinator.com'

# Logging configuration
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
LOG_DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
