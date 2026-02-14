"""
Avatar widget for displaying animated character sprites.
"""

from PyQt6.QtWidgets import QLabel
from PyQt6.QtCore import Qt, QPropertyAnimation, pyqtProperty, QEasingCurve
from PyQt6.QtGui import QPixmap
from pathlib import Path
from .config import AvatarState, AVATAR_SIZE, ANIMATION_DURATION


class AvatarWidget(QLabel):
    """Widget for displaying and animating the avatar."""

    def __init__(self, sprites_dir: str = "assets/sprites"):
        super().__init__()
        self.sprites_dir = Path(sprites_dir)
        self.sprites = {}
        self.current_state = AvatarState.IDLE
        self._opacity = 1.0

        # Setup widget
        self.setFixedSize(*AVATAR_SIZE)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("background-color: transparent;")

        # Animation
        self.fade_animation = QPropertyAnimation(self, b"opacity")
        self.fade_animation.setDuration(ANIMATION_DURATION)
        self.fade_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)

        # Load sprites
        self.load_sprites()

        # Set initial state
        self.set_state(AvatarState.IDLE)

    def load_sprites(self):
        """Load all sprite images from the sprites directory."""
        # Try to load each state's sprite
        for state in [AvatarState.IDLE, AvatarState.LISTENING, AvatarState.THINKING,
                      AvatarState.SPEAKING, AvatarState.HAPPY, AvatarState.CONFUSED]:
            sprite_path = self.sprites_dir / f"{state}.png"
            if sprite_path.exists():
                pixmap = QPixmap(str(sprite_path))
                # Scale to fit widget size while maintaining aspect ratio
                self.sprites[state] = pixmap.scaled(
                    *AVATAR_SIZE,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            else:
                # Create placeholder if sprite doesn't exist
                self.sprites[state] = self._create_placeholder(state)

    def _create_placeholder(self, state: str) -> QPixmap:
        """Create a placeholder pixmap for missing sprites."""
        # For now, just create an empty pixmap
        # In a real app, you might draw simple shapes or text
        pixmap = QPixmap(*AVATAR_SIZE)
        pixmap.fill(Qt.GlobalColor.transparent)
        return pixmap

    def set_state(self, state: str):
        """
        Change the avatar's state with a smooth transition.

        Args:
            state: The new state (from AvatarState)
        """
        if state == self.current_state:
            return

        self.current_state = state

        # Set the new sprite
        if state in self.sprites:
            self.setPixmap(self.sprites[state])

    def set_state_animated(self, state: str):
        """
        Change the avatar's state with a fade animation.

        Args:
            state: The new state (from AvatarState)
        """
        if state == self.current_state:
            return

        # Fade out, change sprite, fade in
        self.fade_animation.setStartValue(1.0)
        self.fade_animation.setEndValue(0.0)
        self.fade_animation.finished.connect(
            lambda: self._finish_state_change(state)
        )
        self.fade_animation.start()

    def _finish_state_change(self, state: str):
        """Complete the state change after fade out."""
        self.current_state = state
        if state in self.sprites:
            self.setPixmap(self.sprites[state])

        # Fade back in
        self.fade_animation.finished.disconnect()
        self.fade_animation.setStartValue(0.0)
        self.fade_animation.setEndValue(1.0)
        self.fade_animation.start()

    @pyqtProperty(float)
    def opacity(self):
        """Get the current opacity."""
        return self._opacity

    @opacity.setter
    def opacity(self, value):
        """Set the opacity."""
        self._opacity = value
        self.setWindowOpacity(value)
