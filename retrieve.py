
import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-mpnet-base-v2")

# Connect to existing ChromaDB
client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(name="ai_knowledge")

def search_documents(question):
    # Convert question into an embedding
    question_embedding = model.encode(question).tolist()

    # Search for the 3 most relevant chunks
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )

    print("\nQuestion:", question)
    print("\nRetrieved information:\n")

    for i, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]

        print(f"\nResult {i + 1}")
        print("Source:", metadata["source"])
        print("Page:", metadata["page"])
        print("Content:", document[:500])
        print("-" * 50)


if __name__ == "__main__":
    question = input("Ask a question about your documents: ")
    search_documents(question)
