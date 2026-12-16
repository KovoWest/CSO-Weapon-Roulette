"""SQLite 추첨 기록 조회 화면.

수정 영향: 표시 컬럼은 services.data_store.DataStore.recent_draws의 SELECT
순서에 의존한다. 컬럼을 추가하면 두 파일을 함께 수정한다.
"""

from PySide6.QtWidgets import QLabel, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget

from services.data_store import DataStore


class HistoryPage(QWidget):
    """최근 추첨 결과를 읽기 전용 표로 표시한다."""

    def __init__(self, store: DataStore) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(44, 40, 44, 40)
        title = QLabel("추첨 기록")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        table = QTableWidget(0, 3)
        table.setHorizontalHeaderLabels(["무기", "종류", "추첨 시각"])
        for row, values in enumerate(store.recent_draws(100)):
            table.insertRow(row)
            for column, value in enumerate(values):
                table.setItem(row, column, QTableWidgetItem(str(value)))
        layout.addWidget(table)

