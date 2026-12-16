# Import libraries for reading JSON files
import json
from pathlib import Path

# Import the snippet helper function
from ui_helpers import create_snippet


# Define the path of the documents file
DATA_PATH = Path(__file__).parent / "data" / "documents_V3.json"


# Load documents from the JSON file
def load_documents():

    with open(DATA_PATH, "r", encoding="utf-8") as file:

        documents = json.load(file)

    return documents


# Search documents using temporary keyword matching
def keyword_search(documents, query, top_x):

    # Prepare the search words
    query_words = query.lower().split()

    # Create an empty results list
    results = []

    # Return no results if the query is empty
    if not query_words:
        return results

    # Search through all documents
    for document in documents:

        # Get the document title and text
        title = document["title"]
        text = document["text"]

        # Combine title and text for matching
        content = (title + " " + text).lower()

        # Count matching query words
        matched_words = 0

        for word in query_words:

            if word in content:
                matched_words += 1

        # Calculate the temporary matching score
        score = matched_words / len(query_words)

        # Keep matching documents only
        if score > 0:

            # Create a snippet near the search words
            snippet = create_snippet(text, query)

            # Store the document information
            result = {
                "doc_id": document["doc_id"],
                "title": title,
                "url": document["url"],
                "snippet": snippet,
                "score": score
            }

            results.append(result)

    # Sort documents by score
    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    # Return the top requested results
    return results[:top_x]


# Select the required search algorithm
def search_documents(
    documents,
    query,
    top_x,
    algorithm="Keyword Matching (Demo)"
):

    # Use the temporary keyword matching algorithm
    if algorithm == "Keyword Matching (Demo)":

        return keyword_search(
            documents,
            query,
            top_x
        )

    # TF-IDF integration will be added later
    elif algorithm == "TF-IDF":

        raise NotImplementedError(
            "TF-IDF is not connected yet."
        )

    # BM25 integration will be added later
    elif algorithm == "BM25":

        raise NotImplementedError(
            "BM25 is not connected yet."
        )

    # Handle unknown algorithms
    else:

        raise ValueError(
            "Unknown ranking algorithm."
        )