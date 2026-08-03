# ingestion/chunker.py

from typing import List
from ingestion.models import Document, Chunk

def chunk_document(doc: Document, chunk_size: int = 200) -> List[Chunk]:
    """
    Split a Document into fixed-size Chunks.
    
    Args:
        doc: Document object
        chunk_size: number of words per chunk
    
    Returns:
        List of Chunk objects
    """
    words = doc.text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size):
        chunk_text = " ".join(words[i:i+chunk_size])
        chunk_id = f"{doc.id}_c{i//chunk_size+1}"
        
        chunk = Chunk(
            id=chunk_id,
            source=doc.source,
            page=doc.page,
            chunk_index=i//chunk_size+1,
            text=chunk_text,
            metadata=doc.metadata
        )
        chunks.append(chunk)
    
    return chunks
