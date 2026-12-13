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
