# Lab 7: Automating Data Extraction and Storage

## Objectives

By the end of this lab, students will be able to:

- Understand the fundamentals of web scraping using Python
- Extract structured data from websites automatically
- Store scraped data in CSV format for further analysis
- Handle pagination to scrape multiple pages of content
- Implement error handling for robust data extraction
- Use open-source tools like BeautifulSoup and requests for web scraping

## Prerequisites

Before starting this lab, students should have:

- Basic understanding of Python programming
- Familiarity with HTML structure and CSS selectors
- Basic knowledge of command-line operations in Linux
- Understanding of CSV file format

## Ready-to-Use Cloud Machines

Al Nafi provides Linux-based cloud machines for this lab. Simply click **Start Lab** to access your pre-configured environment. No need to build your own virtual machine or set up additional infrastructure.

## Lab Environment Setup

### Task 1: Setting Up the Development Environment

#### Subtask 1.1: Update System Packages

First, ensure your system is up to date:

```bash
sudo apt update && sudo apt upgrade -y

```

#### Subtask 1.2: Install Python and Required Tools

Install Python and pip if not already available:

```bash
sudo apt install python3 python3-pip -y

```

#### Subtask 1.3: Install Required Python Libraries

Install the necessary libraries for web scraping:

```bash
pip3 install requests beautifulsoup4 lxml pandas

```

#### Subtask 1.4: Create Project Directory

Create a dedicated directory for this lab:

```bash
mkdir ~/data_scraping_lab
cd ~/data_scraping_lab

```

## Task 2: Basic Web Scraping Script

### Subtask 2.1: Understanding the Target Website

Before writing code, let's examine the structure of **books.toscrape.com**:

```bash
curl -s "http://books.toscrape.com" | head -50

```

This command helps us understand the HTML structure we'll be working with.

### Subtask 2.2: Create the Basic Data Scraper

Create the main scraping script:

```bash
nano data_scraper.py

```

Add the following code to **data_scraper.py**:

```python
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

```

### Subtask 2.3: Make the Script Executable

Make the script executable:

```bash
chmod +x data_scraper.py

```

### Subtask 2.4: Test Basic Functionality

Run the script to test basic functionality:

```bash
python3 data_scraper.py

```

Choose option 1 to scrape a single page first.

## Task 3: Implementing CSV Storage

### Subtask 3.1: Verify CSV Output

Check if the CSV file was created successfully:

```bash
ls -la products.csv

```

### Subtask 3.2: Examine CSV Content

View the first few lines of the CSV file:

```bash
head -10 products.csv

```

### Subtask 3.3: Count Total Records

Count the total number of books scraped:

```bash
wc -l products.csv

```

## Task 4: Handling Pagination

### Subtask 4.1: Test Multi-Page Scraping

Run the script again and choose option 2 for multi-page scraping:

```bash
python3 data_scraper.py

```

Enter **3** when prompted for the maximum number of pages.

### Subtask 4.2: Verify Pagination Results

Check the updated CSV file:

```bash
wc -l products.csv
cat products.csv | tail -5

```

## Task 5: Enhanced Error Handling and Monitoring

### Subtask 5.1: Create an Enhanced Version

Create an enhanced version with better error handling:

```bash
nano enhanced_scraper.py

```

Add the following enhanced code:

```python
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

```

### Subtask 5.2: Run Enhanced Scraper

Make the enhanced script executable and run it:

```bash
chmod +x enhanced_scraper.py
python3 enhanced_scraper.py

```

### Subtask 5.3: Check Logs

Examine the log file created by the enhanced scraper:

```bash
cat scraper.log

```

## Task 6: Data Analysis and Verification

### Subtask 6.1: Create Data Analysis Script

Create a simple script to analyze the scraped data:

```bash
nano analyze_data.py

```

Add the following code:

```python
#!/usr/bin/env python3
"""
Data Analysis Script for Scraped Books
"""

import csv
import re
from collections import Counter

def analyze_csv(filename='enhanced_products.csv'):
    """
    Analyze the scraped book data
    """
    books = []
    
    try:
        with open(filename, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            books = list(reader)
    except FileNotFoundError:
        print(f"File {filename} not found. Using products.csv instead.")
        try:
            with open('products.csv', 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                books = list(reader)
        except FileNotFoundError:
            print("No CSV files found!")
            return
    
    if not books:
        print("No data found in CSV file!")
        return
    
    print(f"Analysis of {len(books)} books")
    print("=" * 40)
    
    # Price analysis
    prices = []
    for book in books:
        price_str = book.get('price', '')
        if price_str and price_str != 'N/A':
            # Extract numeric value from price
            price_match = re.search(r'[\d.]+', price_str)
            if price_match:
                try:
                    prices.append(float(price_match.group()))
                except ValueError:
                    continue
    
    if prices:
        print(f"Price Statistics:")
        print(f"  Average price: £{sum(prices)/len(prices):.2f}")
        print(f"  Minimum price: £{min(prices):.2f}")
        print(f"  Maximum price: £{max(prices):.2f}")
        print()
    
    # Rating analysis
    ratings = [book.get('rating', 'N/A') for book in books if book.get('rating') != 'N/A']
    if ratings:
        rating_counts = Counter(ratings)
        print("Rating Distribution:")
        for rating, count in rating_counts.most_common():
            print(f"  {rating}: {count} books")
        print()
    
    # Availability analysis
    availability = [book.get('availability', 'N/A') for book in books if book.get('availability') != 'N/A']
    if availability:
        availability_counts = Counter(availability)
        print("Availability Status:")
        for status, count in availability_counts.most_common():
            print(f"  {status}: {count} books")
        print()
    
    # Show sample titles
    print("Sample Book Titles:")
    for i, book in enumerate(books[:5]):
        title = book.get('title', 'N/A')
        price = book.get('price', 'N/A')
        print(f"  {i+1}. {title[:50]}... - {price}")

if __name__ == "__main__":
    analyze_csv()

```

