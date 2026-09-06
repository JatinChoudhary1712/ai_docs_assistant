from services.document_service import extract_pages
from services.rag_service import create_chunks
from services.embedding_service import create_embedding, create_embeddings
from services.vector_store import create_index, search
from services.llm_service import generate_answer


pages = extract_pages("storage/documents/doc_f11cc971.pdf")

chunks = create_chunks(pages)

texts = [chunk["text"] for chunk in chunks]

embeddings = create_embeddings(texts)

index = create_index(embeddings)

print("Chunks:", len(chunks))
print("Embeddings shape:", embeddings.shape)
print("FAISS index size:", index.ntotal)


query = "What are the technical skills?"

query_embedding = create_embedding(query)

scores, indices = search(
    index,
    query_embedding,
    top_k=3
)

print("\nSearch Results:")

for score, index_number in zip(scores[0], indices[0]):
    print("\nScore:", score)
    print("Page:", chunks[index_number]["page"])
    print("Text:", chunks[index_number]["text"])


context = "\n\n".join(
    chunks[index_number]["text"]
    for index_number in indices[0]
)

answer = generate_answer(
    context=context,
    question=query
)

print("\nFinal Answer:")
print(answer)