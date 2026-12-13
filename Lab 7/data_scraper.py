#!/usr/bin/env python3
"""
Data Scraper for Books to Scrape Website
Extracts book titles and prices from books.toscrape.com
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
import sys
from urllib.parse import urljoin, urlparse

class BookScraper:
    def __init__(self, base_url="http://books.toscrape.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
        self.books_data = []
    
    def get_page_content(self, url):
        """
        Fetch page content with error handling
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.content
        except requests.exceptions.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def extract_book_data(self, soup):
        """
        Extract book information from a single page
        """
        books = soup.find_all('article', class_='product_pod')
        page_books = []
        
        for book in books:
            try:
                # Extract title
                title_element = book.find('h3').find('a')
                title = title_element.get('title', 'N/A')
                
                # Extract price
                price_element = book.find('p', class_='price_color')
                price = price_element.text.strip() if price_element else 'N/A'
                
                # Extract availability
                availability_element = book.find('p', class_='instock availability')
                availability = availability_element.text.strip() if availability_element else 'N/A'
                
                # Extract rating
                rating_element = book.find('p', class_='star-rating')
                rating = rating_element.get('class')[1] if rating_element else 'N/A'
                
                book_data = {
                    'title': title,
                    'price': price,
                    'availability': availability,
                    'rating': rating
                }
                
                page_books.append(book_data)
                print(f"Extracted: {title[:50]}... - {price}")
                
            except Exception as e:
                print(f"Error extracting book data: {e}")
                continue
        
        return page_books
    
    def scrape_single_page(self, url=None):
        """
        Scrape books from a single page
        """
        if url is None:
            url = self.base_url
        
        print(f"Scraping page: {url}")
        content = self.get_page_content(url)
        
        if content is None:
            return []
        
        soup = BeautifulSoup(content, 'html.parser')
        return self.extract_book_data(soup)
    
    def get_next_page_url(self, soup, current_url):
        """
        Find the URL of the next page
        """
        try:
            next_link = soup.find('li', class_='next')
            if next_link:
                next_href = next_link.find('a')['href']
                return urljoin(current_url, next_href)
            return None
        except Exception as e:
            print(f"Error finding next page: {e}")
            return None
    
    def scrape_multiple_pages(self, max_pages=5):
        """
        Scrape books from multiple pages
        """
        current_url = self.base_url
        page_count = 0
        
        while current_url and page_count < max_pages:
            print(f"\n--- Scraping Page {page_count + 1} ---")
            
            # Get page content
            content = self.get_page_content(current_url)
            if content is None:
                break
            
            soup = BeautifulSoup(content, 'html.parser')
            
            # Extract books from current page
            page_books = self.extract_book_data(soup)
            self.books_data.extend(page_books)
            
            # Find next page URL
            current_url = self.get_next_page_url(soup, current_url)
            page_count += 1
            
            # Be respectful to the server
            time.sleep(1)
        
        print(f"\nTotal books scraped: {len(self.books_data)}")
        return self.books_data
    
    def save_to_csv(self, filename='products.csv'):
        """
        Save scraped data to CSV file
        """
        if not self.books_data:
            print("No data to save!")
            return
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['title', 'price', 'availability', 'rating']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for book in self.books_data:
                    writer.writerow(book)
            
            print(f"Data saved to {filename}")
            print(f"Total records: {len(self.books_data)}")
            
        except Exception as e:
            print(f"Error saving to CSV: {e}")

def main():
    """
    Main function to run the scraper
    """
    print("Starting Book Scraper...")
    print("=" * 50)
    
    scraper = BookScraper()
    
    # Ask user for scraping preference
    print("Choose scraping option:")
    print("1. Scrape single page")
    print("2. Scrape multiple pages")
    
    try:
        choice = input("Enter your choice (1 or 2): ").strip()
        
        if choice == '1':
            books = scraper.scrape_single_page()
            scraper.books_data = books
        elif choice == '2':
            max_pages = input("Enter maximum pages to scrape (default 5): ").strip()
            max_pages = int(max_pages) if max_pages.isdigit() else 5
            scraper.scrape_multiple_pages(max_pages)
        else:
            print("Invalid choice. Scraping single page by default.")
            books = scraper.scrape_single_page()
            scraper.books_data = books
        
        # Save data to CSV
        scraper.save_to_csv()
        
        print("\nScraping completed successfully!")
        
    except KeyboardInterrupt:
        print("\nScraping interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
