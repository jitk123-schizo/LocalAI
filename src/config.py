"""
Configuration settings for the AI Assistant application.
"""

# Ollama Settings
OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_HOST = "http://localhost:11434"
OLLAMA_SYSTEM_PROMPT = (
    "You are a cheerful and helpful AI assistant. "
    "Keep your responses friendly, concise, and engaging. "
    "You enjoy helping people and express enthusiasm in your answers."
)

# TTS Settings
TTS_ENGINE = "edge"  # "coqui" or "edge"
TTS_VOICE = "en-US-AriaNeural"  # For edge-tts (mature female voice)
TTS_RATE = "+5%"  # Natural speaking pace
TTS_PITCH = "-5Hz"  # Slightly lower, more mature pitch

# Avatar Settings
AVATAR_SIZE = (300, 400)  # Width, height in pixels
ANIMATION_DURATION = 300  # ms for transitions between states

# Avatar State Enum
class AvatarState:
    IDLE = "idle"
    LISTENING = "listening"
    THINKING = "thinking"
    SPEAKING = "speaking"
    HAPPY = "happy"
    CONFUSED = "confused"

# UI Settings
WINDOW_SIZE = (1000, 700)  # Width, height
WINDOW_TITLE = "AI Assistant"
THEME = "dark"  # "dark" or "light"

# Colors (dark theme)
COLOR_BACKGROUND = "#1e1e1e"
COLOR_USER_MESSAGE = "#2d5a88"
COLOR_AI_MESSAGE = "#2d4d2d"
COLOR_TEXT = "#ffffff"
COLOR_INPUT = "#2a2a2a"

# Chat Settings
MAX_HISTORY_MESSAGES = 20  # Keep last N messages for context
TYPING_INDICATOR_DELAY = 100  # ms before showing "typing..."

# TTS Cache Settings
TTS_CACHE_DIR = "cache"
TTS_CACHE_ENABLED = True

# Performance Settings
AI_TIMEOUT = 30  # seconds
TTS_TIMEOUT = 10  # seconds
