from dataclasses import dataclass

@dataclass
class Document:
    id: str
    source: str
    page: int
    text: str
    metadata: dict
