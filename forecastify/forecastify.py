#!/usr/bin/env python3
"""
Daily Weather Podcast Generator

This script fetches daily weather data, generates a podcast script using OpenAI,
and converts it to audio using text-to-speech.
"""

import os
import requests
import json
from datetime import datetime
from typing import Dict, Any
import openai
from gtts import gTTS
import pygame
from pathlib import Path

class WeatherPodcastGenerator:
    def __init__(self, openai_api_key: str):
        """Initialize the weather podcast generator."""
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        self.geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
        self.weather_url = "https://api.open-meteo.com/v1/forecast"
        
    def get_coordinates(self, city: str) -> tuple[float, float]:
        """Get latitude and longitude for a city using Open-Meteo geocoding."""
        try:
            params = {"name": city, "count": 1, "language": "en", "format": "json"}
            response = requests.get(self.geocoding_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if not data.get("results"):
                raise Exception(f"City '{city}' not found")
            
            result = data["results"][0]
            return result["latitude"], result["longitude"]
            
        except requests.RequestException as e:
            raise Exception(f"Error getting coordinates: {e}")
    
    def get_weather_data(self, city: str = "New York") -> Dict[str, Any]:
        """
        Fetch current weather data for a specified city using Open-Meteo (free API).
        
        Args:
            city: City name for weather lookup
            
        Returns:
            Dictionary containing weather data
        """
        try:
            # Get coordinates for the city
            lat, lon = self.get_coordinates(city)
            
            # Get weather data from Open-Meteo
            params = {
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
                "hourly": "temperature_2m,weather_code,wind_speed_10m",
                "forecast_days": 1,
                "timezone": "auto"
            }
            
            response = requests.get(self.weather_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Weather code to description mapping (WMO codes)
            weather_codes = {
                0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
                45: "Fog", 48: "Depositing rime fog", 51: "Light drizzle", 53: "Moderate drizzle",
                55: "Dense drizzle", 56: "Light freezing drizzle", 57: "Dense freezing drizzle",
                61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain", 66: "Light freezing rain",
                67: "Heavy freezing rain", 71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
                77: "Snow grains", 80: "Slight rain showers", 81: "Moderate rain showers",
                82: "Violent rain showers", 85: "Slight snow showers", 86: "Heavy snow showers",
                95: "Thunderstorm", 96: "Thunderstorm with slight hail", 99: "Thunderstorm with heavy hail"
            }
            
            current = data["current"]
            hourly = data["hourly"]
            
            # Create forecast for next 8 hours
            forecast_hours = []
            for i in range(min(8, len(hourly["time"]))):
                time_str = hourly["time"][i].split("T")[1][:5]  # Extract HH:MM
                temp = hourly["temperature_2m"][i]
                weather_desc = weather_codes.get(hourly["weather_code"][i], "Unknown")
                forecast_hours.append({
                    "time": time_str,
                    "temperature": temp,
                    "description": weather_desc
                })
            
            return {
                "current": {
                    "temp": current["temperature_2m"],
                    "feels_like": current["apparent_temperature"],
                    "humidity": current["relative_humidity_2m"],
                    "description": weather_codes.get(current["weather_code"], "Unknown"),
                    "wind_speed": current["wind_speed_10m"]
                },
                "forecast": forecast_hours,
                "city": city,
                "coordinates": {"lat": lat, "lon": lon},
                "timestamp": datetime.now().isoformat()
            }
            
        except requests.RequestException as e:
            raise Exception(f"Error fetching weather data: {e}")
    
    def generate_podcast_script(self, weather_data: Dict[str, Any]) -> str:
        """
        Generate a podcast script using OpenAI based on weather data.
        
        Args:
            weather_data: Weather information dictionary
            
        Returns:
            Generated podcast script as string
        """
        try:
            current = weather_data["current"]
            forecast = weather_data["forecast"]
            city = weather_data["city"]
            
            # Extract key weather information
            temp = current["temp"]
            feels_like = current["feels_like"]
            humidity = current["humidity"]
            description = current["description"]
            wind_speed = current["wind_speed"]
            
            # Get today's forecast highlights
            today_forecast = []
            for item in forecast[:4]:  # Next 12 hours
                today_forecast.append(f"{item['time']}: {item['temperature']}°C, {item['description']}")
            
            prompt = f"""
            Create a friendly, engaging 2-3 minute weather podcast script for today's weather in {city}.
            
            Current Weather:
            - Temperature: {temp}°C (feels like {feels_like}°C)
            - Conditions: {description}
            - Humidity: {humidity}%
            - Wind speed: {wind_speed} m/s
            
            Today's Forecast:
            {chr(10).join(today_forecast)}
            
            Please create a script that:
            1. Has a warm, conversational tone
            2. Includes a catchy intro and outro
            3. Gives practical advice based on the weather
            4. Is around 300-400 words
            5. Sounds natural when spoken aloud
            6. Includes the date: {datetime.now().strftime("%B %d, %Y")}
            
            Format it as a complete podcast script ready to be read aloud.
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a friendly weather podcast host who creates engaging, informative weather reports."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=600,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            raise Exception(f"Error generating podcast script: {e}")
    
    def text_to_speech(self, script: str, output_file: str = "weather_podcast.mp3") -> str:
        """
        Convert the podcast script to audio using gTTS.
        
        Args:
            script: The podcast script text
            output_file: Output audio file name
            
        Returns:
            Path to the generated audio file
        """
        try:
            # Create gTTS object
            tts = gTTS(text=script, lang='en', slow=False)
            
            # Save to file
            output_path = Path(output_file)
            tts.save(str(output_path))
            
            print(f"Audio saved to: {output_path.absolute()}")
            return str(output_path.absolute())
            
        except Exception as e:
            raise Exception(f"Error generating audio: {e}")
    
    def play_audio(self, audio_file: str):
        """
        Play the generated audio file.
        
        Args:
            audio_file: Path to the audio file
        """
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(audio_file)
            pygame.mixer.music.play()
            
            print("Playing audio... Press Enter to stop.")
            input()
            pygame.mixer.music.stop()
            pygame.mixer.quit()
            
        except Exception as e:
            print(f"Error playing audio: {e}")
    
    def generate_daily_podcast(self, city: str = "New York", play_audio: bool = True) -> str:
        """
        Complete workflow: fetch weather, generate script, create audio.
        
        Args:
            city: City for weather data
            play_audio: Whether to play the generated audio
            
        Returns:
            Path to the generated audio file
        """
        try:
            print(f"Fetching weather data for {city}...")
            weather_data = self.get_weather_data(city)
            
            print("Generating podcast script...")
            script = self.generate_podcast_script(weather_data)
            
            # Save script to file
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            script_file = f"weather_script_{timestamp}.txt"
            with open(script_file, 'w') as f:
                f.write(script)
            print(f"Script saved to: {script_file}")
            
            print("Converting to audio...")
            audio_file = f"weather_podcast_{timestamp}.mp3"
            audio_path = self.text_to_speech(script, audio_file)
            
            if play_audio:
                self.play_audio(audio_path)
            
            return audio_path
            
        except Exception as e:
            print(f"Error in podcast generation: {e}")
            return ""

def main():
    """Main function to run the weather podcast generator."""
    # Get OpenAI API key from environment variables
    openai_api_key = os.getenv('OPENAI_API_KEY')
    
    if not openai_api_key:
        print("Error: OPENAI_API_KEY environment variable not set")
        print("Set it with: export OPENAI_API_KEY='your-api-key-here'")
        return
    
    # Get city from user input or use default
    city = input("Enter city name (default: New York): ").strip()
    if not city:
        city = "New York"
    
    # Create generator and run (no weather API key needed for Open-Meteo)
    generator = WeatherPodcastGenerator(openai_api_key)
    audio_file = generator.generate_daily_podcast(city)
    
    if audio_file:
        print(f"\nPodcast generation complete!")
        print(f"Audio file: {audio_file}")
    else:
        print("Podcast generation failed.")

if __name__ == "__main__":
    main()