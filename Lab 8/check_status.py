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