### Subtask 6.2: Run Data Analysis

Execute the analysis script:

```bash
python3 analyze_data.py

```

### Subtask 6.3: Compare CSV Files

Compare the basic and enhanced CSV files:

```bash
echo "Basic scraper results:"
wc -l products.csv

echo "Enhanced scraper results:"
wc -l enhanced_products.csv

```

## Task 7: Testing Error Handling

### Subtask 7.1: Create Network Simulation Script

Create a script to test error handling:

```bash
nano test_error_handling.py

```

Add the following code:

```python
#!/usr/bin/env python3
"""
Test Error Handling Capabilities
"""

import requests
from enhanced_scraper import EnhancedBookScraper
import time

def test_invalid_url():
    """
    Test handling of invalid URLs
    """
    print("Testing invalid URL handling...")
    scraper = EnhancedBookScraper("http://invalid-url-that-does-not-exist.com")
    result = scraper.get_page_content("http://invalid-url-that-does-not-exist.com")
    print(f"Result for invalid URL: {result}")
    print()

def test_timeout_handling():
    """
    Test timeout handling
    """
    print("Testing timeout handling...")
    scraper = EnhancedBookScraper()
    # This should work normally
    result = scraper.get_page_content("http://books.toscrape.com")
    print(f"Normal request successful: {result is not None}")
    print()

def test_malformed_data():
    """
    Test handling of pages with missing elements
    """
    print("Testing malformed data handling...")
    scraper = EnhancedBookScraper()
    
    # Create mock HTML with missing elements
    from bs4 import BeautifulSoup
    mock_html = """
    <html>
        <body>
            <article class="product_pod">
                <h3><a>Book without title attribute</a></h3>
                <!-- Missing price element -->
            </article>
            <article class="product_pod">
                <!-- Missing h3 element entirely -->
                <p class="price_color">£10.99</p>
            </article>
        </body>
    </html>
    """
    
    soup = BeautifulSoup(mock_html, 'html.parser')
    books = scraper.extract_book_data(soup, "test_url")
    print(f"Extracted {len(books)} books from malformed HTML")
    for book in books:
        print(f"  Title: {book['title']}, Price: {book['price']}")
    print()

if __name__ == "__main__":
    print("Error Handling Tests")
    print("=" * 30)
    
    test_invalid_url()
    test_timeout_handling()
    test_malformed_data()
    
    print("Error handling tests completed!")

```

### Subtask 7.2: Run Error Handling Tests

Execute the error handling tests:

```bash
python3 test_error_handling.py

```

## Task 8: Creating a Complete Automation Script

### Subtask 8.1: Create Master Automation Script

Create a comprehensive automation script:

```bash
nano automate_scraping.py

```

Add the following code:

```python
#!/usr/bin/env python3
"""
Complete Automation Script for Data Extraction and Storage
"""

import os
import sys
import subprocess
import time
from datetime import datetime

def run_command(command, description):
    """
    Run a command and handle errors
    """
    print(f"\n{description}")
    print("-" * 50)
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✓ {description} completed successfully")
            if result.stdout:
                print(result.stdout)
        else:
            print(f"✗ {description} failed")
            if result.stderr:
                print(f"Error: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"✗ Error running {description}: {e}")
        return False

def create_backup():
    """
    Create backup of existing data
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = f"backup_{timestamp}"
    
    if os.path.exists("products.csv") or os.path.exists("enhanced_products.csv"):
        os.makedirs(backup_dir, exist_ok=True)
        
        if os.path.exists("products.csv"):
            run_command(f"cp products.csv {backup_dir}/", "Backing up products.csv")
        
        if os.path.exists("enhanced_products.csv"):
            run_command(f"cp enhanced_products.csv {backup_dir}/", "Backing up enhanced_products.csv")
        
        print(f"Backup created in {backup_dir}")
    else:
        print("No existing data files to backup")

def main():
    """
    Main automation workflow
    """
    print("Automated Data Extraction and Storage")
    print("=" * 50)
    print(f"Started at: {datetime.now()}")
    
    # Step 1: Create backup
    create_backup()