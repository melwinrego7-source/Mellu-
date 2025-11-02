# JARVIS - Just A Rather Very Intelligent System

A Python-based AI voice assistant inspired by Iron Man's JARVIS. This intelligent assistant can perform various tasks through voice commands or text input.

## Features

🎤 **Voice Recognition** - Speak naturally to interact with JARVIS  
🔊 **Text-to-Speech** - JARVIS responds with voice feedback  
🌐 **Web Integration** - Open websites and search Google  
📚 **Wikipedia Search** - Get information on any topic  
🌤️ **Weather Updates** - Check weather for any city  
⏰ **Time & Date** - Ask for current time and date  
🎭 **Entertainment** - Tell jokes and more  
🧮 **Calculator** - Perform mathematical calculations  
💻 **System Info** - Get system information  

## Installation

### Prerequisites

- Python 3.7 or higher
- Microphone (for voice mode)
- Internet connection

### Quick Install (Linux/Mac)

```bash
chmod +x install.sh
./install.sh
```

### Manual Installation

1. **Clone or download this repository**

2. **Install system dependencies** (Linux only):
   ```bash
   # Ubuntu/Debian
   sudo apt-get install portaudio19-dev python3-pyaudio
   
   # Fedora
   sudo dnf install portaudio-devel
   
   # Arch
   sudo pacman -S portaudio
   ```

3. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure settings** (optional):
   - Edit `config.json` to set your preferences
   - Add your OpenWeatherMap API key for weather features
   - Get a free API key at: https://openweathermap.org/api

## Usage

### Voice Mode (Default)

Run JARVIS with voice interaction:

```bash
python3 jarvis.py
```

Speak your commands after JARVIS says "Listening..."

### CLI Mode (Text-based)

Run JARVIS in text mode (no microphone needed):

```bash
python3 jarvis_cli.py
```

Type your commands and press Enter.

## Voice Commands

Here are some example commands you can use:

### Time & Date
- "What time is it?"
- "What's the date today?"

### Web Browsing
- "Open YouTube"
- "Open Google"
- "Open GitHub"
- "Search for Python tutorials"

### Information
- "Wikipedia artificial intelligence"
- "Tell me about Python programming"

### Weather
- "What's the weather?"
- "Weather in New York"

### Entertainment
- "Tell me a joke"

### Calculations
- "Calculate 25 times 4"
- "What is 100 divided by 5"

### System
- "What's my operating system?"
- "Who are you?"
- "What can you do?"
- "Help"

### Exit
- "Exit"
- "Goodbye"
- "Quit"

## Configuration

Edit `config.json` to customize JARVIS:

```json
{
    "user_name": "Sir",
    "city": "London",
    "weather_api_key": "your_api_key_here"
}
```

### Getting API Keys

**OpenWeatherMap** (for weather):
1. Visit https://openweathermap.org/api
2. Sign up for a free account
3. Generate an API key
4. Add it to `config.json`

## Project Structure

```
jarvis/
├── jarvis.py           # Main voice-enabled assistant
├── jarvis_cli.py       # Text-based CLI version
├── requirements.txt    # Python dependencies
├── config.json         # Configuration file
├── install.sh          # Installation script
├── .env.example        # Environment variables template
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Troubleshooting

### Microphone Issues

If JARVIS can't hear you:
- Check your microphone permissions
- Test your microphone with other applications
- Try adjusting the `pause_threshold` in `jarvis.py`
- Use CLI mode as an alternative: `python3 jarvis_cli.py`

### PyAudio Installation Issues

**Linux**: Install system dependencies first (see Installation section)

**Mac**: 
```bash
brew install portaudio
pip install pyaudio
```

**Windows**: 
```bash
pip install pipwin
pipwin install pyaudio
```

### Speech Recognition Errors

- Ensure you have a stable internet connection (Google Speech Recognition requires internet)
- Speak clearly and at a moderate pace
- Reduce background noise

## Extending JARVIS

You can easily add new features by modifying `jarvis.py`:

1. Add a new method for your feature
2. Add a command handler in `process_command()`
3. Test your new feature

Example:
```python
def my_new_feature(self):
    """Description of feature"""
    self.speak("Implementing new feature!")
    # Your code here

# In process_command():
elif 'my command' in query:
    self.my_new_feature()
```

## Requirements

- Python 3.7+
- SpeechRecognition 3.10.0
- pyttsx3 2.90
- pyaudio 0.2.14
- wikipedia 1.4.0
- requests 2.31.0

## License

This project is open source and available for educational purposes.

## Credits

Created with ❤️ for AI enthusiasts and Iron Man fans!

## Support

If you encounter any issues or have suggestions:
1. Check the Troubleshooting section
2. Review the configuration in `config.json`
3. Try CLI mode if voice mode isn't working

---

**Note**: This is a personal assistant project for educational purposes. Always ensure you have proper permissions and API keys for external services.
