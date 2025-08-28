# Weather Podcast Generator

A Python script that automatically generates daily weather podcasts by fetching real-time weather data and using AI to create engaging audio content.

## Features

- 🌤️ **Free Weather Data**: Uses Open-Meteo API (no payment required)
- 🤖 **AI-Generated Scripts**: Creates engaging podcast content using OpenAI GPT-4
- 🎙️ **Text-to-Speech**: Converts scripts to audio using Google TTS
- 🎵 **Audio Playback**: Plays generated podcasts automatically
- 📁 **File Management**: Saves both scripts and audio files with timestamps

## Prerequisites

- Python 3.7+
- OpenAI API key (get from [OpenAI Platform](https://platform.openai.com/api-keys))

## Installation

1. Clone or download the project files
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Set your OpenAI API key as an environment variable:

```bash
export OPENAI_API_KEY='your-openai-api-key-here'
```

## Usage

Run the script:
```bash
python3 weather_podcast.py
```

The script will:
1. Prompt you for a city name (defaults to New York)
2. Fetch current weather and forecast data
3. Generate an engaging podcast script using AI
4. Convert the script to audio
5. Play the podcast and save files with timestamps

## Output Files

- `weather_script_YYYYMMDD_HHMMSS.txt` - Generated podcast script
- `weather_podcast_YYYYMMDD_HHMMSS.mp3` - Audio podcast file

## Dependencies

- `openai` - OpenAI API client
- `requests` - HTTP requests for weather data
- `gTTS` - Google Text-to-Speech
- `pygame` - Audio playback

## APIs Used

- **Open-Meteo**: Free weather data (no API key required)
- **OpenAI GPT-4**: Podcast script generation
- **Google Text-to-Speech**: Audio conversion

## License

This project is for educational and personal use.