from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


DocType = Literal["note", "sop", "experiment"]


@dataclass
class ProcessDocument:
    doc_id: str
    title: str
    doc_type: DocType
    content: str
    tags: list[str]
