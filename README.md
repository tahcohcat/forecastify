# 🌦️ Weather Podcast Generator

[![Python](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Made with ❤️](https://img.shields.io/badge/Made%20with-❤️-red?style=for-the-badge)](https://github.com/yourusername/weather-podcast-generator)

[![Weather API](https://img.shields.io/badge/Weather-Open--Meteo-orange?style=flat-square&logo=weather&logoColor=white)](https://open-meteo.com/)
[![TTS](https://img.shields.io/badge/TTS-Google-4285F4?style=flat-square&logo=google&logoColor=white)](https://gtts.readthedocs.io/)
[![Audio](https://img.shields.io/badge/Audio-Pygame-green?style=flat-square&logo=python&logoColor=white)](https://pygame.org/)

> 🎙️ **Transform daily weather into engaging AI-powered podcasts!**

A Python script that automatically generates personalized daily weather podcasts by fetching real-time weather data and using OpenAI's GPT-4 to create engaging, conversational audio content.

## ✨ Features

- 🌤️ **100% Free Weather Data** - Uses Open-Meteo API (no API key or payment required)
- 🤖 **AI-Generated Scripts** - Creates engaging, conversational podcast content using OpenAI GPT-4
- 🎙️ **Natural Text-to-Speech** - Converts scripts to high-quality audio using Google TTS
- 🎵 **Instant Audio Playback** - Plays generated podcasts automatically with pygame
- 📁 **Smart File Management** - Saves both scripts and audio files with timestamps
- 🌍 **Any City Worldwide** - Works with any city using geocoding
- ⏰ **8-Hour Forecast** - Includes detailed hourly forecasts
- 📱 **User-Friendly** - Simple command-line interface

## 🎧 Sample Output

Your generated podcast will include:
- Warm, conversational weather introduction
- Current temperature, humidity, and conditions
- "Feels like" temperature and practical advice
- Hourly forecast for the day ahead  
- Weather-appropriate clothing and activity suggestions
- Professional podcast-style outro

## 🚀 Quick Start

### Prerequisites

- **Python 3.7+** - [Download here](https://www.python.org/downloads/)
- **OpenAI API Key** - [Get yours here](https://platform.openai.com/api-keys)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/weather-podcast-generator.git
   cd weather-podcast-generator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   
   **Linux/macOS:**
   ```bash
   export OPENAI_API_KEY='your-openai-api-key-here'
   ```
   
   **Windows:**
   ```cmd
   set OPENAI_API_KEY=your-openai-api-key-here
   ```
   
   **Or create a `.env` file:**
   ```
   OPENAI_API_KEY=your-openai-api-key-here
   ```

### Usage

Run the script and follow the prompts:

```bash
python3 forecastify/forecastify.py
```

**That's it!** The script will:
1. 📍 Ask for your city (defaults to New York)
2. 🌐 Fetch real-time weather data
3. 🤖 Generate an engaging podcast script using AI
4. 🎵 Convert the script to natural-sounding audio
5. ▶️ Play your personalized weather podcast
6. 💾 Save both script and audio files with timestamps

## 📁 Output Files

Generated files are saved in the project directory:

- **`weather_script_YYYYMMDD_HHMMSS.txt`** - AI-generated podcast script
- **`weather_podcast_YYYYMMDD_HHMMSS.mp3`** - High-quality audio podcast file

## 🛠️ Technical Details

### Dependencies

| Package | Purpose | Version |
|---------|---------|---------|
| `openai` | AI script generation | >=1.0.0 |
| `requests` | HTTP requests for weather data | >=2.31.0 |
| `gTTS` | Google Text-to-Speech conversion | >=2.4.0 |
| `pygame` | Audio playback functionality | >=2.5.0 |

### APIs Used

- **🌤️ [Open-Meteo](https://open-meteo.com/)** - Free weather data API (no key required)
  - Current weather conditions
  - Hourly forecasts  
  - Global geocoding
- **🤖 [OpenAI GPT-4](https://openai.com/)** - AI-powered script generation
- **🗣️ [Google Text-to-Speech](https://gtts.readthedocs.io/)** - Natural audio conversion

## 🌍 Supported Locations

Works with **any city worldwide**! The script uses intelligent geocoding to find coordinates for:
- Major cities (e.g., "New York", "London", "Tokyo")
- Cities with state/country (e.g., "Paris, France", "Portland, Oregon")  
- International locations in multiple languages

## 🎨 Customization

### Modify Podcast Style

Edit the `generate_podcast_script()` method in `forecastify.py` to customize:
- Podcast tone and personality
- Script length (currently 300-400 words)
- Weather focus areas
- Intro/outro style

### Change Voice Settings

Modify the `text_to_speech()` method:
- Language: `lang='en'` (supports 100+ languages)
- Speed: `slow=False` (set to True for slower speech)
- Voice quality settings

## 🤝 Contributing

We welcome contributions! Here are ways to help:

- 🐛 **Report bugs** by creating an issue
- 💡 **Suggest features** for new functionality  
- 🔧 **Submit pull requests** for improvements
- 📖 **Improve documentation**

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Open-Meteo](https://open-meteo.com/) for providing free, high-quality weather data
- [OpenAI](https://openai.com/) for powerful GPT-4 language model
- [gTTS](https://gtts.readthedocs.io/) for Google Text-to-Speech integration
- The Python community for excellent libraries and tools

## 📞 Support

Having issues? Here are some quick fixes:

**API Key Issues:**
- Ensure your OpenAI API key is valid and has credits
- Check that the environment variable is set correctly

**Audio Issues:**
- Make sure your system has audio output capabilities
- Try installing `pygame` separately: `pip install pygame`

**City Not Found:**
- Try using full city names with country (e.g., "London, UK")
- Check spelling and try alternative city names

---

<div align="center">

**⭐ If this project helped you, please give it a star! ⭐**

Made with ❤️ for weather enthusiasts and podcast lovers

</div>