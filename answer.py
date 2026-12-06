import chromadb
from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Load embedding model
print("Loading embedding model...")
embedding_model = SentenceTransformer("all-mpnet-base-v2")

# Connect to ChromaDB
db_client = chromadb.PersistentClient(path="chroma_db")
collection = db_client.get_collection(name="ai_knowledge")



def ask_question(question):

    # Convert question into an embedding
    question_embedding = embedding_model.encode(question).tolist()

    # Retrieve the 3 most relevant chunks
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=5
    )

    # Prepare retrieved context
    context = ""
    sources = []

    for i, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]
        context += document + "\n\n"

        source = f'{metadata["source"]}, Page {metadata["page"]}'
        if source not in sources:
            sources.append(source)

    # Create a prompt for Gemini
    prompt = f"""
You are an AI Knowledge Assistant.

Your task is to answer the user's question using
ONLY the retrieved document context.

Instructions:
1. Use only information present in the context.
2. Do not add facts from your general knowledge.
3. Explain the answer in simple and clear language.
4. If the context does not contain enough information,
   clearly say that the documents do not provide
   sufficient information.
5. Do not invent facts, examples, or references.

Retrieved Context:
{context}

User Question:
{question}

Provide a clear and accurate answer.
"""

    # Generate answer using Gemini
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text

    except Exception as e:
        raise RuntimeError(f"Gemini API Error: {e}")

      # Hide sources when the documents cannot answer the question
    answer_lower = answer.lower()

    if any(phrase in answer_lower for phrase in [
        "do not contain enough information",
        "does not contain enough information",
        "not enough information",
        "insufficient information",
        "do not provide sufficient information",
        "does not provide sufficient information",
        "no information about"
    ]):
        sources = []

    return answer, sources


if __name__ == "__main__":
    question = input("\nAsk your question: ")
    answer, sources = ask_question(question)

    print("\nANSWER:")
    print(answer)

    print("\nSOURCES:")
    for source in sources:
        print("-", source)
