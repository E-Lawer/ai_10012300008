import streamlit as st
from data_loader import load_csv, load_pdf
from chunking import chunk_text
from embeddings import get_embeddings
from retrieval import retrieve
from prompt import build_prompt
from openai import OpenAI
import os

# ---------------- API ----------------
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# ---------------- UI ----------------
st.set_page_config(page_title="Ghana Election & Budget AI")
st.title("📊 Ghana Election & Budget Intelligence AI")
st.caption("💬 Ask questions about Ghana elections and budget data")

# ---------------- LOAD DATA ----------------
data_csv = load_csv("Ghana_Election_Result.csv")
data_pdf = load_pdf("Ghana_Budget.pdf")

data = data_csv + data_pdf

if len(data) == 0:
    st.error("No data loaded. Check your files.")
    st.stop()

chunks = chunk_text(data)
embeddings = get_embeddings(chunks)

# ---------------- INPUT ----------------
query = st.text_input("Ask a question:")

# Simple query expansion
if query and "win" in query.lower():
    query += " winner victory election"

# ---------------- MAIN LOGIC ----------------
if st.button("Submit"):

    if not query.strip():
        st.warning("Please enter a question")
        st.stop()

    # ---------------- EMBEDDING ----------------
    query_embedding = get_embeddings([query])[0]

    # ---------------- RETRIEVE ----------------
    results = retrieve(query_embedding, embeddings, chunks, query)

    if len(results) == 0:
        st.error("No results found")
        st.stop()

    # ---------------- CONTEXT ----------------
    context = "\n".join([chunk for score, chunk in results])

    # ---------------- PROMPT ----------------
    prompt = build_prompt(context, query)

    with st.expander("Final Prompt Sent to LLM"):
        st.write(prompt)

    # ---------------- OPENAI RESPONSE ----------------
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response.choices[0].message.content

    # ---------------- OUTPUT LOGIC ----------------
    query_lower = query.lower()

    if "who" in query_lower or "winner" in query_lower or "won" in query_lower:

        # Require region
        if "region" not in query_lower:
            st.warning("⚠️ Please specify a region (e.g., Ashanti Region)")
            st.stop()

        try:
            # ✅ CORRECT WINNER LOGIC (FULL DATA)
            all_candidates = []

            for chunk in chunks:
                parts = [p.strip() for p in chunk.split("|")]

                if len(parts) < 5:
                    continue

                year, region, candidate, party, votes = parts

                # match region
                if region.lower() not in query_lower:
                    continue

                # match year if provided
                years = ["1992","1996","2000","2004","2008","2012","2016","2020"]
                if any(y in query_lower for y in years):
                    if year not in query:
                        continue

                try:
                    vote_count = int(votes.split()[0])
                except:
                    continue

                all_candidates.append((vote_count, year, region, candidate, party, votes))

            if len(all_candidates) == 0:
                st.warning("No matching data found")
                st.stop()

            best = max(all_candidates, key=lambda x: x[0])

            vote_count, year, region, candidate, party, votes = best

            st.subheader("🏆 Winner")
            st.success(candidate)

            col1, col2 = st.columns(2)

            with col1:
                st.info(f"Party: {party}")
            with col2:
                st.info(f"Votes: {votes}")

            st.write(f"📍 Region: {region}")
            st.write(f"📅 Year: {year}")

        except:
            st.subheader("Answer")
            st.write(answer)

    else:
        st.subheader("Answer")
        st.write(answer)

    # ---------------- DEBUG ----------------
    with st.expander("Context Used"):
        st.write(context)

    with st.expander("Retrieved Data + Scores"):
        for score, chunk in results:
            st.write(f"Score: {score:.4f}")
            st.write(chunk)
            st.write("------")