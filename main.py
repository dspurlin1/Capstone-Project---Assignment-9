import sys
from PySide6.QtWidgets import QApplication
from controller import TemperatureController


def main():
    """Application entry point. Initializes Qt and starts the event loop."""
    app = QApplication(sys.argv)
    window = TemperatureController()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
