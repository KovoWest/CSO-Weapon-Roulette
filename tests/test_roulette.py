from models.weapon import Weapon
from services.roulette_service import RouletteService


def test_draw_respects_category_and_exclusion():
    weapons = [Weapon("1", "소총", "주무기", "테스트"), Weapon("2", "권총", "보조무기", "테스트")]
    result = RouletteService().draw(weapons, category="주무기", excluded={"2"})
    assert result.id == "1"


def test_draw_avoids_used_weapon_until_pool_is_exhausted():
    weapons = [Weapon("1", "A", "주무기", "테스트"), Weapon("2", "B", "주무기", "테스트")]
    result = RouletteService().draw(weapons, used={"1"})
    assert result.id == "2"

