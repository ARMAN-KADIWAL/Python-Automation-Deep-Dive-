# Lab 6: Introduction to Web Scraping with Python

## Objectives

By the end of this lab, students will be able to:

- Understand the fundamentals of web scraping and its applications
- Install and use Python libraries for web scraping (requests and BeautifulSoup)
- Fetch HTML content from web pages programmatically
- Parse HTML documents to extract specific elements
- Extract hyperlinks from web pages using Python
- Save extracted data to text files for further analysis
- Handle basic web scraping scenarios responsibly and ethically

## Prerequisites

Before starting this lab, students should have:

- Basic knowledge of Python programming (variables, functions, loops)
- Understanding of HTML structure and tags
- Familiarity with Linux command line operations
- Basic text editor skills (nano, vim, or gedit)
- Understanding of file operations in Python

## Ready-to-Use Cloud Machines

Al Nafi provides Linux-based cloud machines with all necessary tools pre-installed. Simply click **Start Lab** to access your dedicated environment. No need to build your own virtual machine or install additional software - everything is ready to use.

## Lab Environment Setup

Your Linux machine comes pre-configured with:

- Python 3.x
- pip package manager
- requests library
- BeautifulSoup4 library
- Text editors (nano, vim, gedit)

## Task 1: Verify and Import Required Libraries

### Subtask 1.1: Check Python Installation

First, let's verify that Python is properly installed on your system.

```bash
python3 --version

```

You should see output similar to:

```
Python 3.8.10

```

### Subtask 1.2: Verify Required Libraries

Check if the required libraries are available:

```bash
python3 -c "import requests; print('requests version:', requests.__version__)"
python3 -c "import bs4; print('BeautifulSoup4 version:', bs4.__version__)"

```

If libraries are missing, install them using:

```bash
pip3 install requests beautifulsoup4

```

### Subtask 1.3: Create Working Directory

Create a dedicated directory for this lab:

```bash
mkdir ~/web_scraping_lab
cd ~/web_scraping_lab

```

## Task 2: Write the Basic Web Scraper Script

### Subtask 2.1: Create the Python Script File

Create a new Python file called **basic_scraper.py**:

```bash
nano basic_scraper.py

```

### Subtask 2.2: Import Required Libraries

Add the following imports at the beginning of your script:

```python
#!/usr/bin/env python3
"""
Basic Web Scraper
This script fetches HTML content from a URL and extracts all hyperlinks.
"""

import requests
from bs4 import BeautifulSoup
import sys
from urllib.parse import urljoin, urlparse

```

### Subtask 2.3: Create the Main Scraping Function

Add the following function to handle the web scraping:

```python
def fetch_and_parse_links(url):
    """
    Fetch HTML content from URL and extract all hyperlinks
    
    Args:
        url (str): The URL to scrape
        
    Returns:
        list: List of extracted links
    """
    try:
        # Send HTTP GET request to the URL
        print(f"Fetching content from: {url}")
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        print(f"Successfully fetched content. Status code: {response.status_code}")
        print(f"Content length: {len(response.content)} bytes")
        
        # Parse HTML content using BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all anchor tags with href attributes
        links = []
        anchor_tags = soup.find_all('a', href=True)
        
        print(f"Found {len(anchor_tags)} anchor tags")
        
        for tag in anchor_tags:
            href = tag['href']
            # Convert relative URLs to absolute URLs
            absolute_url = urljoin(url, href)
            
            # Get link text (if available)
            link_text = tag.get_text(strip=True)
            
            # Store link information
            link_info = {
                'url': absolute_url,
                'text': link_text if link_text else 'No text',
                'original_href': href
            }
            links.append(link_info)
        
        return links
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return []
    except Exception as e:
        print(f"Error parsing content: {e}")
        return []

```

### Subtask 2.4: Create Function to Save Links

Add a function to save the extracted links to a file:

```python
def save_links_to_file(links, filename='links.txt'):
    """
    Save extracted links to a text file
    
    Args:
        links (list): List of link dictionaries
        filename (str): Output filename
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("Web Scraping Results\n")
            file.write("=" * 50 + "\n\n")
            
            for i, link in enumerate(links, 1):
                file.write(f"Link {i}:\n")
                file.write(f"  URL: {link['url']}\n")
                file.write(f"  Text: {link['text']}\n")
                file.write(f"  Original href: {link['original_href']}\n")
                file.write("-" * 30 + "\n")
        
        print(f"Successfully saved {len(links)} links to {filename}")
        
    except Exception as e:
        print(f"Error saving links to file: {e}")

```

### Subtask 2.5: Create the Main Function

Add the main function to tie everything together:

