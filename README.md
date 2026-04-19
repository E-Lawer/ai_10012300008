# Ghana Election & Budget AI

This project is an AI-powered system that answers questions about:
- Ghana Election Results
- Ghana 2025 Budget

## Features
- Uses Retrieval-Augmented Generation (RAG)
- Supports CSV (Election Data)
- Supports PDF (Budget Data)
- Provides structured answers for election queries

## 🔑 Environment Setup

This project requires an OpenAI API key to run.

1. Create a `.env` file in the root folder
2. Add your API key

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Run the app:
python -m streamlit run app.py

## 🔍 Suggested Test Queries

To evaluate the system, try the following:

### ✅ Election Queries
- Who won in Ashanti Region?
- Who won in Greater Accra Region in 2016?
- Who won in Volta Region in 2012?


### ⚠️ Adversarial Queries (Important)
- Who won the election?

👉 The system will prompt:
"Please specify a region (e.g., Ashanti Region)"

This demonstrates handling of ambiguous queries.

### 📊 Budget Queries
- Summarize the Ghana 2025 budget?
- What sectors are mentioned in the Ghana budget?

### 🚫 Out-of-Scope Query
- What is Ghana’s GDP in 2030?

👉 The system will respond:
"I could not find the answer in the provided data."
