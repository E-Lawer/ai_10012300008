from data_loader import load_csv, load_pdf
from chunking import chunk_text
from embeddings import get_embeddings
from retrieval import retrieve
from prompt import build_prompt
import os

from openai import OpenAI

# 🔑 PUT YOUR API KEY HERE TOO
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------- LOAD DATA ----------------
csv_data = load_csv("Ghana_Election_Result.csv")
pdf_data = load_pdf("Ghana_Budget.pdf")

data = csv_data + pdf_data

# ---------------- CHUNK ----------------
chunks = chunk_text(data)

# ---------------- EMBEDDINGS ----------------
embeddings = get_embeddings(chunks)

# ---------------- USER INPUT ----------------
query = input("Ask a question: ")

# ---------------- EMBED QUERY ----------------
query_embedding = get_embeddings([query])[0]

# ---------------- RETRIEVE ----------------
results = retrieve(query_embedding, embeddings, chunks)

context = "\n".join([chunk for score, chunk in results])

# ---------------- BUILD PROMPT ----------------
prompt = build_prompt(context, query)

# ---------------- OPENAI RESPONSE ----------------
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\n--- ANSWER ---")
print(response.choices[0].message.content)