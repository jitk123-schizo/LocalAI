"""
Main application window.
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                             QPushButton, QMenuBar, QMenu)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QAction
from .config import WINDOW_SIZE, WINDOW_TITLE, AvatarState, COLOR_BACKGROUND
from .avatar_widget import AvatarWidget
from .chat_widget import ChatWidget
from .ai_backend import AIBackend
from .tts_engine import TTSEngine


class AIWorker(QThread):
    """Worker thread for AI processing to keep UI responsive."""

    chunk_received = pyqtSignal(str)
    finished = pyqtSignal()
    error = pyqtSignal(str)

    def __init__(self, ai_backend, message):
        super().__init__()
        self.ai_backend = ai_backend
        self.message = message

    def run(self):
        """Run AI processing in background thread."""
        try:
            for chunk in self.ai_backend.generate_response(self.message):
                self.chunk_received.emit(chunk)
            self.finished.emit()
        except Exception as e:
            self.error.emit(str(e))


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        self.ai_backend = AIBackend()
        self.tts_engine = TTSEngine()
        self.current_response = ""
        self.ai_worker = None

        self.setup_ui()
        self.setup_connections()

    def setup_ui(self):
        """Set up the user interface."""
        self.setWindowTitle(WINDOW_TITLE)
        self.resize(*WINDOW_SIZE)

        # Create menu bar
        self.create_menu_bar()

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Left side: Avatar
        left_layout = QVBoxLayout()
        self.avatar = AvatarWidget()
        left_layout.addWidget(self.avatar)
        left_layout.addStretch()

        # Right side: Chat
        self.chat = ChatWidget()

        # Add to main layout
        main_layout.addLayout(left_layout, stretch=0)
        main_layout.addWidget(self.chat, stretch=1)

        # Apply dark theme
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {COLOR_BACKGROUND};
            }}
            QWidget {{
                background-color: {COLOR_BACKGROUND};
                color: white;
            }}
        """)

    def create_menu_bar(self):
        """Create the menu bar."""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("&File")

        new_chat_action = QAction("&New Chat", self)
        new_chat_action.setShortcut("Ctrl+N")
        new_chat_action.triggered.connect(self.new_chat)
        file_menu.addAction(new_chat_action)

        file_menu.addSeparator()

        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Settings menu
        settings_menu = menubar.addMenu("&Settings")

        clear_cache_action = QAction("Clear TTS Cache", self)
        clear_cache_action.triggered.connect(self.clear_tts_cache)
        settings_menu.addAction(clear_cache_action)

    def setup_connections(self):
        """Set up signal/slot connections."""
        # Chat signals
        self.chat.message_sent.connect(self.on_user_message)

        # TTS signals
        self.tts_engine.started.connect(self.on_tts_started)
        self.tts_engine.finished.connect(self.on_tts_finished)

    def on_user_message(self, message: str):
        """Handle user sending a message."""
        # Change avatar to thinking state
        self.avatar.set_state_animated(AvatarState.THINKING)

        # Create empty AI message for streaming
        self.chat.create_empty_ai_message()
        self.current_response = ""

        # Start AI processing in background thread
        self.ai_worker = AIWorker(self.ai_backend, message)
        self.ai_worker.chunk_received.connect(self.on_ai_chunk)
        self.ai_worker.finished.connect(self.on_ai_finished)
        self.ai_worker.error.connect(self.on_ai_error)
        self.ai_worker.start()

    def on_ai_chunk(self, chunk: str):
        """Handle receiving a chunk of AI response."""
        self.current_response += chunk
        self.chat.append_to_last_ai_message(chunk)

    def on_ai_finished(self):
        """Handle AI response completion."""
        # Speak the response
        if self.current_response:
            self.tts_engine.speak(self.current_response)

        # Reset avatar to idle if TTS doesn't start immediately
        if not self.tts_engine.is_playing:
            self.avatar.set_state_animated(AvatarState.IDLE)

    def on_ai_error(self, error: str):
        """Handle AI processing error."""
        self.chat.add_ai_message(f"Error: {error}")
        self.avatar.set_state_animated(AvatarState.CONFUSED)

    def on_tts_started(self):
        """Handle TTS starting."""
        self.avatar.set_state_animated(AvatarState.SPEAKING)

    def on_tts_finished(self):
        """Handle TTS finishing."""
        self.avatar.set_state_animated(AvatarState.IDLE)

    def new_chat(self):
        """Start a new chat conversation."""
        self.chat.clear_history()
        self.ai_backend.clear_history()
        self.avatar.set_state(AvatarState.IDLE)

    def clear_tts_cache(self):
        """Clear the TTS cache."""
        self.tts_engine.clear_cache()
        print("TTS cache cleared")

    def closeEvent(self, event):
        """Handle window close event."""
        # Stop any ongoing TTS
        self.tts_engine.stop()

        # Wait for AI worker to finish if running
        if self.ai_worker and self.ai_worker.isRunning():
            self.ai_worker.wait()

        event.accept()
