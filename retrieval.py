import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


import numpy as np

def retrieve(query_embedding, embeddings, chunks, query_text="", top_k=5):
    scores = np.dot(embeddings, query_embedding)

    results = list(zip(scores, chunks))

    # 🔥 DOMAIN-SPECIFIC BOOST
    boosted_results = []
    for score, chunk in results:
        boost = 0

        if "region" in query_text.lower():
            if any(region in chunk.lower() for region in query_text.lower().split()):
                boost += 0.1  # small boost

        boosted_results.append((score + boost, chunk))

    boosted_results.sort(key=lambda x: x[0], reverse=True)

    return boosted_results[:top_k]