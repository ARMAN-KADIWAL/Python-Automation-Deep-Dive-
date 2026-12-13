# Lab 8: Case Study – Building a News Scraper

## Objectives

By the end of this lab, students will be able to:

- Apply web scraping techniques to extract real-world data from news websites
- Store scraped data in multiple formats including CSV files and SQLite databases
- Implement automated scheduling for periodic data collection
- Create comprehensive logging systems for monitoring scraper performance
- Build a complete end-to-end data collection pipeline using Python

## Prerequisites

Before starting this lab, students should have:

- Basic understanding of Python programming (variables, functions, loops)
- Familiarity with HTML structure and CSS selectors
- Knowledge of file operations in Python
- Understanding of basic database concepts
- Experience with command-line operations in Linux

## Ready-to-Use Cloud Machines

Al Nafi provides Linux-based cloud machines for this lab. Simply click **Start Lab** to access your pre-configured environment. No need to build your own virtual machine or install additional software - everything is ready to use.

## Lab Environment Setup

Your cloud machine comes pre-installed with:

- Python 3.8+
- Required Python libraries
- SQLite database engine
- Text editors (nano, vim)
- All necessary development tools

## Task 1: Creating the Basic News Scraper

### Subtask 1.1: Install Required Libraries

First, let's install the necessary Python libraries for our news scraper.

```bash
pip3 install requests beautifulsoup4 schedule

```

### Subtask 1.2: Create the Project Directory

Create a dedicated directory for our news scraper project:

```bash
mkdir news_scraper_project
cd news_scraper_project

```

### Subtask 1.3: Write the Basic Scraper Script

Create the main scraper file:

```bash
nano news_scraper.py

```

Add the following code to create a basic news scraper:

```python
#!/usr/bin/env python3
"""
News Scraper for Hacker News
Scrapes latest headlines and links from news.ycombinator.com
"""

import requests
from bs4 import BeautifulSoup
import csv
import sqlite3
import schedule
import time
import logging
from datetime import datetime
import os

class NewsScraper:
    def __init__(self):
        self.base_url = "https://news.ycombinator.com"
        self.setup_logging()
        self.setup_database()
    
    def setup_logging(self):
        """Configure logging for the scraper"""
        logging.basicConfig(
            filename='scraper.log',
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        self.logger = logging.getLogger(__name__)
    
    def setup_database(self):
        """Create SQLite database and table if they don't exist"""
        try:
            conn = sqlite3.connect('news.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS news_articles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    url TEXT NOT NULL,
                    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
            conn.close()
            self.logger.info("Database setup completed successfully")
        except Exception as e:
            self.logger.error(f"Database setup failed: {str(e)}")
    
    def scrape_news(self):
        """Scrape news headlines and URLs from Hacker News"""
        try:
            self.logger.info("Starting news scraping process")
            
            # Send GET request to the website
            headers = {
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(self.base_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            # Parse HTML content
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find all story titles and links
            stories = []
            story_links = soup.find_all('span', class_='titleline')
            
            for story_link in story_links[:30]:  # Get top 30 stories
                title_element = story_link.find('a')
                if title_element:
                    title = title_element.get_text().strip()
                    url = title_element.get('href', '')
                    
                    # Handle relative URLs
                    if url.startswith('item?'):
                        url = f"{self.base_url}/{url}"
                    
                    stories.append({
                        'title': title,
                        'url': url,
                        'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
            
            self.logger.info(f"Successfully scraped {len(stories)} news articles")
            return stories
            
        except requests.RequestException as e:
            self.logger.error(f"Request failed: {str(e)}")
            return []
        except Exception as e:
            self.logger.error(f"Scraping failed: {str(e)}")
            return []
    
    def save_to_csv(self, stories):
        """Save scraped stories to CSV file"""
        try:
            file_exists = os.path.exists('news.csv')
            
            with open('news.csv', 'a', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['title', 'url', 'scraped_at']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Write header only if file is new
                if not file_exists:
                    writer.writeheader()
                
                # Write all stories
                for story in stories:
                    writer.writerow(story)
            
            self.logger.info(f"Saved {len(stories)} articles to CSV file")
            
        except Exception as e:
            self.logger.error(f"Failed to save to CSV: {str(e)}")
    
    def save_to_database(self, stories):
        """Save scraped stories to SQLite database"""
        try:
            conn = sqlite3.connect('news.db')
            cursor = conn.cursor()
            
            for story in stories:
                cursor.execute('''
                    INSERT INTO news_articles (title, url, scraped_at)
                    VALUES (?, ?, ?)
                ''', (story['title'], story['url'], story['scraped_at']))
            
            conn.commit()
            conn.close()
            
            self.logger.info(f"Saved {len(stories)} articles to database")
            
        except Exception as e:
            self.logger.error(f"Failed to save to database: {str(e)}")
    
    def run_scraper(self):
        """Main method to run the complete scraping process"""
        self.logger.info("=" * 50)
        self.logger.info("Starting scheduled scraping run")
        
        # Scrape news articles
        stories = self.scrape_news()
        
        if stories:
            # Save to CSV
            self.save_to_csv(stories)
            
            # Save to database
            self.save_to_database(stories)
            
            print(f"Successfully scraped and saved {len(stories)} articles")
            self.logger.info(f"Scraping run completed successfully - {len(stories)} articles processed")
        else:
            print("No articles were scraped")
            self.logger.warning("Scraping run completed with no articles")
        
        self.logger.info("Scraping run finished")

def main():
    """Main function to run the scraper"""
    scraper = NewsScraper()
    
    print("News Scraper Started")
    print("Press Ctrl+C to stop the scraper")
    
    # Schedule the scraper to run every 5 minutes
    schedule.every(5).minutes.do(scraper.run_scraper)
    
    # Run once immediately
    scraper.run_scraper()
    
    # Keep the script running and check for scheduled tasks
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nScraper stopped by user")
        scraper.logger.info("Scraper stopped by user")

if __name__ == "__main__":
    main()

```

