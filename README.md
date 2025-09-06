# Web Scraping Educational Examples

A comprehensive collection of web scraping examples using Python for learning purposes. This repository demonstrates scraping techniques on practice websites that are specifically designed for educational web scraping.

## 🎯 Purpose

This project is designed to teach web scraping fundamentals through practical examples. All scraping is performed on websites that explicitly allow and encourage scraping for educational purposes.

## 🌐 Practice Websites Covered

1. **[Quotes to Scrape](http://quotes.toscrape.com)** - Basic text extraction and pagination
2. **[Books to Scrape](http://books.toscrape.com)** - E-commerce product data scraping
3. **[Scrape This Site](https://scrapethissite.com)** - Various structured data challenges

## 🛠 Technologies Used

- **Python 3.7+**
- **Requests** - HTTP library for making web requests
- **BeautifulSoup4** - HTML parsing and navigation
- **lxml** - Fast XML and HTML parser

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/tskunz/Webscraping-Demo.git
cd Webscraping-Demo
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

Run the main scraping script:
```bash
python webscraping_examples.py
```

This will execute all scraping examples and create output files with the collected data.

## 📋 What You'll Learn

### Core Web Scraping Concepts

- **HTTP Requests**: Making GET requests, handling errors, using sessions
- **HTML Parsing**: Using BeautifulSoup to navigate HTML structure
- **CSS Selectors**: Finding elements using class names, IDs, and attributes
- **Data Extraction**: Extracting text, attributes, and handling missing data
- **Data Cleaning**: Converting strings to appropriate data types
- **Error Handling**: Graceful failure and exception management

### Advanced Techniques

- **Pagination**: Handling multi-page content automatically
- **Form Data**: Working with form parameters and query strings
- **Structured Data**: Scraping tables and organized content
- **Data Storage**: Saving to JSON and CSV formats
- **Rate Limiting**: Being respectful with request timing

## 📊 Output Files

After running the script, you'll get:

- `quotes_data.json` - Inspirational quotes with authors and tags
- `books_data.csv` - Book catalog with prices, ratings, and availability
- `countries_data.json` - Country information with population and area data
- `hockey_data.csv` - Historical hockey team statistics

## 📖 Example Outputs

### Quotes Data Sample
```json
{
  "text": "The world as we have created it is a process of our thinking...",
  "author": "Albert Einstein",
  "tags": ["change", "deep-thoughts", "thinking", "world"],
  "page": 1
}
```

### Books Data Sample
```csv
title,price,rating,availability,detail_url,page
"A Light in the Attic",51.77,3,"In stock",http://books.toscrape.com/catalogue/...,1
```

## 🎓 Educational Features

### Code Structure
- **Comprehensive Comments**: Every major operation is explained
- **Modular Design**: Each scraping example is in its own method
- **Best Practices**: Demonstrates proper error handling and respectful scraping

### Learning Progression
1. **Basic Scraping** (Quotes) - Start with simple text extraction
2. **Product Catalogs** (Books) - Handle prices, ratings, and structured data
3. **Form Handling** (Countries/Hockey) - Work with parameters and tables

## ⚖️ Ethical Considerations

### ✅ This Project Demonstrates Good Practices:
- Only scrapes websites designed for educational scraping
- Implements delays between requests (`time.sleep()`)
- Uses reasonable timeout values
- Handles errors gracefully without overwhelming servers
- Includes proper User-Agent headers

### 🚫 Never Do This:
- Scrape websites that prohibit it in their robots.txt or terms of service
- Make too many requests too quickly
- Ignore rate limits or anti-bot measures
- Use scraped data for commercial purposes without permission

## 🔧 Code Examples

### Basic Request Pattern
```python
response = self.session.get(url, timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.content, 'html.parser')
```

### Data Extraction Pattern
```python
quotes = soup.find_all('div', class_='quote')
for quote in quotes:
    text = quote.find('span', class_='text').get_text(strip=True)
    author = quote.find('small', class_='author').get_text(strip=True)
```

### Pagination Handling
```python
next_btn = soup.find('li', class_='next')
if not next_btn:
    break
page += 1
time.sleep(1)  # Be respectful
```

## 🤝 Contributing

This is an educational project! Feel free to:
- Add more scraping examples
- Improve documentation
- Fix bugs or enhance error handling
- Suggest additional practice websites

## 📚 Further Learning

### Recommended Next Steps:
1. Learn about handling JavaScript-rendered content with Selenium
2. Study API integration as an alternative to scraping
3. Explore advanced parsing with XPath
4. Learn about handling cookies and sessions
5. Study legal and ethical aspects of web scraping

### Additional Practice Sites:
- [httpbin.org](https://httpbin.org/) - HTTP testing
- [JSONPlaceholder](https://jsonplaceholder.typicode.com/) - API practice
- [ReqRes](https://reqres.in/) - REST API testing

## 📄 License

This project is for educational purposes. Please respect the terms of service of any website you scrape and always scrape responsibly.

## ⚠️ Disclaimer

This code is for educational purposes only. Always check a website's `robots.txt` file and terms of service before scraping. The practice websites used in this project explicitly allow scraping for educational purposes.

---

**Happy Learning! 🎉**

*Remember: With great scraping power comes great responsibility. Always scrape ethically and respectfully.*