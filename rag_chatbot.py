import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_mcu():
    """Load MCU dataset from CSV"""
    df = pd.read_csv("mcu_movies_expanded.csv")
    df["year"] = pd.to_numeric(df["year"], errors="coerce")  # Ensure year is numeric
    return df


def rag_query(query: str):
    """Hybrid query engine: structured query + fallback to TF-IDF"""

    df = load_mcu()

    # ---------------------------
    # 1. Handle YEAR queries
    # ---------------------------
    # Example: "movies after 2015", "movies before 2020", "movies in 2018"
    match_after = re.search(r"after (\d{4})", query, re.IGNORECASE)
    match_before = re.search(r"before (\d{4})", query, re.IGNORECASE)
    match_in = re.search(r"in (\d{4})", query, re.IGNORECASE)

    if match_after:
        year = int(match_after.group(1))
        results = df[df["year"] > year]
        if not results.empty:
            return results

    if match_before:
        year = int(match_before.group(1))
        results = df[df["year"] < year]
        if not results.empty:
            return results

    if match_in:
        year = int(match_in.group(1))
        results = df[df["year"] == year]
        if not results.empty:
            return results

    # ---------------------------
    # 2. Handle DIRECTOR queries
    # ---------------------------
    match_director = re.search(r"directed by ([a-zA-Z ]+)", query, re.IGNORECASE)
    if match_director:
        director = match_director.group(1).strip().lower()
        results = df[df["director"].str.lower().str.contains(director, na=False)]
        if not results.empty:
            return results

    # ---------------------------
    # 3. Handle ACTOR/CAST queries
    # ---------------------------
    match_actor = re.search(r"with ([a-zA-Z ]+)", query, re.IGNORECASE)
    if match_actor:
        actor = match_actor.group(1).strip().lower()
        results = df[df["cast"].str.lower().str.contains(actor, na=False)]
        if not results.empty:
            return results

    # ---------------------------
    # 4. Fallback → TF-IDF on synopsis
    # ---------------------------
    vect = TfidfVectorizer(stop_words="english")
    X = vect.fit_transform(df["synopsis"].astype(str))
    qvec = vect.transform([query])
    scores = cosine_similarity(qvec, X)[0]
    idx = scores.argmax()

    return df.iloc[idx]  # Single row (Series)


if __name__ == "__main__":
    q = input("Ask about MCU movie: ")
    ans = rag_query(q)
    print(ans)
