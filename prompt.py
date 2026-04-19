def build_prompt(context, question):
    return f"""
You are an AI assistant. Answer the question ONLY using the provided context.

If the answer is not in the context, say:
"I could not find the answer in the provided data."

Context:
{context}

Question:
{question}

Answer:
"""