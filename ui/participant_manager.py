"""참여자 관리 화면.

수정 영향: 참여자 추첨 규칙을 바꾸려면 이 화면이 호출하는 RouletteService와
결과 저장 정책을 함께 검토해야 한다.
"""

from PySide6.QtWidgets import QLabel, QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget

from services.data_store import DataStore


class ParticipantManagerPage(QWidget):
    """참여자 닉네임을 등록·삭제하고 JSON에 유지한다."""

    def __init__(self, store: DataStore) -> None:
        super().__init__()
        self.store = store
        self.participants = store.load_participants()
        self.input = QLineEdit()
        self.list = QListWidget()
        self._build_ui()
        self._refresh()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(44, 40, 44, 40)
        title = QLabel("참여자 관리")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        layout.addWidget(QLabel("이벤트 참가자의 닉네임을 등록합니다."))
        self.input.setPlaceholderText("닉네임 입력")
        layout.addWidget(self.input)
        add = QPushButton("ADD PARTICIPANT")
        add.clicked.connect(self.add_participant)
        remove = QPushButton("REMOVE SELECTED")
        remove.clicked.connect(self.remove_participant)
        layout.addWidget(add)
        layout.addWidget(remove)
        layout.addWidget(self.list)

    def _refresh(self) -> None:
        self.list.clear()
        self.list.addItems(self.participants)

    def add_participant(self) -> None:
        name = self.input.text().strip()
        if name and name not in self.participants:
            self.participants.append(name)
            self.store.save_participants(self.participants)
            self._refresh()
            self.input.clear()

    def remove_participant(self) -> None:
        row = self.list.currentRow()
        if row >= 0:
            self.participants.pop(row)
            self.store.save_participants(self.participants)
            self._refresh()

