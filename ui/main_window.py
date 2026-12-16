"""메인 윈도우와 사이드바 화면 전환.

수정 영향: 사이드바 메뉴 순서와 QStackedWidget 페이지 순서는 반드시 같아야
한다. 메뉴를 추가하거나 순서를 바꾸면 _add_pages의 페이지도 함께 조정한다.
"""

from PySide6.QtCore import QEasingCurve, QPropertyAnimation
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QListWidget, QListWidgetItem, QMainWindow, QStackedWidget, QVBoxLayout, QWidget

from services.data_store import DataStore
from services.local_session import LocalSession
from ui.history import HistoryPage
from ui.participant_manager import ParticipantManagerPage
from ui.roulette import RoulettePage
from ui.weapon_manager import WeaponManagerPage


class PlaceholderPage(QWidget):
    def __init__(self, title: str, description: str) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(44, 40, 44, 40)
        title_label = QLabel(title)
        title_label.setObjectName("pageTitle")
        body = QLabel(description)
        body.setObjectName("muted")
        body.setWordWrap(True)
        layout.addWidget(title_label)
        layout.addWidget(body)
        layout.addStretch()


class MainWindow(QMainWindow):
    def __init__(self, session: LocalSession | None = None) -> None:
        super().__init__()
        self.setWindowTitle("CSO Weapon Roulette  •  v0.1.0-alpha")
        self.resize(1180, 760)
        # MainWindow는 전달받은 로컬 세션을 보관하지만 외부 서버와 통신하지 않는다.
        self.session = session or LocalSession.create()
        self.store = DataStore()
        self.pages = QStackedWidget()
        self.sidebar = QListWidget()
        self._build_ui()

    def _build_ui(self) -> None:
        root = QWidget()
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        side = QFrame()
        side.setObjectName("sidebar")
        side_layout = QVBoxLayout(side)
        brand = QLabel("CSO // ROULETTE")
        brand.setObjectName("brand")
        version = QLabel("UNOFFICIAL FAN PROJECT  ·  v0.1.0-alpha")
        version.setObjectName("version")
        privacy = QLabel(self.session.banner_text)
        privacy.setObjectName("privacyBanner")
        privacy.setWordWrap(True)
        side_layout.addWidget(brand)
        side_layout.addWidget(version)
        side_layout.addWidget(privacy)
        side_layout.addSpacing(24)
        menu = ["대시보드", "랜덤 무기 룰렛", "이벤트 관리", "참여자 관리", "무기 도감", "무기 데이터 관리", "커스텀 룰 설정", "추첨 기록", "환경 설정", "프로그램 정보"]
        for name in menu:
            self.sidebar.addItem(QListWidgetItem(name))
        self.sidebar.setCurrentRow(0)
        self.sidebar.currentRowChanged.connect(self._change_page)
        side_layout.addWidget(self.sidebar)
        layout.addWidget(side)
        layout.addWidget(self.pages, 1)
        self.setCentralWidget(root)
        self._add_pages()
        self.setStyleSheet(self._stylesheet())

    def _add_pages(self) -> None:
        self.pages.addWidget(PlaceholderPage("대시보드", "이벤트 운영 현황과 최근 추첨 기록을 한눈에 확인하는 공간입니다. 핵심 룰렛 기능부터 안정적으로 확장합니다."))
        # 이 객체를 보관해 무기 관리 화면에서 저장한 데이터를 룰렛에 즉시 반영한다.
        self.roulette_page = RoulettePage(self.store)
        self.pages.addWidget(self.roulette_page)
        self.pages.addWidget(PlaceholderPage("이벤트 관리", "이벤트 이름, 게임 모드, 라운드, 허용/금지 무기와 진행 상태를 관리하는 화면입니다."))
        self.pages.addWidget(ParticipantManagerPage(self.store))
        self.pages.addWidget(PlaceholderPage("무기 도감", "등록된 무기 데이터를 검색하고 확인하는 화면입니다."))
        self.pages.addWidget(WeaponManagerPage(self.store, self.refresh_weapons))
        self.pages.addWidget(PlaceholderPage("커스텀 룰 설정", "재추첨, 중복 허용, 라운드별 변경 등 확장 규칙을 설정하는 화면입니다."))
        self.pages.addWidget(HistoryPage(self.store))
        self.pages.addWidget(PlaceholderPage("환경 설정", "효과음, 애니메이션, 항상 위, 미니 모드 및 백업 설정 화면입니다."))
        self.pages.addWidget(PlaceholderPage("프로그램 정보", "CSO Weapon Roulette v0.1.0-alpha\n비공식 팬 제작 프로그램이며 게임 클라이언트에 접근하지 않습니다."))

    def refresh_weapons(self) -> None:
        """무기 JSON 변경을 현재 룰렛 페이지에 반영한다."""
        self.roulette_page.weapons = self.store.load_weapons()
        self.roulette_page.grade.clear()
        self.roulette_page.grade.addItems(["전체"] + sorted({w.grade for w in self.roulette_page.weapons}))

    def _change_page(self, index: int) -> None:
        self.pages.setCurrentIndex(index)
        animation = QPropertyAnimation(self.pages, b"windowOpacity", self)
        animation.setDuration(180)
        animation.setStartValue(0.55)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        animation.start(QPropertyAnimation.DeletionPolicy.DeleteWhenStopped)

    @staticmethod
    def _stylesheet() -> str:
        return """
        QWidget { background: #111417; color: #e7e9ea; font-family: 'Malgun Gothic'; font-size: 14px; }
        #sidebar { background: #0b0d0f; border-right: 1px solid #292d31; min-width: 245px; max-width: 245px; }
        #brand { color: #e53935; font-size: 21px; font-weight: bold; letter-spacing: 2px; }
        #version, #muted { color: #7f888f; font-size: 11px; }
        #privacyBanner { color: #ef9a9a; background: #291416; border: 1px solid #5d2528; border-radius: 4px; padding: 8px; font-size: 10px; }
        QListWidget { background: transparent; border: none; outline: none; padding: 6px; }
        QListWidget::item { padding: 14px 16px; color: #99a1a7; border-radius: 5px; }
        QListWidget::item:hover { background: #1b2024; color: #fff; }
        QListWidget::item:selected { background: #8f2426; color: #fff; border-left: 3px solid #ef5350; }
        #pageTitle { font-size: 30px; font-weight: bold; color: #fff; }
        #card { background: #1a1f23; border: 1px solid #2d3439; border-radius: 8px; }
        QPushButton { background: #a92c2f; border: none; border-radius: 5px; padding: 12px 22px; color: white; font-weight: bold; }
        QPushButton:hover { background: #d33a3d; }
        QComboBox, QCheckBox { padding: 8px; }
        """

