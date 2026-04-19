# PART A: DATA ENGINEERING & PREPARATION

## 1. Data Cleaning

The Ghana Election CSV dataset was cleaned by:
- Handling missing or inconsistent column names using safe access methods
- Formatting rows into structured text: Region | Candidate | Party | Votes

The Ghana Budget PDF was processed using PyPDF2:
- Extracted text from all pages
- Ignored pages with no extractable text (None values)

---

## 2. Chunking Strategy

The text was divided into smaller chunks to improve retrieval performance.

- Chunk size: ~100–200 words
- Overlap: minimal (or none)

Justification:
- Smaller chunks improve retrieval accuracy
- Large chunks may include irrelevant information
- Chunking ensures only relevant sections are retrieved

---

## 3. Implementation

Chunking was implemented using a custom function in `chunking.py`, which splits text into manageable segments before embedding.

---

## 4. Comparative Analysis

Different chunk sizes were tested:

- Large chunks:
  - Lower precision
  - More irrelevant data retrieved

- Smaller chunks:
  - Higher accuracy
  - More relevant responses

Conclusion:
Smaller chunk sizes improved retrieval quality and overall system performance.