"""CSO Weapon Roulette 애플리케이션 진입점.

수정 영향: 이 파일은 앱 생명주기만 담당한다. 화면 기능은 ui/와 services/에서
수정해야 하며, 여기에는 전역 초기화만 추가한다.
"""

import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("CSO Weapon Roulette")
    app.setApplicationVersion("0.1.0-alpha")
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())

