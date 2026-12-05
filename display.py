# display.py

import sys
import requests

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
)

from spotify_client import get_current_track


class SpotifyDisplay(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Spotify Display")
        self.setStyleSheet("background-color: #121212; color: white;")

        self.artwork = QLabel("Waiting for Spotify...")
        self.artwork.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.artwork.setMinimumSize(300, 300)

        self.title = QLabel("")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        self.title.setWordWrap(True)

        self.artist = QLabel("")
        self.artist.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.artist.setFont(QFont("Arial", 16))
        self.artist.setStyleSheet("color: #b3b3b3;")
        self.artist.setWordWrap(True)

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        layout.addWidget(self.artwork, stretch=1)
        layout.addWidget(self.title)
        layout.addWidget(self.artist)

        self.setLayout(layout)

        self.current_track_id = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_track)
        self.timer.start(5000)

        self.update_track()

    def update_track(self):
        try:
            track = get_current_track()

            if track is None:
                self.title.setText("Nothing playing")
                self.artist.setText("")
                return

            # Only reload the artwork when the track changes.
            track_id = (track["title"], track["album"])

            if track_id != self.current_track_id:
                self.current_track_id = track_id

                artwork_url = track.get("artwork_url")

                if artwork_url:
                    response = requests.get(artwork_url, timeout=10)
                    response.raise_for_status()

                    pixmap = QPixmap()
                    pixmap.loadFromData(response.content)

                    self.artwork.setPixmap(
                        pixmap.scaled(
                            self.artwork.size(),
                            Qt.AspectRatioMode.KeepAspectRatio,
                            Qt.TransformationMode.SmoothTransformation,
                        )
                    )

                self.title.setText(track["title"])
                self.artist.setText(", ".join(track["artists"]))

        except Exception as error:
            print(f"Error updating Spotify display: {error}")

    def resizeEvent(self, event):
        # Keep the artwork scaled to the available space.
        pixmap = self.artwork.pixmap()

        if pixmap and not pixmap.isNull():
            self.artwork.setPixmap(
                pixmap.scaled(
                    self.artwork.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

        super().resizeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    display = SpotifyDisplay()
    display.showFullScreen()

    sys.exit(app.exec())