Save the file by pressing **Ctrl+X**, then **Y**, then **Enter**.

### Subtask 1.4: Make the Script Executable

Make the script executable:

```bash
chmod +x news_scraper.py

```

## Task 2: Testing the Basic Scraper

### Subtask 2.1: Run the Scraper Once

Test the scraper by running it once:

```bash
python3 news_scraper.py

```

The script will start and immediately perform one scraping run, then continue running and scraping every 5 minutes.

### Subtask 2.2: Stop the Scraper

To stop the scraper after testing, press **Ctrl+C**.

### Subtask 2.3: Verify CSV Output

Check if the CSV file was created and contains data:

```bash
ls -la news.csv
head -10 news.csv

```

### Subtask 2.4: Verify Database Output

Check if the SQLite database was created:

```bash
ls -la news.db

```

Query the database to see the scraped data:

```bash
sqlite3 news.db "SELECT COUNT(*) FROM news_articles;"
sqlite3 news.db "SELECT title, url FROM news_articles LIMIT 5;"

```

### Subtask 2.5: Check Log File

Verify that logging is working:

```bash
ls -la scraper.log
tail -20 scraper.log

```

## Task 3: Creating a Manual Test Script

### Subtask 3.1: Create a Test Script

Create a separate script to test individual components:

```bash
nano test_scraper.py

```

Add the following test code:

```python
#!/usr/bin/env python3
"""
Test script for the news scraper
"""

from news_scraper import NewsScraper
import sqlite3

def test_scraper():
    """Test the scraper functionality"""
    print("Testing News Scraper...")
    
    # Create scraper instance
    scraper = NewsScraper()
    
    # Test scraping
    print("1. Testing web scraping...")
    stories = scraper.scrape_news()
    print(f"   Scraped {len(stories)} articles")
    
    if stories:
        print("   Sample article:")
        print(f"   Title: {stories[0]['title']}")
        print(f"   URL: {stories[0]['url']}")
        
        # Test CSV saving
        print("2. Testing CSV save...")
        scraper.save_to_csv(stories[:5])  # Save only first 5 for testing
        print("   CSV save completed")
        
        # Test database saving
        print("3. Testing database save...")
        scraper.save_to_database(stories[:5])  # Save only first 5 for testing
        print("   Database save completed")
        
        # Verify database content
        print("4. Verifying database content...")
        conn = sqlite3.connect('news.db')
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM news_articles")
        count = cursor.fetchone()[0]
        print(f"   Total articles in database: {count}")
        conn.close()
        
    print("Test completed successfully!")

if __name__ == "__main__":
    test_scraper()

```

