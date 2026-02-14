# AI Assistant with Anime Avatar

A local desktop AI assistant featuring a cute anime girl avatar with voice responses. Runs entirely on your machine using Ollama for AI inference and edge-tts for text-to-speech.

## Features

- 🤖 **Local AI** - Uses Ollama with llama3.2:3b model (completely free, no API costs)
- 🎨 **Animated Avatar** - Cute anime girl with different expressions (idle, thinking, speaking, etc.)
- 🔊 **Text-to-Speech** - AI speaks responses with a cute anime-style voice
- 💬 **Chat Interface** - Clean, modern chat UI with message history
- 🎯 **Privacy-Focused** - Everything runs locally, no data sent to cloud services

## Requirements

- Python 3.14+
- Ollama (for local AI)
- Linux (tested on CachyOS)

## Installation

1. **Install Ollama** (if not already installed):
```bash
curl -fsSL https://ollama.com/install.sh | sh
sudo systemctl enable --now ollama
ollama pull llama3.2:3b
```

2. **Set up the project**:
```bash
cd ~/Documents/ai-assistant
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. **Add avatar sprites** (optional but recommended):
   - Place PNG images in `assets/sprites/` with these names:
     - `idle.png` - Default resting state
     - `listening.png` - When user is typing
     - `thinking.png` - AI is processing
     - `speaking.png` - During TTS playback
     - `happy.png` - Positive responses (optional)
     - `confused.png` - Error states (optional)
   - Recommended size: 300x400 pixels or 500x500 pixels PNG with transparency
   - Free sources: itch.io, OpenGameArt.org, or generate with AI image tools

## Usage

### Running the Application

```bash
cd ~/Documents/ai-assistant
source venv/bin/activate
python main.py
```

### Keyboard Shortcuts

- **Enter** - Send message
- **Shift+Enter** - New line in input
- **Ctrl+N** - Start new conversation
- **Ctrl+Q** - Quit application

### Menu Options

- **File → New Chat** - Clear conversation history and start fresh
- **File → Exit** - Close the application
- **Settings → Clear TTS Cache** - Delete cached audio files

## Configuration

Edit `src/config.py` to customize:

- **AI Model**: Change `OLLAMA_MODEL` to use a different model
- **Voice**: Modify `TTS_VOICE`, `TTS_RATE`, `TTS_PITCH` for different voice characteristics
- **Colors**: Adjust theme colors (`COLOR_*` variables)
- **Window Size**: Change `WINDOW_SIZE` tuple
- **Avatar Size**: Modify `AVATAR_SIZE` tuple

### Available TTS Voices

The app uses Microsoft Edge TTS. Some popular female voices:
- `en-US-AnaNeural` (default, young female)
- `en-US-JennyNeural` (friendly female)
- `en-GB-SoniaNeural` (British female)
- `ja-JP-NanamiNeural` (Japanese female)

## Troubleshooting

### Ollama Not Responding

```bash
# Check if Ollama is running
systemctl status ollama

# Restart Ollama
sudo systemctl restart ollama

# Test Ollama
ollama run llama3.2:3b "Hello"
```

### TTS Not Working

- Check internet connection (edge-tts requires internet for first-time voice download)
- Verify audio output device is working
- Try clearing TTS cache: Settings → Clear TTS Cache

### Avatar Not Showing

- The app works without avatar sprites (they're optional)
- Check that PNG files are in `assets/sprites/` directory
- Verify file names match exactly (case-sensitive)

### Application Won't Start

```bash
# Activate virtual environment
source venv/bin/activate

# Check Python version
python --version  # Should be 3.14+

# Reinstall dependencies
pip install -r requirements.txt

# Run with error output
python main.py
```

## Project Structure

```
ai-assistant/
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── src/
│   ├── config.py       # Configuration settings
│   ├── ai_backend.py   # Ollama integration
│   ├── tts_engine.py   # Text-to-speech
│   ├── avatar_widget.py # Avatar display and animations
│   ├── chat_widget.py  # Chat interface
│   └── app.py          # Main application window
├── assets/
│   ├── sprites/        # Avatar images
│   ├── sounds/         # UI sounds (optional)
│   └── styles/         # Qt stylesheets (optional)
└── cache/             # TTS audio cache (auto-generated)
```

## Credits

- **AI Model**: Llama 3.2 by Meta (via Ollama)
- **TTS**: Microsoft Edge TTS
- **UI Framework**: PyQt6

## License

This project is provided as-is for personal use.

## Future Enhancements

- Voice input (speech-to-text)
- Live2D avatar support
- Multiple character personalities
- Custom system prompts
- RAG document integration
- System tray mode

---

Built with ❤️ using Python and Qt
