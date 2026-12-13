#!/usr/bin/env python3
"""
Enhanced Data Scraper with Advanced Error Handling
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
import sys
import logging
from urllib.parse import urljoin
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)

class EnhancedBookScraper:
    def __init__(self, base_url="http://books.toscrape.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
        self.books_data = []
        self.failed_pages = []
        self.retry_count = 3
        self.delay = 1
    
    def get_page_content(self, url, retries=None):
        """
        Fetch page content with retry mechanism
        """
        if retries is None:
            retries = self.retry_count
        
        for attempt in range(retries):
            try:
                logging.info(f"Fetching {url} (attempt {attempt + 1})")
                response = self.session.get(url, timeout=15)
                response.raise_for_status()
                return response.content
            
            except requests.exceptions.Timeout:
                logging.warning(f"Timeout for {url} on attempt {attempt + 1}")
                if attempt < retries - 1:
                    time.sleep(self.delay * (attempt + 1))
                    continue
            
            except requests.exceptions.ConnectionError:
                logging.warning(f"Connection error for {url} on attempt {attempt + 1}")
                if attempt < retries - 1:
                    time.sleep(self.delay * (attempt + 1))
                    continue
            
            except requests.exceptions.HTTPError as e:
                logging.error(f"HTTP error for {url}: {e}")
                break
            
            except Exception as e:
                logging.error(f"Unexpected error for {url}: {e}")
                break
        
        logging.error(f"Failed to fetch {url} after {retries} attempts")
        self.failed_pages.append(url)
        return None
    
    def extract_book_data(self, soup, page_url):
        """
        Extract book information with enhanced error handling
        """
        books = soup.find_all('article', class_='product_pod')
        page_books = []
        
        if not books:
            logging.warning(f"No books found on page: {page_url}")
            return page_books
        
        for i, book in enumerate(books):
            try:
                # Extract title with multiple fallback methods
                title = 'N/A'
                title_element = book.find('h3')
                if title_element:
                    link = title_element.find('a')
                    if link:
                        title = link.get('title') or link.text.strip()
                
                # Extract price with validation
                price = 'N/A'
                price_element = book.find('p', class_='price_color')
                if price_element:
                    price_text = price_element.text.strip()
                    # Validate price format
                    if price_text and ('£' in price_text or '$' in price_text):
                        price = price_text
                
                # Extract availability
                availability = 'N/A'
                availability_element = book.find('p', class_='instock availability')
                if availability_element:
                    availability = availability_element.text.strip()
                
                # Extract rating
                rating = 'N/A'
                rating_element = book.find('p', class_='star-rating')
                if rating_element and len(rating_element.get('class', [])) > 1:
                    rating = rating_element.get('class')[1]
                
                # Validate extracted data
                if title == 'N/A' and price == 'N/A':
                    logging.warning(f"Skipping book {i+1} on {page_url}: insufficient data")
                    continue
                
                book_data = {
                    'title': title,
                    'price': price,
                    'availability': availability,
                    'rating': rating,
                    'scraped_at': datetime.now().isoformat()
                }
                
                page_books.append(book_data)
                logging.info(f"Extracted: {title[:30]}... - {price}")
                
            except Exception as e:
                logging.error(f"Error extracting book {i+1} on {page_url}: {e}")
                continue
        
        logging.info(f"Successfully extracted {len(page_books)} books from {page_url}")
        return page_books
    
    def get_next_page_url(self, soup, current_url):
        """
        Find the URL of the next page with error handling
        """
        try:
            next_link = soup.find('li', class_='next')
            if next_link:
                next_a = next_link.find('a')
                if next_a and 'href' in next_a.attrs:
                    next_href = next_a['href']
                    next_url = urljoin(current_url, next_href)
                    logging.info(f"Found next page: {next_url}")
                    return next_url
            
            logging.info("No next page found")
            return None
            
        except Exception as e:
            logging.error(f"Error finding next page: {e}")
            return None
    
    def scrape_with_pagination(self, max_pages=10):
        """
        Scrape books from multiple pages with comprehensive error handling
        """
        current_url = self.base_url
        page_count = 0
        consecutive_failures = 0
        max_consecutive_failures = 3
        
        logging.info(f"Starting pagination scraping (max {max_pages} pages)")
        
        while current_url and page_count < max_pages:
            page_count += 1
            logging.info(f"Processing page {page_count}: {current_url}")
            
            # Get page content
            content = self.get_page_content(current_url)
            if content is None:
                consecutive_failures += 1
                if consecutive_failures >= max_consecutive_failures:
                    logging.error(f"Too many consecutive failures ({consecutive_failures}). Stopping.")
                    break
                continue
            
            # Reset failure counter on success
            consecutive_failures = 0
            
            try:
                soup = BeautifulSoup(content, 'html.parser')
                
                # Extract books from current page
                page_books = self.extract_book_data(soup, current_url)
                self.books_data.extend(page_books)
                
                # Find next page URL
                current_url = self.get_next_page_url(soup, current_url)
                
                # Be respectful to the server
                time.sleep(self.delay)
                
            except Exception as e:
                logging.error(f"Error processing page {page_count}: {e}")
                consecutive_failures += 1
                if consecutive_failures >= max_consecutive_failures:
                    break
                continue
        
        logging.info(f"Scraping completed. Total books: {len(self.books_data)}")
        logging.info(f"Failed pages: {len(self.failed_pages)}")
        
        return self.books_data
    
    def save_to_csv(self, filename='enhanced_products.csv'):
        """
        Save scraped data to CSV with error handling
        """
        if not self.books_data:
            logging.warning("No data to save!")
            return False
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['title', 'price', 'availability', 'rating', 'scraped_at']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for book in self.books_data:
                    writer.writerow(book)
            
            logging.info(f"Data saved to {filename}")
            logging.info(f"Total records: {len(self.books_data)}")
            return True
            
        except Exception as e:
            logging.error(f"Error saving to CSV: {e}")
            return False
    
    def generate_report(self):
        """
        Generate a summary report
        """
        report = f"""
Scraping Report
===============
Total books scraped: {len(self.books_data)}
Failed pages: {len(self.failed_pages)}
Success rate: {((len(self.books_data) / max(1, len(self.books_data) + len(self.failed_pages))) * 100):.2f}%

Failed URLs:
{chr(10).join(self.failed_pages) if self.failed_pages else 'None'}
        """
        
        print(report)
        logging.info("Report generated")

def main():
    """
    Main function with enhanced error handling
    """
    print("Enhanced Book Scraper Starting...")
    print("=" * 50)
    
    try:
        scraper = EnhancedBookScraper()
        
        # Get user input with validation
        while True:
            try:
                max_pages = input("Enter maximum pages to scrape (1-50, default 5): ").strip()
                if not max_pages:
                    max_pages = 5
                else:
                    max_pages = int(max_pages)
                    if max_pages < 1 or max_pages > 50:
                        print("Please enter a number between 1 and 50")
                        continue
                break
            except ValueError:
                print("Please enter a valid number")
        
        # Start scraping
        scraper.scrape_with_pagination(max_pages)
        
        # Save data
        if scraper.save_to_csv():
            print("Data saved successfully!")
        
        # Generate report
        scraper.generate_report()
        
    except KeyboardInterrupt:
        logging.info("Scraping interrupted by user")
        print("\nScraping interrupted. Saving partial data...")
        if scraper.books_data:
            scraper.save_to_csv()
    
    except Exception as e:
        logging.error(f"Unexpected error in main: {e}")
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
