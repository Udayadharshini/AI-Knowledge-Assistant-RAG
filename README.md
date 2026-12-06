
# AI Knowledge Assistant – RAG-Based Document Question Answering System

## Project Overview

AI Knowledge Assistant is a Retrieval-Augmented Generation (RAG) application that answers questions using information extracted from PDF documents.

Instead of relying only on the general knowledge of an AI model, the system retrieves relevant information from a document collection and uses it as context to generate answers.

If the documents do not contain sufficient information, the system informs the user rather than intentionally generating an unsupported answer.

## Features

- Extracts text from PDF documents.
- Splits text into overlapping chunks.
- Generates text embeddings using Sentence Transformers.
- Stores embeddings in ChromaDB.
- Retrieves the top 5 relevant chunks for a question.
- Generates context-based answers using Gemini.
- Displays retrieved PDF filenames and page numbers.
- Handles questions that cannot be answered from the documents.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| Google Gemini | Answer generation |
| PyPDF | PDF text extraction |

## System Workflow

1. Upload or place PDF documents in the `data` folder.
2. Extract text from the PDF files.
3. Divide extracted text into chunks with overlap.
4. Generate embeddings for each chunk.
5. Store the embeddings in ChromaDB.
6. Convert the user's question into an embedding.
7. Retrieve the 5 most relevant chunks.
8. Send the retrieved context and question to Gemini.
9. Display the generated answer and source references.

## Project Structure

```text
Document-RAG-Assistant/
│
├── data/              # PDF documents
├── chroma_db/         # Local vector database
├── app.py             # Streamlit application
├── ingest.py          # PDF text extraction
├── chunking.py        # Text chunking
├── build_index.py     # Embedding and indexing
├── retrieve.py        # Document retrieval
├── answer.py          # RAG answer generation
├── evaluation.py      # RAG vs non-RAG comparison
├── requirements.txt   # Python dependencies
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Document-RAG-Assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Create a `.env` file in the project folder:

```text
GEMINI_API_KEY=your_api_key_here
```

Do not share or upload your API key.

### 4. Add PDF documents

Place your PDF files inside the `data` folder.

### 5. Build the vector database

```bash
python ingest.py
python build_index.py
```

### 6. Run the application

```bash
streamlit run app.py
```

## Evaluation

The project includes an evaluation script to compare responses generated with and without retrieved document context.

Initial functional tests:

- A question about an inverted index retrieved relevant information from the PDF documents and displayed source references.
- A question about the 2018 FIFA World Cup was not answered because the information was not available in the document collection.

These are functional tests, not quantitative accuracy measurements.

### RAG vs No-RAG Comparison

A comparison was conducted using the question:

"According to the ChromaDB guide, what are the two deployment options, and what is each option designed for?"

- Without RAG: Gemini generated an answer using its general knowledge.
- With RAG: The system retrieved relevant chunks from chromadb_guide.pdf and generated an answer using the retrieved context.

**RAG result:**
- Local: Development and prototyping.
- Client/Server: Production.

The RAG response also displayed the retrieved PDF filenames and page numbers.

This experiment demonstrates document-grounded answer generation and source attribution. It is a functional comparison, not a quantitative accuracy measurement.

## Future Improvements

- Evaluate retrieval quality using a labelled question-answer dataset.
- Measure answer relevance and factual grounding.
- Improve document upload and management.
- Support additional document formats.
- Improve source verification and citation display.

## Author

Developed as part of an AI / Generative AI internship project.
