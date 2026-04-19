# PART F: ARCHITECTURE & SYSTEM DESIGN

# Architecture Diagram

![Architecture](architecture.png)

## 1. Data Flow

The system follows a Retrieval-Augmented Generation (RAG) pipeline:

User → Streamlit UI → Query Input → Embedding → Retrieval → Context Selection → Prompt Construction → OpenAI Model → Response → Display

## 2. Component Interaction

1. User Interface (Streamlit)
- Accepts user queries
- Displays responses

2. Data Loader
- Loads Ghana Election CSV dataset
- Loads Ghana Budget PDF dataset

3. Chunking Module
- Splits large text into smaller chunks for efficient retrieval

4. Embedding Module
- Converts text chunks and user queries into vector representations using OpenAI embeddings

5. Retrieval System
- Calculates similarity between query and stored embeddings
- Returns top-k most relevant chunks

6. Context Builder
- Combines retrieved chunks into a single context block

7. Prompt Builder
- Injects the context into a structured prompt for the language model

8. Language Model (OpenAI)
- Generates the final answer based on the provided context

9. Output Layer
- Displays structured election results or generated answers to the user

## 3. Justification of Design

The RAG architecture is suitable for this domain because:

- It reduces hallucination by grounding responses in real datasets (Election and Budget data)
- It allows accurate question answering using both structured (CSV) and unstructured (PDF) data
- Chunking improves retrieval precision and ensures relevant information is used
- Embeddings enable semantic understanding instead of keyword matching
- Top-k retrieval ensures only the most relevant information is passed to the model
- Streamlit provides a simple and effective interface for user interaction

This design ensures accuracy, efficiency, and scalability for handling real-world datasets.