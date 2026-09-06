def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50
):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

    return chunks


def create_chunks(pages, chunk_size=500, overlap=50):

    chunks = []

    for page in pages:

        page_chunks = chunk_text(
            page["text"],
            chunk_size,
            overlap
        )

        for chunk in page_chunks:

            chunks.append({
                "text": chunk,
                "page": page["page"]
            })

    return chunks