### Subtask 3.2: Run the Test Script

```bash
python3 test_scraper.py

```

## Task 4: Creating a Data Viewer Script

### Subtask 4.1: Create a Viewer Script

Create a script to view the collected data:

```bash
nano view_data.py

```

Add the following code:

```python
#!/usr/bin/env python3
"""
Data viewer for the news scraper
"""

import sqlite3
import csv
from datetime import datetime

def view_csv_data():
    """Display data from CSV file"""
    print("=" * 60)
    print("CSV DATA")
    print("=" * 60)
    
    try:
        with open('news.csv', 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            count = 0
            for row in reader:
                count += 1
                print(f"{count}. {row['title']}")
                print(f"   URL: {row['url']}")
                print(f"   Scraped: {row['scraped_at']}")
                print()
                
                if count >= 10:  # Show only first 10
                    break
            
            # Count total rows
            csvfile.seek(0)
            total_rows = sum(1 for row in csv.DictReader(csvfile))
            print(f"Total articles in CSV: {total_rows}")
            
    except FileNotFoundError:
        print("CSV file not found. Run the scraper first.")
    except Exception as e:
        print(f"Error reading CSV: {str(e)}")

def view_database_data():
    """Display data from SQLite database"""
    print("=" * 60)
    print("DATABASE DATA")
    print("=" * 60)
    
    try:
        conn = sqlite3.connect('news.db')
        cursor = conn.cursor()
        
        # Get total count
        cursor.execute("SELECT COUNT(*) FROM news_articles")
        total_count = cursor.fetchone()[0]
        print(f"Total articles in database: {total_count}")
        print()
        
        # Get recent articles
        cursor.execute("""
            SELECT title, url, scraped_at 
            FROM news_articles 
            ORDER BY scraped_at DESC 
            LIMIT 10
        """)
        
        articles = cursor.fetchall()
        
        for i, (title, url, scraped_at) in enumerate(articles, 1):
            print(f"{i}. {title}")
            print(f"   URL: {url}")
            print(f"   Scraped: {scraped_at}")
            print()
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"Database error: {str(e)}")
    except Exception as e:
        print(f"Error reading database: {str(e)}")

def view_log_data():
    """Display recent log entries"""
    print("=" * 60)
    print("RECENT LOG ENTRIES")
    print("=" * 60)
    
    try:
        with open('scraper.log', 'r') as logfile:
            lines = logfile.readlines()
            # Show last 20 lines
            for line in lines[-20:]:
                print(line.strip())
    except FileNotFoundError:
        print("Log file not found. Run the scraper first.")
    except Exception as e:
        print(f"Error reading log: {str(e)}")

def main():
    """Main function"""
    print("News Scraper Data Viewer")
    print("=" * 60)
    
    while True:
        print("\nChoose an option:")
        print("1. View CSV data")
        print("2. View database data")
        print("3. View log entries")
        print("4. View all")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            view_csv_data()
        elif choice == '2':
            view_database_data()
        elif choice == '3':
            view_log_data()
        elif choice == '4':
            view_csv_data()
            print()
            view_database_data()
            print()
            view_log_data()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

```

### Subtask 4.2: Run the Data Viewer

```bash
python3 view_data.py

```

## Task 5: Advanced Features and Configuration

### Subtask 5.1: Create a Configuration File

Create a configuration file for easy customization:

```bash
nano config.py

```

Add the following configuration:

```python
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

```

### Subtask 5.2: Create an Enhanced Scraper

Create an enhanced version that uses the configuration:

```bash
nano enhanced_scraper.py

```

Add the following enhanced code:

