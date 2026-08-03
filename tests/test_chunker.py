from ingestion.models import Document
from ingestion.chunker import chunk_document

doc = Document(
    id="acad_p17",
    source="Academic Handbook.pdf",
    page=17,
    text="Students must maintain 75% attendance. Scholarships require compliance with attendance rules. Exam registration also depends on attendance.",
    metadata={"section": "Policies"}
)

chunks = chunk_document(doc, chunk_size=10)

for c in chunks:
    print(c)
