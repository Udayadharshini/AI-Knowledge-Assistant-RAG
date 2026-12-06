
from sentence_transformers import SentenceTransformer
import chromadb

from ingest import read_pdfs
from chunking import split_into_chunks

# Read PDF documents
documents = read_pdfs()

# Load embedding model
print("Loading embedding model...")
model = SentenceTransformer("all-mpnet-base-v2")

# Create local ChromaDB database
client = chromadb.PersistentClient(path="chroma_db")

try:
    client.delete_collection(name="ai_knowledge")
except Exception:
    pass

collection = client.create_collection(
    name="ai_knowledge"
)

all_chunks = []
all_ids = []
all_metadata = []

# Split documents into chunks
for document in documents:
    chunks = split_into_chunks(document["text"])

    for index, chunk in enumerate(chunks):
        all_chunks.append(chunk)

        all_ids.append(
            f'{document["source"]}_{document["page"]}_{index}'
        )

        all_metadata.append({
            "source": document["source"],
            "page": document["page"]
        })

# Generate embeddings and store in ChromaDB
print("Creating embeddings...")

embeddings = model.encode(all_chunks).tolist()

collection.upsert(
    ids=all_ids,
    documents=all_chunks,
    embeddings=embeddings,
    metadatas=all_metadata
)

print("Indexing completed!")
print("Total chunks stored:", len(all_chunks))
print("ChromaDB database created successfully!")