```python
def main():
    """
    Main function to run the web scraper
    """
    # Default URL to scrape
    default_url = "https://example.com"
    
    # Check if URL is provided as command line argument
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = default_url
    
    print("=" * 60)
    print("Basic Web Scraper - Lab 6")
    print("=" * 60)
    
    # Validate URL format
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        print("Error: Invalid URL format. Please provide a complete URL (e.g., https://example.com)")
        return
    
    # Fetch and parse links
    links = fetch_and_parse_links(url)
    
    if links:
        print(f"\nExtracted {len(links)} links:")
        print("-" * 40)
        
        # Display first 5 links as preview
        for i, link in enumerate(links[:5], 1):
            print(f"{i}. {link['text'][:50]}...")
            print(f"   URL: {link['url']}")
            print()
        
        if len(links) > 5:
            print(f"... and {len(links) - 5} more links")
        
        # Save links to file
        save_links_to_file(links)
        
        print(f"\nScraping completed successfully!")
        print(f"Results saved to: links.txt")
        
    else:
        print("No links were extracted. Please check the URL and try again.")

if __name__ == "__main__":
    main()

```

### Subtask 2.6: Save the Complete Script

Save the file by pressing **Ctrl+X**, then **Y**, then **Enter** in nano.

Your complete **basic_scraper.py** should now contain all the code sections above.

## Task 3: Test the Web Scraper

### Subtask 3.1: Make the Script Executable

Make your script executable:

```bash
chmod +x basic_scraper.py

```

### Subtask 3.2: Run the Script with Default URL

Test the script with the default URL (example.com):

```bash
python3 basic_scraper.py

```

# Expected output should look like: \`\`\`

# Basic Web Scraper - Lab 6

