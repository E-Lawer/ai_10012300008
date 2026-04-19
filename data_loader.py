import pandas as pd
import PyPDF2


def load_csv(file_path):
    df = pd.read_csv(file_path)

    chunks = []
    for _, row in df.iterrows():
        # ✅ Safe column handling
        year = row.get('Year', 'Unknown')
        region = row.get('New Region', row.get('Region', 'Unknown'))
        candidate = row.get('Candidate', 'Unknown')
        party = row.get('Party', 'Unknown')
        votes = row.get('Votes', '0')

        # ✅ Include year in text
        text = f"{year} | {region} | {candidate} | {party} | {votes} votes"
        chunks.append(text)

    return chunks


def load_pdf(file_path):
    text_chunks = []

    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        # ✅ SKIP USELESS PAGES (cover + table of contents)
        for page in reader.pages[5:60]:   # 🔥 THIS IS THE FIX
            content = page.extract_text()

            # ✅ Clean + filter junk
            if content and len(content.strip()) > 100:
                text_chunks.append(content.strip())

    return text_chunks