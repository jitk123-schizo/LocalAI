"""
Text-to-Speech engine using edge-tts.
"""

import asyncio
import hashlib
import os
from pathlib import Path
from typing import Optional
import edge_tts
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtCore import QUrl, pyqtSignal, QObject
from .config import TTS_VOICE, TTS_RATE, TTS_PITCH, TTS_CACHE_DIR, TTS_CACHE_ENABLED


class TTSEngine(QObject):
    """Text-to-Speech engine with caching and playback."""

    # Signals
    started = pyqtSignal()  # Emitted when TTS starts playing
    finished = pyqtSignal()  # Emitted when TTS finishes playing

    def __init__(self, cache_dir: str = TTS_CACHE_DIR):
        super().__init__()
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)

        # Audio player setup
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)

        # Connect signals
        self.player.playbackStateChanged.connect(self._on_playback_state_changed)

        self.is_playing = False

    def _get_cache_path(self, text: str) -> Path:
        """Generate a cache file path based on text hash."""
        text_hash = hashlib.md5(text.encode()).hexdigest()
        return self.cache_dir / f"{text_hash}.mp3"

    async def _generate_audio(self, text: str, output_path: Path):
        """Generate audio file using edge-tts."""
        communicate = edge_tts.Communicate(
            text,
            voice=TTS_VOICE,
            rate=TTS_RATE,
            pitch=TTS_PITCH
        )
        await communicate.save(str(output_path))

    def generate_audio_sync(self, text: str) -> Optional[Path]:
        """
        Generate audio file synchronously.

        Args:
            text: The text to convert to speech

        Returns:
            Path to the generated audio file, or None if generation failed
        """
        cache_path = self._get_cache_path(text)

        # Check cache first
        if TTS_CACHE_ENABLED and cache_path.exists():
            return cache_path

        # Generate new audio
        try:
            asyncio.run(self._generate_audio(text, cache_path))
            return cache_path
        except Exception as e:
            print(f"TTS generation error: {e}")
            return None

    def speak(self, text: str):
        """
        Speak the given text.

        Args:
            text: The text to speak
        """
        audio_path = self.generate_audio_sync(text)
        if audio_path:
            self.player.setSource(QUrl.fromLocalFile(str(audio_path.absolute())))
            self.player.play()
            self.is_playing = True
            self.started.emit()

    def stop(self):
        """Stop current playback."""
        if self.is_playing:
            self.player.stop()
            self.is_playing = False

    def _on_playback_state_changed(self, state):
        """Handle playback state changes."""
        if state == QMediaPlayer.PlaybackState.StoppedState:
            if self.is_playing:
                self.is_playing = False
                self.finished.emit()

    def set_volume(self, volume: float):
        """
        Set playback volume.

        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self.audio_output.setVolume(max(0.0, min(1.0, volume)))

    def clear_cache(self):
        """Clear all cached audio files."""
        for file in self.cache_dir.glob("*.mp3"):
            try:
                file.unlink()
            except Exception as e:
                print(f"Error deleting cache file {file}: {e}")
