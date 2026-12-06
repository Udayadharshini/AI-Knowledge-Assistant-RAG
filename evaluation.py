from answer import ask_question
from google import genai
from dotenv import load_dotenv
import os

# Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


# Same question for both experiments
question = "According to the ChromaDB guide, what are the two deployment options, and what is each option designed for?"
# Experiment 1: Without RAG

def without_rag(question):

    prompt = f"""
    Answer this question using your general knowledge.
    Do not use any external documents.

    Question: {question}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("\nNo-RAG API request failed:", e)
        return None

# Experiment 2: With RAG
def with_rag(question):

    answer, sources = ask_question(question)

    return answer, sources


# Run both experiments
print("\n========== RAG vs NO-RAG EVALUATION ==========")

print("\nQUESTION:")
print(question)


print("\n\n========== WITHOUT RAG ==========")


no_rag_answer = without_rag(question)

if no_rag_answer is not None:

    print(no_rag_answer)

    print("\n\n========== WITH RAG ==========")

    rag_answer, sources = with_rag(question)

    print(rag_answer)

    print("\nSOURCES:")
    for source in sources:
        print("-", source)

    print("\n========== EVALUATION COMPLETED ==========")

else:
    print("\nNo-RAG answer was not generated.")
    print("Evaluation is incomplete. Please try again later.")
