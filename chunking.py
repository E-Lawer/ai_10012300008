def chunk_text(data, chunk_size=200):
    chunks = []

    for item in data:
        words = item.split()
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)

    return chunks