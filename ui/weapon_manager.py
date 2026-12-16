"""무기 데이터 관리 화면.

수정 영향: 이 화면에서 저장한 JSON은 룰렛 화면과 도감 화면의 원본 데이터다.
필드명을 바꿀 때는 models.weapon.Weapon.from_dict도 같이 수정한다.
"""

from PySide6.QtWidgets import QFormLayout, QGroupBox, QHBoxLayout, QLabel, QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget

from models.weapon import Weapon
from services.data_store import DataStore


class WeaponManagerPage(QWidget):
    """샘플 무기 및 사용자 등록 무기를 추가·삭제하는 간단한 관리 화면."""

    def __init__(self, store: DataStore, on_changed) -> None:
        super().__init__()
        self.store = store
        self.on_changed = on_changed
        self.weapons = store.load_weapons()
        self.name = QLineEdit()
        self.category = QLineEdit("주무기")
        self.grade = QLineEdit("미분류")
        self.list = QListWidget()
        self._build_ui()
        self._refresh()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(44, 40, 44, 40)
        title = QLabel("무기 데이터 관리")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        layout.addWidget(QLabel("실제 게임 정보를 임의로 확정하지 않고, 운영자가 직접 등록한 데이터만 사용합니다."))
        form_box = QGroupBox("ADD WEAPON")
        form = QFormLayout(form_box)
        form.addRow("무기 이름", self.name)
        form.addRow("종류", self.category)
        form.addRow("등급", self.grade)
        buttons = QHBoxLayout()
        add = QPushButton("ADD")
        add.clicked.connect(self.add_weapon)
        remove = QPushButton("REMOVE SELECTED")
        remove.clicked.connect(self.remove_weapon)
        buttons.addWidget(add)
        buttons.addWidget(remove)
        form.addRow(buttons)
        layout.addWidget(form_box)
        layout.addWidget(self.list)

    def _refresh(self) -> None:
        self.list.clear()
        for weapon in self.weapons:
            self.list.addItem(f"{weapon.name}  |  {weapon.category}  |  {weapon.grade}")

    def add_weapon(self) -> None:
        name = self.name.text().strip()
        if not name:
            return
        weapon = Weapon(f"custom-{len(self.weapons) + 1}", name, self.category.text().strip() or "기타", self.grade.text().strip() or "미분류")
        self.weapons.append(weapon)
        self.store.save_weapons(self.weapons)
        self._refresh()
        self.name.clear()
        self.on_changed()

    def remove_weapon(self) -> None:
        row = self.list.currentRow()
        if row < 0:
            return
        self.weapons.pop(row)
        self.store.save_weapons(self.weapons)
        self._refresh()
        self.on_changed()

