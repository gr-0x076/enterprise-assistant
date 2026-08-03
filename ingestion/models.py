from dataclasses import dataclass
from typing import Dict

@dataclass
class Document:
    id: str
    source: str
    page: int
    text: str
    metadata: Dict

@dataclass
class Chunk:
    id: str
    source: str
    page: int
    chunk_index: int
    text: str
    metadata: Dict
