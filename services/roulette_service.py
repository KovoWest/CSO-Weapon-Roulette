"""무작위 추첨 비즈니스 로직."""

import random

from models.weapon import Weapon


class RouletteService:
    """필터, 제외 목록, 중복 방지, 가중치 추첨을 처리한다."""

    def draw(self, weapons: list[Weapon], category: str = "전체", grade: str = "전체", excluded: set[str] | None = None, used: set[str] | None = None, weighted: bool = False) -> Weapon:
        excluded = excluded or set()
        used = used or set()
        candidates = [w for w in weapons if w.enabled and w.id not in excluded and w.id not in used and (category == "전체" or w.category == category) and (grade == "전체" or w.grade == grade)]
        if not candidates and used:
            candidates = [w for w in weapons if w.enabled and w.id not in excluded and (category == "전체" or w.category == category) and (grade == "전체" or w.grade == grade)]
        if not candidates:
            raise ValueError("현재 조건에 맞는 추첨 가능한 무기가 없습니다.")
        return random.choices(candidates, weights=[max(w.weight, 0.01) for w in candidates], k=1)[0] if weighted else random.choice(candidates)

