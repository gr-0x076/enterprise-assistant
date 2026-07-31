import os
import json
from PyPDF2 import PdfReader
from ingestion.models import Document

def load_pdf(file_path):
    """Load a single PDF and return list[Document] (one per page)."""
    documents = []
    filename = os.path.basename(file_path)
    reader = PdfReader(file_path)

    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        doc_id = f"{filename}_page_{page_num}"

        document = Document(
            id=doc_id,
            source=filename,
            page=page_num,
            text=text,
            metadata={}
        )
        documents.append(document)

    return documents


def print_stats(documents, filename):
    """Print statistics for a PDF after ingestion."""
    num_pages = len(documents)
    total_chars = sum(len(doc.text) for doc in documents)
    total_words = sum(len(doc.text.split()) for doc in documents)

    print(filename)
    print("Pages      :", num_pages)
    print("Characters :", total_chars)
    print("Words      :", total_words)


def save_documents(documents, output_path):
    """Save processed documents as JSON in /processed/."""
    dicts = [doc.__dict__ for doc in documents]
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(dicts, f, ensure_ascii=False, indent=2)


def ingest_folder(pdf_folder, processed_folder):
    """Process all PDFs in a folder."""
    for filename in os.listdir(pdf_folder):
        if filename.endswith(".pdf"):
            file_path = os.path.join(pdf_folder, filename)
            documents = load_pdf(file_path)
            print_stats(documents, filename)

            output_path = os.path.join(processed_folder, filename.replace(".pdf", ".json"))
            save_documents(documents, output_path)
if __name__ == "__main__":
    pdf_folder = "data/pdfs"
    processed_folder = "processed"
    ingest_folder(pdf_folder, processed_folder)
