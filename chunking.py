
from transformers import AutoTokenizer

# Load tokenizer for our embedding model
TOKENIZER = AutoTokenizer.from_pretrained(
    "sentence-transformers/all-mpnet-base-v2"
)


def split_into_chunks(text, chunk_size=350, overlap=50):

    # Convert text into token IDs
    tokens = TOKENIZER.encode(
        text,
        add_special_tokens=False
    )

    chunks = []

    start = 0

    # Move through the text using overlapping token windows
    while start < len(tokens):

        end = start + chunk_size

        chunk_tokens = tokens[start:end]

        # Convert token IDs back into readable text
        chunk_text = TOKENIZER.decode(
            chunk_tokens,
            skip_special_tokens=True
        )

        if chunk_text.strip():
            chunks.append(chunk_text)

        start += chunk_size - overlap

    return chunks
