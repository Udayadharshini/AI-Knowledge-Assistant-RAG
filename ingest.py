
from pathlib import Path
from pypdf import PdfReader

DATA_FOLDER = Path("data")

def read_pdfs():
    documents = []

    for pdf_file in DATA_FOLDER.glob("*.pdf"):
        reader = PdfReader(pdf_file)

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "text": text,
                    "source": pdf_file.name,
                    "page": page_number
                })

    return documents


if __name__ == "__main__":
    documents = read_pdfs()

    print("PDF reading completed!")
    print("Total pages extracted:", len(documents))

    for document in documents[:3]:
        print("\nSource:", document["source"])
        print("Page:", document["page"])
        print("Text preview:", document["text"][:300])
