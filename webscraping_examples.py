# Web Scraping Examples for Educational Purposes
# This file demonstrates scraping three practice websites designed for learning
# Required libraries: pip install requests beautifulsoup4 lxml

import requests
from bs4 import BeautifulSoup
import time
import csv
import json
from urllib.parse import urljoin, urlparse

class WebScrapingExamples:
    def __init__(self):
        """
        Initialize the scraper with common settings
        """
        # Set up a session for connection reuse (more efficient)
        self.session = requests.Session()
        
        # Set headers to mimic a real browser (some sites block obvious bots)
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

    def scrape_quotes_to_scrape(self):
        """
        Example 1: Scraping Quotes to Scrape (quotes.toscrape.com)
        This demonstrates basic text extraction and pagination handling
        """
        print("=== Scraping Quotes to Scrape ===")
        
        base_url = "http://quotes.toscrape.com"
        all_quotes = []
        page = 1
        
        while True:
            print(f"Scraping page {page}...")
            
            # Build the URL for the current page
            url = f"{base_url}/page/{page}/"
            
            # Make the HTTP request with error handling
            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()  # Raises an exception for bad status codes
            except requests.RequestException as e:
                print(f"Error fetching page {page}: {e}")
                break
            
            # Parse the HTML content using BeautifulSoup
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find all quote containers on the page
            # We inspect the HTML to find the CSS selector for quotes
            quotes = soup.find_all('div', class_='quote')
            
            # If no quotes found, we've reached the end
            if not quotes:
                print("No more quotes found. Ending pagination.")
                break
            
            # Extract information from each quote
            for quote in quotes:
                # Extract text (removing quotes and cleaning whitespace)
                text = quote.find('span', class_='text').get_text(strip=True)
                
                # Extract author name
                author = quote.find('small', class_='author').get_text(strip=True)
                
                # Extract tags (they're in anchor tags within a div with class 'tags')
                tag_elements = quote.find('div', class_='tags').find_all('a')
                tags = [tag.get_text(strip=True) for tag in tag_elements]
                
                # Store the extracted data
                quote_data = {
                    'text': text,
                    'author': author,
                    'tags': tags,
                    'page': page
                }
                all_quotes.append(quote_data)
            
            print(f"Found {len(quotes)} quotes on page {page}")
            
            # Check if there's a "Next" button to continue pagination
            next_btn = soup.find('li', class_='next')
            if not next_btn:
                print("No 'Next' button found. Ending pagination.")
                break
            
            page += 1
            
            # Be respectful: add a small delay between requests
            time.sleep(1)
        
        print(f"Total quotes scraped: {len(all_quotes)}")
        
        # Save to JSON file for later use
        with open('quotes_data.json', 'w', encoding='utf-8') as f:
            json.dump(all_quotes, f, indent=2, ensure_ascii=False)
        
        return all_quotes

    def scrape_books_to_scrape(self):
        """
        Example 2: Scraping Books to Scrape (books.toscrape.com)
        This demonstrates handling product catalogs, ratings, and prices
        """
        print("\n=== Scraping Books to Scrape ===")
        
        base_url = "http://books.toscrape.com"
        all_books = []
        page = 1
        
        while True:
            print(f"Scraping books page {page}...")
            
            # First page has different URL format
            if page == 1:
                url = base_url
            else:
                url = f"{base_url}/catalogue/page-{page}.html"
            
            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
            except requests.RequestException as e:
                print(f"Error fetching page {page}: {e}")
                break
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find all book containers
            books = soup.find_all('article', class_='product_pod')
            
            if not books:
                print("No more books found.")
                break
            
            for book in books:
                # Extract book title from the h3 > a structure
                title_element = book.find('h3').find('a')
                title = title_element.get('title')  # Full title is in the title attribute
                
                # Extract price (remove currency symbol and convert to float)
                price_text = book.find('p', class_='price_color').get_text(strip=True)
                # Remove £ symbol and convert to float
                price = float(price_text.replace('£', ''))
                
                # Extract star rating (it's in the class name like "star-rating Three")
                rating_element = book.find('p', class_='star-rating')
                rating_class = rating_element.get('class')[1]  # Gets "Three", "Four", etc.
                # Convert word to number
                rating_map = {
                    'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
                }
                rating = rating_map.get(rating_class, 0)
                
                # Extract availability
                availability_text = book.find('p', class_='instock availability').get_text(strip=True)
                
                # Get the book's detail URL for more information
                detail_url = urljoin(base_url, title_element.get('href'))
                
                book_data = {
                    'title': title,
                    'price': price,
                    'rating': rating,
                    'availability': availability_text,
                    'detail_url': detail_url,
                    'page': page
                }
                all_books.append(book_data)
            
            print(f"Found {len(books)} books on page {page}")
            
            # Check for next page
            next_btn = soup.find('li', class_='next')
            if not next_btn:
                print("No more pages found.")
                break
            
            page += 1
            time.sleep(1)  # Be respectful with delays
        
        print(f"Total books scraped: {len(all_books)}")
        
        # Save to CSV this time (good for spreadsheet analysis)
        with open('books_data.csv', 'w', newline='', encoding='utf-8') as f:
            if all_books:
                writer = csv.DictWriter(f, fieldnames=all_books[0].keys())
                writer.writeheader()
                writer.writerows(all_books)
        
        return all_books

    def scrape_country_data(self):
        """
        Example 3: Scraping Scrape This Site - Countries data
        This demonstrates table scraping and handling structured data
        """
        print("\n=== Scraping Countries Data from Scrape This Site ===")
        
        url = "https://scrapethissite.com/pages/simple/"
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error fetching countries data: {e}")
            return []
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all country containers
        countries = soup.find_all('div', class_='country')
        all_countries = []
        
        for country in countries:
            # Extract country information
            name = country.find('h3', class_='country-name').get_text(strip=True)
            capital = country.find('span', class_='country-capital').get_text(strip=True)
            population_text = country.find('span', class_='country-population').get_text(strip=True)
            area_text = country.find('span', class_='country-area').get_text(strip=True)
            
            # Convert population and area to numbers (handle empty values)
            try:
                population = int(population_text.replace(',', '')) if population_text else 0
            except ValueError:
                population = 0
            
            try:
                area = float(area_text.replace(',', '')) if area_text else 0.0
            except ValueError:
                area = 0.0
            
            country_data = {
                'name': name,
                'capital': capital,
                'population': population,
                'area': area
            }
            all_countries.append(country_data)
        
        print(f"Scraped data for {len(all_countries)} countries")
        
        # Save to JSON
        with open('countries_data.json', 'w', encoding='utf-8') as f:
            json.dump(all_countries, f, indent=2, ensure_ascii=False)
        
        return all_countries

    def scrape_hockey_data(self):
        """
        Bonus Example: Scraping Scrape This Site - Hockey data with forms
        This demonstrates handling form submissions and AJAX-like requests
        """
        print("\n=== Scraping Hockey Team Data ===")
        
        # This site has data for different years - let's scrape multiple years
        base_url = "https://scrapethissite.com/pages/forms/"
        all_teams = []
        
        # Try scraping data for years 1990-1995
        for year in range(1990, 1996):
            print(f"Scraping hockey data for year {year}...")
            
            # The site uses GET parameters to filter by year
            params = {
                'per_page': '25',  # Get more results per page
                'q': str(year)     # Query for specific year
            }
            
            try:
                response = self.session.get(base_url, params=params, timeout=10)
                response.raise_for_status()
            except requests.RequestException as e:
                print(f"Error fetching data for year {year}: {e}")
                continue
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find the table with hockey data
            table = soup.find('table', class_='table')
            if not table:
                print(f"No table found for year {year}")
                continue
            
            # Get table rows (skip header)
            rows = table.find('tbody').find_all('tr')
            
            for row in rows:
                cells = row.find_all('td')
                if len(cells) >= 6:  # Make sure we have all columns
                    team_data = {
                        'team_name': cells[0].get_text(strip=True),
                        'year': int(cells[1].get_text(strip=True)),
                        'wins': int(cells[2].get_text(strip=True)),
                        'losses': int(cells[3].get_text(strip=True)),
                        'ot_losses': int(cells[4].get_text(strip=True)) if cells[4].get_text(strip=True) else 0,
                        'pct': float(cells[5].get_text(strip=True)) if cells[5].get_text(strip=True) else 0.0,
                        'goals_for': int(cells[6].get_text(strip=True)) if len(cells) > 6 and cells[6].get_text(strip=True) else 0,
                        'goals_against': int(cells[7].get_text(strip=True)) if len(cells) > 7 and cells[7].get_text(strip=True) else 0,
                        'plus_minus': cells[8].get_text(strip=True) if len(cells) > 8 else ''
                    }
                    all_teams.append(team_data)
            
            print(f"Found {len(rows)} teams for year {year}")
            time.sleep(1)
        
        print(f"Total hockey teams scraped: {len(all_teams)}")
        
        # Save to CSV
        with open('hockey_data.csv', 'w', newline='', encoding='utf-8') as f:
            if all_teams:
                writer = csv.DictWriter(f, fieldnames=all_teams[0].keys())
                writer.writeheader()
                writer.writerows(all_teams)
        
        return all_teams

