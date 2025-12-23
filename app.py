import streamlit as st
import pandas as pd

# --- Plural query detection ---
def is_plural_query(query):
    plural_keywords = ["all", "list", "show me", "give me", "movies", "books", "titles"]
    return any(word in query.lower() for word in plural_keywords)

# --- Fetch multiple items dynamically using existing RAG function ---
def fetch_multiple_items(query):
    results = get_rag_answer(query, top_k=10)  # use your existing function
    if not results:
        return pd.DataFrame([])

    data = []
    for r in results:
        # adjust keys based on what your function returns
        data.append({
            "Title": r.get("title", "N/A"),
            "Content": r.get("content", "N/A"),
            "Year": r.get("year", "N/A")
        })
    return pd.DataFrame(data)

# --- Streamlit UI ---
st.title("RAG Chatbot with Plural Query Support")
query = st.text_input("Ask me something:") 

if query:
    if is_plural_query(query):
        df = fetch_multiple_items(query)
        if not df.empty:
            st.write("Here are the results:")
            st.dataframe(df)
        else:
            st.write("No results found for your query.")
    else:
        answer = get_rag_answer(query, top_k=1)
        if answer:
            st.write(answer[0].get("content", "No answer found."))
        else:
            st.write("No answer found.")
