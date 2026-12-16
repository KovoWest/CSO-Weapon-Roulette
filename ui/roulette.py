"""랜덤 무기 룰렛 화면.

수정 영향: 버튼과 콤보박스 이벤트를 담당한다. 공정성·필터 규칙은
services/roulette_service.py에 두고 이 화면에서는 입력과 결과 표시만 변경한다.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QComboBox, QFormLayout, QGroupBox, QLabel, QMessageBox, QPushButton, QVBoxLayout, QHBoxLayout, QWidget

from services.data_store import DataStore
from services.roulette_service import RouletteService


class RoulettePage(QWidget):
    def __init__(self, store: DataStore) -> None:
        super().__init__()
        self.store = store
        self.service = RouletteService()
        self.weapons = store.load_weapons()
        self.used: set[str] = set()
        self.result = QLabel("READY")
        self.result.setObjectName("rouletteResult")
        self.status = QLabel("추첨 조건을 선택하고 START DRAW를 눌러 주세요. 결과는 이 PC의 현재 사용자에게만 표시됩니다.")
        self.category = QComboBox()
        self.grade = QComboBox()
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(44, 40, 44, 40)
        heading = QLabel("랜덤 무기 룰렛")
        heading.setObjectName("pageTitle")
        layout.addWidget(heading)
        layout.addWidget(QLabel("등록된 무기 데이터에서 공정한 무작위 결과를 생성합니다."))
        layout.addSpacing(24)
        card = QGroupBox("DRAW CONTROL")
        card.setObjectName("card")
        form = QFormLayout(card)
        self.category.addItems(["전체", "주무기", "보조무기", "근접무기"])
        grades = ["전체"] + sorted({w.grade for w in self.weapons})
        self.grade.addItems(grades)
        form.addRow("무기 종류", self.category)
        form.addRow("무기 등급", self.grade)
        actions = QHBoxLayout()
        draw = QPushButton("START DRAW")
        draw.clicked.connect(self.draw)
        reset = QPushButton("RESET")
        reset.clicked.connect(self.reset)
        actions.addWidget(draw)
        actions.addWidget(reset)
        form.addRow(actions)
        layout.addWidget(card)
        layout.addSpacing(18)
        self.result.setMinimumHeight(160)
        self.result.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.result)
        self.status.setObjectName("muted")
        layout.addWidget(self.status)
        layout.addStretch()

    def draw(self) -> None:
        try:
            weapon = self.service.draw(self.weapons, self.category.currentText(), self.grade.currentText(), used=self.used)
        except ValueError as error:
            QMessageBox.information(self, "추첨 불가", str(error))
            return
        self.result.setText(weapon.name)
        self.used.add(weapon.id)
        self.store.save_draw(weapon)
        self.status.setText(f"{weapon.category}  ·  {weapon.grade}  |  결과가 저장되었습니다.")

    def reset(self) -> None:
        self.used.clear()
        self.result.setText("READY")
        self.status.setText("추첨 상태가 초기화되었습니다.")