def main():
    """
    Main function to run all scraping examples
    """
    print("Web Scraping Educational Examples")
    print("=" * 40)
    
    scraper = WebScrapingExamples()
    
    # Run all scraping examples
    try:
        # Example 1: Basic text extraction with pagination
        quotes = scraper.scrape_quotes_to_scrape()
        
        # Example 2: E-commerce product scraping
        books = scraper.scrape_books_to_scrape()
        
        # Example 3: Structured data scraping
        countries = scraper.scrape_country_data()
        
        # Bonus: Form-based scraping
        hockey_teams = scraper.scrape_hockey_data()
        
        print("\n" + "=" * 40)
        print("SCRAPING COMPLETE!")
        print(f"Quotes: {len(quotes)} items saved to 'quotes_data.json'")
        print(f"Books: {len(books)} items saved to 'books_data.csv'")
        print(f"Countries: {len(countries)} items saved to 'countries_data.json'")
        print(f"Hockey Teams: {len(hockey_teams)} items saved to 'hockey_data.csv'")
        
    except KeyboardInterrupt:
        print("\nScraping interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Clean up the session
        scraper.session.close()

if __name__ == "__main__":
    main()

"""
KEY WEB SCRAPING CONCEPTS DEMONSTRATED:

1. HTTP REQUESTS:
   - Using requests.Session() for connection reuse
   - Setting User-Agent headers to avoid bot detection
   - Error handling with try/except blocks
   - Timeout settings to avoid hanging requests

2. HTML PARSING:
   - Using BeautifulSoup to parse HTML content
   - Finding elements by CSS selectors and attributes
   - Extracting text content and cleaning whitespace
   - Navigating HTML tree structure

3. DATA EXTRACTION PATTERNS:
   - Text extraction with .get_text()
   - Attribute extraction with .get()
   - Handling missing or malformed data
   - Converting strings to appropriate data types

4. PAGINATION HANDLING:
   - Detecting "Next" buttons or pagination links
   - Building URLs for subsequent pages
   - Loop control for multi-page scraping

5. RESPECTFUL SCRAPING:
   - Adding delays between requests (time.sleep())
   - Using reasonable timeout values
   - Not overwhelming servers with too many requests

6. DATA STORAGE:
   - Saving to JSON for nested/complex data
   - Saving to CSV for tabular data
   - Proper encoding handling for international characters

7. ERROR HANDLING:
   - Network error handling
   - Data parsing error handling
   - Graceful failure and continuation

BEST PRACTICES SHOWN:
- Always check robots.txt (though these sites allow scraping)
- Use sessions for multiple requests
- Implement delays between requests
- Handle errors gracefully
- Clean and validate extracted data
- Save data in appropriate formats
- Use meaningful variable names and comments
"""