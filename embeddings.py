from openai import OpenAI
import os

# 🔑 PUT YOUR API KEY HERE
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
def get_embeddings(texts):
    clean_texts = [str(t) for t in texts if t and str(t).strip()]

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=clean_texts
    )

    return [item.embedding for item in response.data]