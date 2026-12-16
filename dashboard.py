# Import the required libraries
import streamlit as st
import json
from pathlib import Path
from collections import Counter
from urllib.parse import urlparse


# Define the quality report file path
REPORT_PATH = (
    Path(__file__).parent
    / "data"
    / "quality_report_V3.json"
)


# Load the crawler quality report
def load_quality_report():

    with open(REPORT_PATH, "r", encoding="utf-8") as file:
        report = json.load(file)

    return report


# Count documents from each website
def count_document_sources(documents):

    sources = Counter()

    # Loop through all documents
    for document in documents:

        # Extract the website name from the URL
        url = document["url"]
        domain = urlparse(url).netloc

        # Count documents from this website
        sources[domain] += 1

    return sources


# Display the dashboard
def show_dashboard(documents):

    # Display the dashboard title
    st.title("Live Dashboard")

    st.caption(
        "Monitor document collection and search engine performance."
    )

    # Calculate document statistics
    total_documents = len(documents)
    sources = count_document_sources(documents)
    total_sources = len(sources)

    # Calculate the average document length
    total_words = 0

    for document in documents:
        total_words += len(document["text"].split())

    if total_documents > 0:
        average_words = total_words / total_documents
    else:
        average_words = 0

    # Create three columns for the main statistics
    col1, col2, col3 = st.columns(3)

    # Display the total number of documents
    with col1:
        st.metric(
            "Total Documents",
            total_documents
        )

    # Display the number of websites
    with col2:
        st.metric(
            "Total Sources",
            total_sources
        )

    # Display the average document length
    with col3:
        st.metric(
            "Average Words",
            round(average_words)
        )

    st.divider()

    # Display document distribution
    st.subheader("Document Sources")

    # Display the number of documents per website
    if sources:
        st.bar_chart(dict(sources))
    else:
        st.info("No documents available.")

    st.divider()

    # Display crawler quality information
    st.subheader("Crawler Quality Report")

    try:

        # Load the quality report
        report = load_quality_report()

        # Get the target and collected document counts
        target = report.get("target", 0)
        collected = report.get("total", 0)

        # Create two columns
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Target Documents", target)

        with col2:
            st.metric("Collected Documents", collected)

        # Calculate collection progress
        if target > 0:

            progress = min(collected / target, 1.0)

            st.progress(progress)

            st.caption(
                f"Collection Progress: {progress * 100:.1f}%"
            )

        # Get scraping errors from the report
        scraping_errors = report.get("scraping_errors", {})

        # Display scraping error statistics
        st.subheader("Scraping Errors")

        if scraping_errors:
            st.bar_chart(scraping_errors)
        else:
            st.success("No scraping errors reported.")

    except (OSError, ValueError) as error:

        st.warning(
            f"Quality report is unavailable: {error}"
        )

    st.divider()

    # Prepare the evaluation section
    st.subheader("Search Engine Evaluation")

    st.info(
        "Evaluation results will be available "
        "after integration with the evaluation module."
    )

    st.divider()

    # Prepare the live crawling section
    st.subheader("Live Crawling")

    st.button(
        "Start Crawling",
        disabled=True
    )

    st.caption(
        "Live crawling will be enabled "
        "after integration with the crawler module."
    )