```python
#!/usr/bin/env python3
"""
Enhanced News Scraper with configuration support
"""

import requests
from bs4 import BeautifulSoup
import csv
import sqlite3
import schedule
import time
import logging
from datetime import datetime
import os
import sys
from config import *

class EnhancedNewsScraper:
    def __init__(self):
        self.base_url = BASE_URL
        self.setup_logging()
        self.setup_database()
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': USER_AGENT})
    
    def setup_logging(self):
        """Configure logging for the scraper"""
        logging.basicConfig(
            filename=LOG_FILE,
            level=getattr(logging, LOG_LEVEL),
            format=LOG_FORMAT,
            datefmt=LOG_DATE_FORMAT
        )
        self.logger = logging.getLogger(__name__)
        
        # Also log to console
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        formatter = logging.Formatter(LOG_FORMAT, LOG_DATE_FORMAT)
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
    
    def setup_database(self):
        """Create SQLite database and table if they don't exist"""
        try:
            conn = sqlite3.connect(DATABASE_FILE)
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS news_articles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    url TEXT NOT NULL,
                    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(title, url)
                )
            ''')
            
            conn.commit()
            conn.close()
            self.logger.info("Database setup completed successfully")
        except Exception as e:
            self.logger.error(f"Database setup failed: {str(e)}")
    
    def scrape_news(self):
        """Scrape news headlines and URLs from Hacker News"""
        try:
            self.logger.info("Starting news scraping process")
            
            response = self.session.get(self.base_url, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            stories = []
            story_links = soup.find_all('span', class_='titleline')
            
            for story_link in story_links[:MAX_ARTICLES_PER_RUN]:
                title_element = story_link.find('a')
                if title_element:
                    title = title_element.get_text().strip()
                    url = title_element.get('href', '')
                    
                    if url.startswith('item?'):
                        url = f"{self.base_url}/{url}"
                    
                    stories.append({
                        'title': title,
                        'url': url,
                        'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
            
            self.logger.info(f"Successfully scraped {len(stories)} news articles")
            return stories
            
        except requests.RequestException as e:
            self.logger.error(f"Request failed: {str(e)}")
            return []
        except Exception as e:
            self.logger.error(f"Scraping failed: {str(e)}")
            return []
    
    def save_to_csv(self, stories):
        """Save scraped stories to CSV file"""
        try:
            file_exists = os.path.exists(CSV_FILE)
            
            with open(CSV_FILE, 'a', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['title', 'url', 'scraped_at']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                if not file_exists:
                    writer.writeheader()
                
                for story in stories:
                    writer.writerow(story)
            
            self.logger.info(f"Saved {len(stories)} articles to CSV file")
            
        except Exception as e:
            self.logger.error(f"Failed to save to CSV: {str(e)}")
    
    def save_to_database(self, stories):
        """Save scraped stories to SQLite database"""
        try:
            conn = sqlite3.connect(DATABASE_FILE)
            cursor = conn.cursor()
            
            new_articles = 0
            for story in stories:
                try:
                    cursor.execute('''
                        INSERT INTO news_articles (title, url, scraped_at)
                        VALUES (?, ?, ?)
                    ''', (story['title'], story['url'], story['scraped_at']))
                    new_articles += 1
                except sqlite3.IntegrityError:
                    # Article already exists, skip it
                    pass
            
            conn.commit()
            conn.close()
            
            self.logger.info(f"Saved {new_articles} new articles to database")
            
        except Exception as e:
            self.logger.error(f"Failed to save to database: {str(e)}")
    
    def get_stats(self):
        """Get scraping statistics"""
        try:
            conn = sqlite3.connect(DATABASE_FILE)
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM news_articles")
            total_articles = cursor.fetchone()[0]
            
            cursor.execute("""
                SELECT COUNT(*) FROM news_articles 
                WHERE DATE(scraped_at) = DATE('now')
            """)
            today_articles = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'total_articles': total_articles,
                'today_articles': today_articles
            }
        except Exception as e:
            self.logger.error(f"Failed to get stats: {str(e)}")
            return {'total_articles': 0, 'today_articles': 0}
    
    def run_scraper(self):
        """Main method to run the complete scraping process"""
        self.logger.info("=" * 50)
        self.logger.info("Starting scheduled scraping run")
        
        stories = self.scrape_news()
        
        if stories:
            self.save_to_csv(stories)
            self.save_to_database(stories)
            
            stats = self.get_stats()
            print(f"Scraped {len(stories)} articles")
            print(f"Total articles in database: {stats['total_articles']}")
            print(f"Articles scraped today: {stats['today_articles']}")
            
            self.logger.info(f"Scraping run completed - {len(stories)} articles processed")
        else:
            print("No articles were scraped")
            self.logger.warning("Scraping run completed with no articles")
        
        self.logger.info("Scraping run finished")

def main():
    """Main function"""
    scraper = EnhancedNewsScraper()
    
    print(f"Enhanced News Scraper Started")
    print(f"Scraping interval: {SCRAPE_INTERVAL_MINUTES} minutes")
    print("Press Ctrl+C to stop the scraper")
    
    schedule.every(SCRAPE_INTERVAL_MINUTES).minutes.do(scraper.run_scraper)
    
    # Run once immediately
    scraper.run_scraper()
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nScraper stopped by user")
        scraper.logger.info("Scraper stopped by user")

if __name__ == "__main__":
    main()

```

