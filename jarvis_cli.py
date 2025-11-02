#!/usr/bin/env python3
"""
JARVIS CLI Mode - Text-based interaction without voice
Useful for testing or when microphone is not available
"""

import sys
from jarvis import Jarvis

class JarvisCLI(Jarvis):
    """CLI version of JARVIS without voice interaction"""
    
    def __init__(self):
        """Initialize JARVIS CLI mode"""
        # Initialize parent but skip voice setup
        self.load_config()
        print("JARVIS CLI Mode - Text-based interaction")
        
    def speak(self, text):
        """Override speak to just print text"""
        print(f"JARVIS: {text}")
        
    def listen(self):
        """Override listen to get text input"""
        try:
            query = input("You: ").strip().lower()
            return query
        except EOFError:
            return "exit"
        except KeyboardInterrupt:
            return "exit"
            
    def greet_user(self):
        """Greet the user"""
        import datetime
        hour = datetime.datetime.now().hour
        
        if 0 <= hour < 12:
            greeting = "Good Morning"
        elif 12 <= hour < 18:
            greeting = "Good Afternoon"
        else:
            greeting = "Good Evening"
            
        self.speak(f"{greeting}, {self.config['user_name']}! I am JARVIS (CLI Mode). How may I help you today?")
        self.speak("Type 'help' to see what I can do, or 'exit' to quit.")

def main():
    """Main entry point for CLI mode"""
    print("=" * 50)
    print("JARVIS CLI - Text-based Assistant")
    print("=" * 50)
    
    jarvis = JarvisCLI()
    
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
