# Experiment Logs

## Objective
To build a Retrieval-Augmented Generation (RAG) system that answers questions about:
- Ghana Election Results (CSV data)
- Ghana Budget (PDF data)

---

## Experiment 1: Loading Election Data (CSV)

**Action:**
- Loaded Ghana election dataset using pandas

**Observation:**
- Data loaded successfully
- Some columns had inconsistent naming

**Fix:**
- Used `.get()` method to handle missing column names

**Result:**
- Election data processed correctly into text chunks

---

## Experiment 2: Loading Budget Data (PDF)

**Action:**
- Used PyPDF2 to extract text from the budget PDF

**Observation:**
- Some pages returned `None`
- Text extraction was not always clean

**Fix:**
- Added check to ignore `None` pages

**Result:**
- Budget text successfully extracted and split into chunks

---

## Experiment 3: Chunking Text

**Action:**
- Split text into smaller chunks

**Observation:**
- Large chunks reduced retrieval accuracy

**Fix:**
- Reduced chunk size for better precision

**Result:**
- Improved relevance of retrieved results

---

## Experiment 4: Embeddings

**Action:**
- Generated embeddings for chunks and queries

**Observation:**
- Faced issues with incompatible libraries (SentenceTransformers, HuggingFace errors)

**Fix:**
- Removed conflicting libraries
- Switched to OpenAI embeddings

**Result:**
- Embeddings worked successfully

---

## Experiment 5: Retrieval System

**Action:**
- Implemented similarity search using embeddings

**Observation:**
- Initially returned irrelevant chunks

**Fix:**
- Adjusted retrieval logic to return top-k relevant chunks

**Result:**
- Retrieval became accurate

---

## Experiment 6: Prompt Construction

**Action:**
- Combined retrieved chunks into context
- Built structured prompt

**Observation:**
- Without context, answers were incorrect

**Fix:**
- Injected retrieved context into prompt

**Result:**
- Answers became more accurate and grounded

---

## Experiment 7: UI Testing (Streamlit)

**Action:**
- Built UI for user interaction

**Observation:**
- Initial UI was not user-friendly

**Fix:**
- Improved layout and added structured output (winner, party, votes)

**Result:**
- Clean and readable interface

---

## Experiment 8: Error Handling

**Action:**
- Tested different failure scenarios

**Issues Encountered:**
- API errors (invalid key)
- Missing files
- Empty queries

**Fix:**
- Added error handling for:
  - Empty input
  - Missing data
  - API failures

**Result:**
- Application became stable

---

## Conclusion

The system was successfully developed using a manual RAG pipeline.  
Key improvements included:
- Better chunking strategy
- Reliable embeddings
- Accurate retrieval
- Structured response formatting

The final system is able to answer both election and budget-related questions effectively.