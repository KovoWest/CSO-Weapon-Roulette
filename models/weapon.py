"""무기 도메인 모델."""

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class Weapon:
    """확인되지 않은 실제 게임 정보 대신 사용자가 입력할 수 있는 무기 레코드."""

    id: str
    name: str
    category: str
    grade: str
    image_path: str = ""
    weight: float = 1.0
    enabled: bool = True
    note: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Weapon":
        return cls(
            id=str(data["id"]), name=str(data["name"]),
            category=str(data.get("category", "기타")), grade=str(data.get("grade", "미분류")),
            image_path=str(data.get("image_path", "")), weight=float(data.get("weight", 1.0)),
            enabled=bool(data.get("enabled", True)), note=str(data.get("note", "")),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

