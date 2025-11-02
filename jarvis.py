#!/usr/bin/env python3
"""
JARVIS - Just A Rather Very Intelligent System
A Python-based AI assistant with voice interaction capabilities
"""

import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import sys
import random
import requests
import json
from pathlib import Path

class Jarvis:
    def __init__(self):
        """Initialize JARVIS with speech engine and recognizer"""
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.setup_voice()
        self.load_config()
        
    def setup_voice(self):
        """Configure text-to-speech engine"""
        voices = self.engine.getProperty('voices')
        # Try to set a male voice (usually index 0)
        self.engine.setProperty('voice', voices[0].id)
        self.engine.setProperty('rate', 180)  # Speed of speech
        self.engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
        
    def load_config(self):
        """Load configuration from config file"""
        config_path = Path('config.json')
        if config_path.exists():
            with open(config_path, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = {
                'weather_api_key': '',
                'user_name': 'Sir',
                'city': 'London'
            }
            
    def speak(self, text):
        """Convert text to speech"""
        print(f"JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
        
    def listen(self):
        """Listen to user's voice command"""
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.pause_threshold = 1
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                print("Recognizing...")
                query = self.recognizer.recognize_google(audio, language='en-US')
                print(f"You said: {query}")
                return query.lower()
            except sr.WaitTimeoutError:
                return "timeout"
            except sr.UnknownValueError:
                return "none"
            except sr.RequestError:
                self.speak("Sorry, my speech recognition service is unavailable")
                return "none"
            except Exception as e:
                print(f"Error: {e}")
                return "none"
                
    def greet_user(self):
        """Greet the user based on time of day"""
        hour = datetime.datetime.now().hour
        
        if 0 <= hour < 12:
            greeting = "Good Morning"
        elif 12 <= hour < 18:
            greeting = "Good Afternoon"
        else:
            greeting = "Good Evening"
            
        self.speak(f"{greeting}, {self.config['user_name']}! I am JARVIS, your personal assistant. How may I help you today?")
        
    def get_time(self):
        """Tell current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        self.speak(f"The time is {current_time}")
        
    def get_date(self):
        """Tell current date"""
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        day = datetime.datetime.now().strftime("%A")
        self.speak(f"Today is {day}, {current_date}")
        
    def search_wikipedia(self, query):
        """Search Wikipedia for information"""
        self.speak("Searching Wikipedia...")
        query = query.replace("wikipedia", "").strip()
        try:
            results = wikipedia.summary(query, sentences=2)
            self.speak("According to Wikipedia")
            self.speak(results)
        except wikipedia.exceptions.DisambiguationError as e:
            self.speak(f"Multiple results found. Please be more specific. Options include: {', '.join(e.options[:3])}")
        except wikipedia.exceptions.PageError:
            self.speak("Sorry, I couldn't find any information on that topic")
        except Exception as e:
            self.speak("Sorry, I encountered an error while searching Wikipedia")
            
    def open_website(self, website):
        """Open popular websites"""
        websites = {
            'youtube': 'https://www.youtube.com',
            'google': 'https://www.google.com',
            'github': 'https://www.github.com',
            'stackoverflow': 'https://stackoverflow.com',
            'reddit': 'https://www.reddit.com',
            'twitter': 'https://www.twitter.com',
            'facebook': 'https://www.facebook.com',
            'linkedin': 'https://www.linkedin.com',
            'amazon': 'https://www.amazon.com',
        }
        
        for site, url in websites.items():
            if site in website:
                self.speak(f"Opening {site}")
                webbrowser.open(url)
                return True
        return False
        
    def search_google(self, query):
        """Search Google for a query"""
        query = query.replace("search", "").replace("google", "").strip()
        self.speak(f"Searching Google for {query}")
        url = f"https://www.google.com/search?q={query}"
        webbrowser.open(url)
        
    def get_weather(self, city=None):
        """Get weather information"""
        if city is None:
            city = self.config.get('city', 'London')
            
        api_key = self.config.get('weather_api_key', '')
        
        if not api_key:
            self.speak("Weather API key not configured. Please add your OpenWeatherMap API key to config.json")
            return
            
        try:
            base_url = "http://api.openweathermap.org/data/2.5/weather?"
            complete_url = f"{base_url}q={city}&appid={api_key}&units=metric"
            response = requests.get(complete_url)
            data = response.json()
            
            if data["cod"] != "404":
                main = data["main"]
                weather = data["weather"][0]
                temperature = main["temp"]
                description = weather["description"]
                self.speak(f"The temperature in {city} is {temperature} degrees Celsius with {description}")
            else:
                self.speak(f"City {city} not found")
        except Exception as e:
            self.speak("Sorry, I couldn't fetch the weather information")
            
    def tell_joke(self):
        """Tell a random joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't programmers like nature? It has too many bugs!",
            "What do you call a bear with no teeth? A gummy bear!",
            "Why did the math book look so sad? Because it had too many problems!",
            "What do you call a fake noodle? An impasta!",
            "Why did the coffee file a police report? It got mugged!",
            "What do you call a can opener that doesn't work? A can't opener!"
        ]
        self.speak(random.choice(jokes))
        
    def calculate(self, expression):
        """Perform basic calculations"""
        try:
            # Remove common words from the expression
            expression = expression.replace("calculate", "").replace("what is", "").strip()
            expression = expression.replace("plus", "+").replace("minus", "-")
            expression = expression.replace("times", "*").replace("multiplied by", "*")
            expression = expression.replace("divided by", "/").replace("divide", "/")
            
            result = eval(expression)
            self.speak(f"The answer is {result}")
        except Exception as e:
            self.speak("Sorry, I couldn't calculate that")
            
    def system_info(self):
        """Provide system information"""
        self.speak(f"You are running on {sys.platform} operating system")
        
    def process_command(self, query):
        """Process user commands"""
        if query in ["timeout", "none"]:
            return True
            
        # Exit commands
        if any(word in query for word in ['exit', 'quit', 'goodbye', 'bye', 'stop']):
            self.speak("Goodbye! Have a great day!")
            return False
            
        # Time
        elif 'time' in query:
            self.get_time()
            
        # Date
        elif 'date' in query:
            self.get_date()
            
        # Wikipedia
        elif 'wikipedia' in query:
            self.search_wikipedia(query)
            
        # Open websites
        elif 'open' in query:
            if not self.open_website(query):
                self.speak("Sorry, I don't know that website")
                
        # Google search
        elif 'search' in query or 'google' in query:
            self.search_google(query)
            
        # Weather
        elif 'weather' in query:
            self.get_weather()
            
        # Joke
        elif 'joke' in query:
            self.tell_joke()
            
        # Calculate
        elif any(word in query for word in ['calculate', 'what is', 'plus', 'minus', 'times', 'divided']):
            self.calculate(query)
            
        # System info
        elif 'system' in query or 'operating system' in query:
            self.system_info()
            
        # Who are you
        elif 'who are you' in query or 'what are you' in query:
            self.speak("I am JARVIS, Just A Rather Very Intelligent System. I am your personal AI assistant created to help you with various tasks.")
            
        # Help
        elif 'help' in query or 'what can you do' in query:
            self.speak("I can help you with many things. I can tell you the time and date, search Wikipedia, open websites, search Google, tell jokes, perform calculations, and much more. Just ask me!")
            
        else:
            self.speak("I'm not sure how to help with that. Try asking me about the time, weather, or say 'help' to know what I can do.")
            
        return True
        
    def run(self):
        """Main loop to run JARVIS"""
        self.greet_user()
        
        while True:
            query = self.listen()
            
            if not self.process_command(query):
                break

def main():
    """Main entry point"""
    print("=" * 50)
    print("JARVIS - Just A Rather Very Intelligent System")
    print("=" * 50)
    
    jarvis = Jarvis()
    
    try:
        jarvis.run()
    except KeyboardInterrupt:
        jarvis.speak("Shutting down. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
