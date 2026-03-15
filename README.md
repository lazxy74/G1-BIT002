# BIT002 Final Project - Book Data Scraper & Visualizer

This project is the final assignment for the G1 course. 

This project scrapes book data from [Books to Scrape](https://books.toscrape.com/), saves category-based datasets as CSV files, and generates visual analysis charts.

## Project Overview

The project includes three core modules:

- `book_categories.py`: Stores the full list of supported book genres.
- `data_scraper.py`: Scrapes title, price, rating, and description for a selected genre.
- `data_visualizer.py`: Creates distribution and relationship charts from collected data.

The generated datasets and figures are saved in the `books/` folder.

## Details

- Scrape one selected genre from Books to Scrape.
- Extract:
  - Book title
  - Price
  - Star rating (converted to numeric score 1-5)
  - Book description
- Save results to CSV in UTF-8 format.
- Visualize:
  - Price distribution and rating distribution (`figure 1.png`)
  - Word count vs price and word count vs rating (`figure 2.png`)
