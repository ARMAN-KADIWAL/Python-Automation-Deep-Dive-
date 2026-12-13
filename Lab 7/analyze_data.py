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
