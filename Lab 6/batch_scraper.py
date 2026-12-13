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
