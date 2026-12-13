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
        https_count = sum(1 for line in content.splitlines() if 'URL: https://' in line)
        http_count = sum(1 for line in content.splitlines() if 'URL: http://' in line)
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
