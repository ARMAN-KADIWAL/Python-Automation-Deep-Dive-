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
