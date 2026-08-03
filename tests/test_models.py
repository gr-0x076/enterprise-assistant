# test_models.py
from ingestion.models import Document, Chunk

doc = Document(
    id="acad_p17",
    source="Academic Handbook.pdf",
    page=17,
    text="Attendance Policy ... Scholarship Rules ...",
    metadata={"section": "Policies"}
)

chunk = Chunk(
    id="acad_p17_c3",
    source=doc.source,
    page=doc.page,
    chunk_index=3,
    text="Students must maintain 75% attendance...",
    metadata={"section": "Scholarship"}
)

print(doc)
print(chunk)
