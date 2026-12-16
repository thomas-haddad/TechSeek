# Import the required libraries
import streamlit as st
import html
from pathlib import Path
from urllib.parse import urlparse

# Import the autocomplete component
from streamlit_searchbox import st_searchbox

# Import the search engine functions
from search_engine import load_documents, search_documents

# Import the dashboard function
from dashboard import show_dashboard

# Import the user interface helper functions
from ui_helpers import (
    highlight_keywords,
    generate_suggestions,
    get_autocomplete_suggestions
)


# Configure the browser page
st.set_page_config(
    page_title="TechSeek",
    page_icon="🔍",
    layout="wide"
)


# Load the CSS design file
css_path = Path(__file__).parent / "style.css"

with open(css_path, "r", encoding="utf-8") as file:
    css = file.read()

# Apply the CSS design
st.html(f"<style>{css}</style>")


# Load the documents
try:

    documents = load_documents()

except (OSError, ValueError) as error:

    st.error(f"Could not load documents: {error}")
    st.stop()


# Create the navigation sidebar
with st.sidebar:

    st.title("TechSeek")

    st.caption("Technical Search Engine")

    st.divider()

    # Select the application page
    page = st.radio(
        "Navigation",
        ["Search", "Dashboard"]
    )

    st.divider()

    # Display the number of available documents
    st.metric(
        "Available Documents",
        len(documents)
    )

    st.divider()

    st.caption("Information Retrieval Project")


# Initialize session state
if "results" not in st.session_state:
    st.session_state.results = []

if "last_query" not in st.session_state:
    st.session_state.last_query = ""

if "searched" not in st.session_state:
    st.session_state.searched = False

# Save the algorithm used in the last search
if "last_algorithm" not in st.session_state:
    st.session_state.last_algorithm = "Keyword Matching (Demo)"


# Display the dashboard page
if page == "Dashboard":

    show_dashboard(documents)

    # Stop displaying the search page
    st.stop()


# Display the search engine name
st.html(
    '<div class="brand-title">TechSeek</div>'
)


# Display the search engine description
st.html(
    '<div class="brand-subtitle">'
    'Discover technical knowledge'
    '</div>'
)


# Display the current integration status
st.info(
    "Demo Mode: Keyword Matching is available. "
    "TF-IDF and BM25 are awaiting integration."
)


# Generate autocomplete suggestions
suggestions = generate_suggestions(documents)


# Display the total number of documents
st.caption(f"Available Documents: {len(documents)}")


# Find autocomplete suggestions
def autocomplete_search(search_term):

    # Remove unnecessary spaces
    search_term = search_term.strip()

    # Return no suggestions for an empty query
    if not search_term:
        return []

    # Return matching suggestions
    return get_autocomplete_suggestions(
        search_term,
        suggestions
    )


# Create the search area
with st.container(border=True):

    st.write("Search")

    # Create the autocomplete search box
    query = st_searchbox(
        autocomplete_search,
        key="techseek_searchbox",
        placeholder="Search for Python, AI, JavaScript...",
        default_use_searchterm=True,
        default_options=[],
        clear_on_submit=False,
        edit_after_submit="option",
        debounce=200,

        # Hide the empty autocomplete dropdown
        style_overrides={
            "searchbox": {
                "optionEmpty": "hidden"
            }
        }
    )

    # Create two columns for search settings
    col1, col2 = st.columns(2)

    # Select the ranking algorithm
    with col1:

        algorithm = st.selectbox(
            "Ranking Algorithm",
            [
                "Keyword Matching (Demo)",
                "TF-IDF",
                "BM25"
            ]
        )

    # Select the maximum number of results
    with col2:

        top_x = st.selectbox(
            "Number of Results",
            [5, 10, 20, 50],
            index=1
        )

    # Create the search button
    search_button = st.button(
        "Search",
        type="primary"
    )


# Execute the search
if search_button:

    # Clear previous search information
    st.session_state.results = []
    st.session_state.last_query = ""
    st.session_state.searched = False

    # Check if the search query is empty
    if not query or not query.strip():

        st.warning("Please enter a search query.")

    else:

        # Remove unnecessary spaces
        query = query.strip()

        try:

            # Search using the selected algorithm
            results = search_documents(
                documents,
                query,
                top_x,
                algorithm
            )

            # Save the search results
            st.session_state.results = results
            st.session_state.last_query = query
            st.session_state.last_algorithm = algorithm
            st.session_state.searched = True

        # Handle algorithms that are not connected yet
        except NotImplementedError as error:

            st.warning(str(error))

        # Handle invalid algorithm values
        except ValueError as error:

            st.error(str(error))


# Display the saved search results
if st.session_state.searched:

    st.subheader("Search Results")

    # Retrieve the saved search information
    results = st.session_state.results
    last_query = st.session_state.last_query
    last_algorithm = st.session_state.last_algorithm

    # Display the algorithm used for these results
    st.caption(f"Ranking Algorithm: {last_algorithm}")

    # Handle the case of no matching documents
    if not results:

        st.warning("No matching documents found.")

    else:

        # Display the number of returned results
        st.caption(
            f"Showing {len(results)} results for: {last_query}"
        )

        # Loop through the ranked results
        for rank, result in enumerate(results, start=1):

            # Highlight matching words in the title
            title = highlight_keywords(
                result["title"],
                last_query
            )

            # Highlight matching words in the snippet
            snippet = highlight_keywords(
                result["snippet"],
                last_query
            )

            # Escape the URL for safe HTML display
            url = html.escape(result["url"], quote=True)

            # Get the ranking score
            score = result["score"]

            # Select the correct score label
            if last_algorithm == "Keyword Matching (Demo)":
                score_label = "Matching Score"
            else:
                score_label = "Ranking Score"

            # Validate the article URL
            parsed_url = urlparse(result["url"])

            # Create an empty article button
            article_button = ""

            # Create a button only for valid web links
            if (
                parsed_url.scheme in ["http", "https"]
                and parsed_url.netloc
            ):

                article_button = f"""
                <a class="article-button"
                   href="{url}"
                   target="_blank"
                   rel="noopener noreferrer">
                    Open Article
                </a>
                """

            # Create the complete result card
            card = f"""
            <div class="result-card">

                <div class="result-rank">
                    Result #{rank}
                </div>

                <div class="result-title">
                    {title}
                </div>

                <div class="result-url">
                    {url}
                </div>

                <div class="result-snippet">
                    {snippet}
                </div>

                <div class="result-score">
                    {score_label}: {score:.3f}
                </div>

                {article_button}

            </div>
            """

            # Display the result card
            st.html(card)