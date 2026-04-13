from dataclasses import dataclass
from typing import Optional


@dataclass
class Dependency:
    name: str
    operator: Optional[str]
    version: Optional[str]
    raw_line: str