## Task 6: Creating Management Scripts

### Subtask 6.1: Create a Startup Script

Create a script to easily start the scraper:

```bash
nano start_scraper.sh

```

Add the following bash script:

```bash
#!/bin/bash

echo "Starting News Scraper..."
echo "========================"

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3."
    exit 1
fi

# Check if required files exist
if [ ! -f "enhanced_scraper.py" ]; then
    echo "enhanced_scraper.py not found. Please ensure the file exists."
    exit 1
fi

if [ ! -f "config.py" ]; then
    echo "config.py not found. Please ensure the file exists."
    exit 1
fi

# Start the scraper
echo "Starting the enhanced news scraper..."
python3 enhanced_scraper.py

```

Make it executable:

```bash
chmod +x start_scraper.sh

```

### Subtask 6.2: Create a Status Script

Create a script to check the scraper status:

```bash
nano check_status.py

```

Add the following code:

```python
#!/usr/bin/env python3
"""
Status checker for the news scraper
"""

import os
import sqlite3
from datetime import datetime, timedelta
from config import *

def check_files():
    """Check if all required files exist"""
    print("File Status:")
    print("-" * 40)
    
    files_to_check = [
        ('CSV File', CSV_FILE),
        ('Database File', DATABASE_FILE),
        ('Log File', LOG_FILE),
        ('Config File', 'config.py'),
        ('Main Scraper', 'enhanced_scraper.py')
    ]
    
    all_files_exist = True
    for name, filename in files_to_check:
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"✓ {name}: {filename} ({size} bytes)")
        else:
            print(f"✗ {name}: {filename} (NOT FOUND)")
            all_files_exist = False
    
    return all_files_exist

def check_database():
    """Check database status and recent activity"""
    print("\nDatabase Status:")
    print("-" * 40)
    
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        
        # Total articles
        cursor.execute("SELECT COUNT(*) FROM news_articles")
        total_count = cursor.fetchone()[0]
        print(f"Total articles: {total_count}")
        
        # Articles from last 24 hours
        cursor.execute("""
            SELECT COUNT(*) FROM news_articles 
            WHERE scraped_at > datetime('now', '-24 hours')
        """)
        recent_count = cursor.fetchone()[0]
        print(f"Articles in last 24 hours: {recent_count}")
        
        # Most recent article
        cursor.execute("""
            SELECT title, scraped_at FROM news_articles 
            ORDER BY scraped_at DESC LIMIT 1
        """)
        result = cursor.fetchone()
        if result:
            title, scraped_at = result
            print(f"Most recent article: {title[:50]}...")
            print(f"Scraped at: {scraped_at}")
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"Database error: {str(e)}")
    except Exception as e:
        print(f"Error checking database: {str(e)}")

def check_logs():
    """Check recent log activity"""
    print("\nLog Status:")
    print("-" * 40)
    
    try:
        if os.path.exists(LOG_FILE):
            # Get file size and modification time
            size = os.path.getsize(LOG_FILE)
            mtime = os.path.getmtime(LOG_FILE)
            mod_time = datetime.fromtimestamp(mtime)
            
            print(f"Log file size: {size} bytes")
            print(f"Last modified: {mod_time}")
            
            # Show last few log entries
            with open(LOG_FILE, 'r') as logfile:
                lines = logfile.readlines()
                if lines:
                    print("\nRecent log entries:")
                    for line in lines[-5:]:
                        print(f"  {line.strip()}")
                else:
                    print("Log file is empty")
        else:
            print("Log file not found")
            
    except Exception as e:
        print(f"Error checking logs: {str(e)}")

def main():
    """Main function"""
    print("News Scraper Status Check")
    print("=" * 50)
    print(f"Timestamp: {datetime.now()}")
    print()
    
    # Check all components
    files_ok = check_files()