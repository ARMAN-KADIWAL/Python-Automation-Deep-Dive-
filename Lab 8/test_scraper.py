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
