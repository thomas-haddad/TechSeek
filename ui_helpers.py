# Import libraries for text processing and safe HTML
import re
import html


# Create a short snippet near the search words
def create_snippet(text, query, max_length=250):

    # Prepare the search words
    query_words = query.lower().split()

    # Convert the document text to lowercase
    lower_text = text.lower()

    # Store the positions of matching words
    positions = []

    # Find each search word inside the document
    for word in query_words:

        position = lower_text.find(word)

        if position != -1:
            positions.append(position)

    # Start the snippet near the first matching word
    if positions:
        start = max(0, min(positions) - 60)
    else:
        start = 0

    # Calculate the end of the snippet
    end = start + max_length

    # Extract the snippet
    snippet = text[start:end]

    # Add dots before the snippet if needed
    if start > 0:
        snippet = "..." + snippet

    # Add dots after the snippet if needed
    if end < len(text):
        snippet = snippet + "..."

    return snippet


# Highlight matching search words
def highlight_keywords(text, query):

    # Split the query into words
    query_words = query.split()

    # Return safe text if the query is empty
    if not query_words:
        return html.escape(text)

    # Sort longer words first
    query_words.sort(key=len, reverse=True)

    # Escape special characters
    escaped_words = []

    for word in query_words:
        escaped_words.append(re.escape(word))

    # Create the search pattern
    pattern = "|".join(escaped_words)

    # Split matching and non-matching text
    parts = re.split(
        f"({pattern})",
        text,
        flags=re.IGNORECASE
    )

    # Store the highlighted text
    highlighted_text = ""

    for index, part in enumerate(parts):

        # Escape HTML characters
        safe_part = html.escape(part)

        # Highlight matching words
        if index % 2 == 1:
            highlighted_text += f"<mark>{safe_part}</mark>"
        else:
            highlighted_text += safe_part

    return highlighted_text


# Generate search suggestions from document titles
def generate_suggestions(documents):

    # Use a set to avoid duplicate words
    suggestions = set()

    # Common words to exclude from suggestions
    stop_words = {
        "the", "and", "for", "with", "from",
        "this", "that", "your", "you", "how",
        "what", "are", "was", "can", "will",
        "into", "about", "why", "when", "not",
        "all", "our", "their", "has", "have"
    }

    # Loop through all documents
    for document in documents:

        # Get the document title
        title = document["title"]

        # Extract words from the title
        words = re.findall(
            r"[A-Za-z][A-Za-z0-9+#.-]*",
            title
        )

        # Add useful words to the suggestions
        for word in words:

            word = word.lower().strip(".-")

            if len(word) >= 2 and word not in stop_words:
                suggestions.add(word)

    # Return the sorted suggestions
    return sorted(suggestions)


# Find suggestions that start with the typed letters
def get_autocomplete_suggestions(query, suggestions):

    # Clean the typed query
    query = query.strip().lower()

    # Do not show suggestions before typing two characters
    if len(query) < 2:
        return []

    # Store matching suggestions
    matches = []

    # Find words that start with the typed query
    for suggestion in suggestions:

        if suggestion.startswith(query):
            matches.append(suggestion)

    # Return a maximum of five suggestions
    return matches[:5]