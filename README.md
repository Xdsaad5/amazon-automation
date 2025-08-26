# Amazon Selenium Automation

This project is a Python script that uses Selenium to perform automated actions on Amazon.com.

## Features
- Opens Amazon homepage
- Searches for a product (default: `laptop`)
- Scrolls down to load product results
- Collects product images from search results
- Clicks the first product image to open its detail page
- Runs on a daily schedule at a fixed time

## Requirements
- Python 3.9+
- Google Chrome browser
- ChromeDriver (handled automatically by `webdriver-manager`)

## Installation
1. Clone this repository or download the script.
2. Install required dependencies:
   ```bash
   pip install selenium schedule webdriver-manager
