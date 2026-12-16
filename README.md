# TechSeek - Technical Search Engine

## Project Overview

TechSeek is an academic search engine project developed
for the Information Retrieval (IR) course.

The project aims to help users search and retrieve
relevant technical articles.

## Task 4 - Search UI & Advanced UI/UX

### Completed Features

- Modern Search Interface
- Search Box and Search Button
- Top X Results Selection
- Ranked Search Results
- Document Title and URL
- Document Snippet
- Matching Score
- Keyword Highlighting
- Autocomplete
- Algorithm Selection Interface
- Dashboard
- Document Statistics
- Document Source Charts
- Crawler Quality Report
- Dark Theme

### Pending Integration

- TF-IDF Ranking
- BM25 Ranking
- Evaluation Metrics and Charts
- Live Crawling
- Final Integration and Testing

## Technologies Used

- Python
- Streamlit
- Streamlit Searchbox
- HTML
- CSS
- JSON

## Project Structure

```text
TechSeek/
├── .streamlit/
│   └── config.toml
├── data/
├── app.py
├── dashboard.py
├── search_engine.py
├── ui_helpers.py
├── style.css
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## Current Status

The interface currently uses 200 collected technical
documents and a temporary keyword matching engine.

TF-IDF, BM25, evaluation, and live crawling are
awaiting integration with the other team modules.

## Project Information

- Course: Information Retrieval
- Project: Technical Search Engine
- Team Size: 5 Members
- Status: Under Development
