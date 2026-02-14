"""
Chat widget for displaying messages and handling user input.
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
                             QPushButton, QScrollArea, QLabel, QFrame)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from .config import (COLOR_BACKGROUND, COLOR_USER_MESSAGE, COLOR_AI_MESSAGE,
                    COLOR_TEXT, COLOR_INPUT)


class ChatWidget(QWidget):
    """Widget for chat interface with message history and input."""

    # Signals
    message_sent = pyqtSignal(str)  # Emitted when user sends a message

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        """Set up the user interface."""
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # Chat history area (scrollable)
        self.history_widget = QWidget()
        self.history_layout = QVBoxLayout(self.history_widget)
        self.history_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.history_layout.setSpacing(10)

        scroll_area = QScrollArea()
        scroll_area.setWidget(self.history_widget)
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: {COLOR_BACKGROUND};
            }}
        """)
        self.scroll_area = scroll_area

        layout.addWidget(scroll_area, stretch=1)

        # Input area
        input_layout = QHBoxLayout()

        self.input_field = QTextEdit()
        self.input_field.setPlaceholderText("Type your message here...")
        self.input_field.setMaximumHeight(100)
        self.input_field.setStyleSheet(f"""
            QTextEdit {{
                background-color: {COLOR_INPUT};
                color: {COLOR_TEXT};
                border: 1px solid #444;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }}
        """)
        # Connect Enter key to send message
        self.input_field.installEventFilter(self)

        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.send_message)
        self.send_button.setStyleSheet("""
            QPushButton {
                background-color: #4a9eff;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3a8eef;
            }
            QPushButton:pressed {
                background-color: #2a7edf;
            }
        """)

        input_layout.addWidget(self.input_field, stretch=1)
        input_layout.addWidget(self.send_button)

        layout.addLayout(input_layout)

        self.setLayout(layout)

    def eventFilter(self, obj, event):
        """Handle key press events for the input field."""
        if obj == self.input_field and event.type() == event.Type.KeyPress:
            # Send message on Enter (without Shift)
            if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                if not event.modifiers() & Qt.KeyboardModifier.ShiftModifier:
                    self.send_message()
                    return True
        return super().eventFilter(obj, event)

    def send_message(self):
        """Send the current message."""
        message = self.input_field.toPlainText().strip()
        if message:
            self.add_user_message(message)
            self.message_sent.emit(message)
            self.input_field.clear()

    def add_user_message(self, message: str):
        """Add a user message to the chat history."""
        self._add_message(message, is_user=True)

    def add_ai_message(self, message: str):
        """Add an AI message to the chat history."""
        self._add_message(message, is_user=False)

    def _add_message(self, message: str, is_user: bool):
        """Add a message bubble to the chat history."""
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {COLOR_USER_MESSAGE if is_user else COLOR_AI_MESSAGE};
                border-radius: 10px;
                padding: 10px;
            }}
        """)

        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(10, 10, 10, 10)

        # Sender label
        sender_label = QLabel("You" if is_user else "AI Assistant")
        sender_label.setStyleSheet(f"""
            QLabel {{
                color: {COLOR_TEXT};
                font-weight: bold;
                font-size: 12px;
            }}
        """)

        # Message content
        message_label = QLabel(message)
        message_label.setWordWrap(True)
        message_label.setStyleSheet(f"""
            QLabel {{
                color: {COLOR_TEXT};
                font-size: 14px;
            }}
        """)

        frame_layout.addWidget(sender_label)
        frame_layout.addWidget(message_label)

        # Container for alignment
        container = QWidget()
        container_layout = QHBoxLayout(container)
        container_layout.setContentsMargins(0, 0, 0, 0)

        if is_user:
            container_layout.addStretch()
            container_layout.addWidget(frame, stretch=0)
        else:
            container_layout.addWidget(frame, stretch=0)
            container_layout.addStretch()

        self.history_layout.addWidget(container)

        # Scroll to bottom
        self.scroll_to_bottom()

    def append_to_last_ai_message(self, text: str):
        """Append text to the last AI message (for streaming)."""
        # Get the last message frame
        if self.history_layout.count() > 0:
            last_container = self.history_layout.itemAt(self.history_layout.count() - 1).widget()
            if last_container:
                # Find the frame within the container
                frame_layout = last_container.layout()
                if frame_layout and frame_layout.count() > 0:
                    frame = frame_layout.itemAt(0).widget()
                    if frame and isinstance(frame, QFrame):
                        # Find the message label (second widget in frame)
                        message_label = frame.layout().itemAt(1).widget()
                        if message_label and isinstance(message_label, QLabel):
                            current_text = message_label.text()
                            message_label.setText(current_text + text)
                            self.scroll_to_bottom()

    def create_empty_ai_message(self):
        """Create an empty AI message bubble for streaming."""
        self._add_message("", is_user=False)

    def scroll_to_bottom(self):
        """Scroll the chat history to the bottom."""
        scrollbar = self.scroll_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def clear_history(self):
        """Clear all messages from the chat history."""
        while self.history_layout.count():
            item = self.history_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
