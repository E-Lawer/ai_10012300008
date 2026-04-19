# PART B: CUSTOM RETRIEVAL SYSTEM

## 1. Embedding Pipeline

The system uses OpenAI embeddings to convert both text chunks and user queries into vector representations.

This allows semantic similarity comparison between user queries and stored data.

---

## 2. Vector Storage

A custom vector storage approach was used.

- Embeddings are stored in a Python list
- Each embedding corresponds to a text chunk

This approach avoids the use of external frameworks like FAISS or Chroma, satisfying the requirement for manual implementation.

---

## 3. Top-k Retrieval

The system retrieves the top-k most relevant chunks using similarity scores.

This is implemented by:
- Computing similarity between query and all stored embeddings
- Sorting results
- Returning the top-k matches

---

## 4. Similarity Scoring

Cosine similarity is used to measure the relevance between embeddings.

This ensures that semantically similar text is retrieved, even if exact keywords are not present.

---

## 5. Extension: Simple Query Expansion

A basic query expansion approach was implemented.

- If a user asks "Who won", the system also considers related keywords like "winner" and "victory"
- This improves retrieval accuracy for election-related queries

---

## 6. Failure Case and Fix

### Failure Case:
When asking:
"What is Ghana's total budget?"

The system sometimes fails to retrieve the correct information.

### Reason:
- Relevant data may not exist in the selected chunks
- PDF extraction may miss numeric values

### Fix Implemented:
- Reduced chunk size to improve precision
- Ensured top-k retrieval includes multiple relevant chunks

### Result:
Retrieval quality improved, especially for descriptive questions.