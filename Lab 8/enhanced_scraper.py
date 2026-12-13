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
