#!/usr/bin/env python3
"""
AI Assistant - Desktop application with anime avatar and local AI.
"""

import sys
from PyQt6.QtWidgets import QApplication
from src.app import MainWindow


def main():
    """Main entry point for the application."""
    app = QApplication(sys.argv)
    app.setApplicationName("AI Assistant")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
