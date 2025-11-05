#!/usr/bin/env python3
"""
Educational Chatbot - Main Interface
Interactive CLI for the educational chatbot
"""

import sys
import os
from content_manager import ContentManager
from chatbot_engine import EducationalChatbot


def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')


def print_header():
    """Print application header"""
    print("=" * 70)
    print("              EDUCATIONAL CHATBOT - Interactive Learning")
    print("=" * 70)
    print()


def main():
    """Main application entry point"""
    # Initialize content manager and chatbot
    content_manager = ContentManager(storage_path="knowledge_base")
    chatbot = EducationalChatbot(content_manager)

    # Clear screen and show header
    clear_screen()
    print_header()

    # Greet user
    print(chatbot.greet())
    print()

    # Main conversation loop
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()

            if not user_input:
                continue

            # Check for exit commands
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\nBot: Goodbye! Keep learning and growing! 🌟")
                break

            # Process message and get response
            response = chatbot.process_message(user_input)

            # Display response
            print(f"\nBot: {response}\n")

        except KeyboardInterrupt:
            print("\n\nBot: Goodbye! Keep learning and growing! 🌟")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()
