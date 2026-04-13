import re
from pathlib import Path
from typing import List, Optional

from app.models import Dependency


VERSION_PATTERN = re.compile(
    r"^\s*([A-Za-z0-9_.\-]+)\s*(==|>=|<=|>|<|~=)?\s*([A-Za-z0-9*_.\-]+)?\s*$"
)


def parse_requirement_line(line: str) -> Optional[Dependency]:
    cleaned = line.strip()

    if cleaned == "":
        return None

    if cleaned.startswith("#"):
        return None

    match = VERSION_PATTERN.match(cleaned)

    if not match:
        return Dependency(
            name="INVALID",
            operator=None,
            version=None,
            raw_line=cleaned
        )

    name, operator, version = match.groups()

    return Dependency(
        name=name,
        operator=operator,
        version=version,
        raw_line=cleaned
    )


def parse_requirements_file(file_path: str) -> List[Dependency]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"requirements.txt bulunamadı: {file_path}")

    dependencies: List[Dependency] = []

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            parsed = parse_requirement_line(line)
            if parsed is not None:
                dependencies.append(parsed)

    return dependencies