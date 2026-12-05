import sys

from PySide6.QtWidgets import QApplication
from display import SpotifyDisplay


def main():
    app = QApplication(sys.argv)

    display = SpotifyDisplay()
    display.showFullScreen()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
