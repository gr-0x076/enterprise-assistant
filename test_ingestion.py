from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_document

# Step 1: Load PDF into Document objects
documents = load_pdf(
    r"C:\Users\grmoh\Downloads\Projects\enterprise_assistant\data\pdfs\IITM BS Degree Programme - Student Handbook (Updated 24042026) - Student version.pdf"
)

print("Total Documents (pages):", len(documents))

# Step 2: Take one page and chunk it
doc = documents[16]  # example: page 17 (index 16)
chunks = chunk_document(doc, chunk_size=50)

print("\nDocument object:")
print(doc)

print("\nChunks:")
for c in chunks:
    print(c)
