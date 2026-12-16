"""CSO Weapon Roulette 애플리케이션 진입점."""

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