Fetching content from: [https://example.com](https://example.com/) Successfully fetched content. Status code: 200 Content length: 1256 bytes Found 1 anchor tags

## Extracted 1 links:

1. More information... URL: [https://www.iana.org/domains/example](https://www.iana.org/domains/example)

Successfully saved 1 links to links.txt

Scraping completed successfully! Results saved to: links.txt

````

### Subtask 3.3: Test with Different URLs

Try scraping a different website:

```bash
python3 basic_scraper.py https://httpbin.org/links/5/0

````

This will scrape a test page with multiple links.

### Subtask 3.4: Verify the Output File

Check the contents of the generated links.txt file:

```bash
cat links.txt

```

You should see formatted output with all extracted links.

## Task 4: Analyze and Enhance the Results

### Subtask 4.1: View Detailed Results

Use **less** to view the results file page by page:

```bash
less links.txt

```

Press **q** to quit the viewer.

### Subtask 4.2: Count Total Links

Count how many links were extracted:

```bash
grep -c "Link [0-9]" links.txt

```

### Subtask 4.3: Filter Specific Link Types

Create a simple filter to show only external links:

```bash
grep "https://" links.txt | head -10

```

### Subtask 4.4: Create a Summary Report

Create a simple summary script:

```bash
nano link_summary.py

```

Add the following content:

```python
#!/usr/bin/env python3
"""
Link Summary Generator
Analyzes the scraped links and creates a summary report
"""

def analyze_links(filename='links.txt'):
    """
    Analyze the links file and generate summary statistics
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Count total links
        total_links = content.count('Link ')
        
        # Count different URL schemes
        https_count = content.count('https://')
        http_count = content.count('http://') - https_count  # Subtract https count
        relative_count = content.count('Original href: /') + content.count('Original href: #')
        
        print("Link Analysis Summary")
        print("=" * 30)
        print(f"Total links found: {total_links}")
        print(f"HTTPS links: {https_count}")
        print(f"HTTP links: {http_count}")
        print(f"Relative links: {relative_count}")
        print(f"Other links: {total_links - https_count - http_count - relative_count}")
        
    except FileNotFoundError:
        print("Error: links.txt file not found. Please run the scraper first.")
    except Exception as e:
        print(f"Error analyzing links: {e}")

if __name__ == "__main__":
    analyze_links()

```

Save and run the summary:

```bash
python3 link_summary.py

```

## Task 5: Handle Different Scenarios

### Subtask 5.1: Test Error Handling

Test the scraper with an invalid URL:

```bash
python3 basic_scraper.py https://invalid-url-that-does-not-exist.com

```

Observe how the error handling works.

### Subtask 5.2: Test with a Complex Website

Try scraping a more complex website (be respectful and don't overload servers):

```bash
python3 basic_scraper.py https://httpbin.org/html

```

### Subtask 5.3: Create a Batch Processing Script

Create a script to process multiple URLs:

```bash
nano batch_scraper.py

```

Add the following content:

```python
#!/usr/bin/env python3
"""
Batch Web Scraper
Process multiple URLs and save results separately
"""

import subprocess
import sys
import os

def batch_scrape(urls):
    """
    Scrape multiple URLs using the basic scraper
    """
    results = []
    
    for i, url in enumerate(urls, 1):
        print(f"\nProcessing URL {i}/{len(urls)}: {url}")
        print("-" * 50)
        
        # Create unique filename for each URL
        safe_filename = url.replace('https://', '').replace('http://', '').replace('/', '_').replace(':', '_')
        output_file = f"links_{safe_filename}.txt"
        
        try:
            # Run the basic scraper
            result = subprocess.run([
                'python3', 'basic_scraper.py', url
            ], capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                # Rename the output file
                if os.path.exists('links.txt'):
                    os.rename('links.txt', output_file)
                    results.append({
                        'url': url,
                        'status': 'success',
                        'file': output_file
                    })
                    print(f"Success: Results saved to {output_file}")
                else:
                    results.append({
                        'url': url,
                        'status': 'no_output',
                        'file': None
                    })
                    print("Warning: No output file generated")
            else:
                results.append({
                    'url': url,
                    'status': 'error',
                    'file': None
                })
                print(f"Error processing URL: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            results.append({
                'url': url,
                'status': 'timeout',
                'file': None
            })
            print("Error: Request timed out")
        except Exception as e:
            results.append({
                'url': url,
                'status': 'exception',
                'file': None
            })
            print(f"Error: {e}")
    
    return results

def main():
    # Test URLs
    test_urls = [
        'https://example.com',
        'https://httpbin.org/links/3/0',
        'https://httpbin.org/html'
    ]
    
    print("Batch Web Scraper")
    print("=" * 40)
    
    results = batch_scrape(test_urls)
    
    print("\n" + "=" * 40)
    print("Batch Processing Summary:")
    print("=" * 40)
    
    for result in results:
        print(f"URL: {result['url']}")
        print(f"Status: {result['status']}")
        if result['file']:
            print(f"Output: {result['file']}")
        print("-" * 30)

if __name__ == "__main__":
    main()

```

Run the batch scraper:

```bash
python3 batch_scraper.py

```

## Troubleshooting Tips

### Common Issues and Solutions

**Issue 1: Import Error for requests or BeautifulSoup**

```bash
# Solution: Install missing libraries
pip3 install requests beautifulsoup4

```

**Issue 2: Permission Denied Error**

```bash
# Solution: Make script executable
chmod +x basic_scraper.py

```

**Issue 3: Timeout Errors**

- Check your internet connection
- Try a different URL
- Increase timeout value in the script

**Issue 4: Empty Results**

- Verify the URL is accessible in a web browser
- Check if the website blocks automated requests
- Some websites require specific headers

**Issue 5: Encoding Issues**

```python
# Add explicit encoding when opening files
with open(filename, 'w', encoding='utf-8') as file:

```

### Verification Commands

Check if your lab completed successfully:

```bash
# Verify script exists and is executable
ls -la basic_scraper.py

# Verify output file was created
ls -la links.txt

# Check file contents
head -20 links.txt

# Verify Python script syntax
python3 -m py_compile basic_scraper.py

```

## Best Practices and Ethics

### Responsible Web Scraping

- **Respect robots.txt**: Always check the website's robots.txt file
- **Rate limiting**: Don't overwhelm servers with too many requests
- **User-Agent headers**: Identify your scraper appropriately
- **Terms of service**: Respect website terms and conditions
- **Personal data**: Be careful with personal or sensitive information

### Code Improvements

Consider these enhancements for production use:

- Add delay between requests
- Implement retry logic
- Handle different content types
- Add logging functionality
- Validate extracted data
- Handle JavaScript-rendered content

## Conclusion

Congratulations! You have successfully completed Lab 6: Introduction to Web Scraping with Python. In this lab, you have accomplished the following:

### What You Learned

- **Web Scraping Fundamentals**: Understanding how to programmatically fetch and parse web content
- **Python Libraries**: Practical use of requests for HTTP operations and BeautifulSoup for HTML parsing
- **Data Extraction**: Techniques to extract specific elements (hyperlinks) from HTML documents
- **File Operations**: Saving extracted data to text files for further analysis
- **Error Handling**: Implementing robust error handling for network operations
- **Batch Processing**: Creating scripts to handle multiple URLs efficiently

### Technical Skills Developed

- HTTP request handling with proper headers and timeout management
- HTML parsing using CSS selectors and tag attributes
- URL manipulation and validation
- File I/O operations with proper encoding
- Command-line argument processing
- Exception handling for network and parsing errors

### Why This Matters

Web scraping is a valuable skill in today's data-driven world. The techniques you learned can be applied to:

- **Data Collection**: Gathering information for research or analysis
- **Market Research**: Monitoring competitor websites and pricing
- **Content Aggregation**: Creating news feeds or product catalogs
- **Automation**: Automating repetitive data collection tasks
- **API Alternatives**: Extracting data when APIs are not available

### Next Steps

To further develop your web scraping skills, consider exploring:

- Advanced parsing techniques with CSS selectors and XPath
- Handling JavaScript-rendered content with Selenium
- Working with APIs as alternatives to scraping
- Building web scraping pipelines with scheduling
- Implementing data storage solutions (databases, CSV files)
- Learning about web scraping frameworks like Scrapy

The foundation you've built in this lab provides a solid starting point for more advanced web scraping projects and data collection tasks.