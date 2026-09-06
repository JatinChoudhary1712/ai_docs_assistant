from services.rag_service import chunk_text

text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

chunks = chunk_text(
    text,
    chunk_size=10,
    overlap=3
)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}: {chunk}")