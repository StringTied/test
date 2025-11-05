#!/usr/bin/env python3
"""
Example usage of the Educational Chatbot Framework
Demonstrates how to programmatically create content and use the chatbot
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from content_manager import ContentManager
from chatbot_engine import EducationalChatbot


def create_sample_content():
    """Create sample educational content"""
    # Initialize content manager
    cm = ContentManager(storage_path="example_knowledge_base")

    # Create a topic about Machine Learning
    cm.add_topic(
        topic_name="Machine Learning Basics",
        description="Introduction to fundamental concepts in machine learning",
        difficulty_level="intermediate"
    )

    # Add concepts
    cm.add_concept(
        topic_name="Machine Learning Basics",
        concept_title="What is Machine Learning?",
        content="Machine Learning is a subset of artificial intelligence that enables "
                "systems to learn and improve from experience without being explicitly "
                "programmed. It focuses on developing computer programs that can access "
                "data and use it to learn for themselves.",
        examples=[
            "Email spam filters that learn to identify spam based on user actions",
            "Recommendation systems like Netflix suggesting movies based on viewing history",
            "Voice assistants understanding natural language through training"
        ],
        quiz_questions=[
            {
                "question": "What is the main characteristic of machine learning?",
                "answer": "Learning from data without explicit programming",
                "options": [
                    "Writing complex algorithms manually",
                    "Learning from data without explicit programming",
                    "Using pre-defined rules only",
                    "Requiring constant human intervention"
                ]
            }
        ]
    )

    cm.add_concept(
        topic_name="Machine Learning Basics",
        concept_title="Types of Machine Learning",
        content="There are three main types of machine learning: Supervised Learning "
                "(learning from labeled data), Unsupervised Learning (finding patterns "
                "in unlabeled data), and Reinforcement Learning (learning through "
                "trial and error with rewards).",
        examples=[
            "Supervised: Predicting house prices based on historical data",
            "Unsupervised: Customer segmentation in marketing",
            "Reinforcement: Training a robot to walk through trial and error"
        ]
    )

    cm.add_concept(
        topic_name="Machine Learning Basics",
        concept_title="Training and Testing",
        content="In machine learning, data is typically split into training and testing "
                "sets. The training set is used to teach the model patterns, while the "
                "testing set evaluates how well the model performs on unseen data. This "
                "helps prevent overfitting and ensures the model generalizes well.",
        examples=[
            "80/20 split: 80% of data for training, 20% for testing",
            "Cross-validation: Multiple train/test splits for robust evaluation"
        ]
    )

    print("✓ Sample content created successfully!")
    return cm


def demonstrate_chatbot():
    """Demonstrate chatbot functionality"""
    # Create sample content
    cm = create_sample_content()

    # Initialize chatbot
    bot = EducationalChatbot(cm)

    print("\n" + "="*70)
    print("EDUCATIONAL CHATBOT DEMONSTRATION")
    print("="*70 + "\n")

    # Simulate conversation
    test_queries = [
        "What topics can you teach?",
        "Teach me about Machine Learning Basics",
        "Explain supervised learning",
        "Give me an example",
    ]

    for query in test_queries:
        print(f"User: {query}")
        response = bot.process_message(query)
        print(f"\nBot: {response}\n")
        print("-" * 70 + "\n")

    # Show stats
    print("User: Show me statistics")
    response = bot.process_message("stats")
    print(f"\nBot: {response}\n")


def demonstrate_file_upload():
    """Demonstrate uploading content from file"""
    cm = ContentManager(storage_path="file_upload_demo")

    # Create topic first
    cm.add_topic(
        topic_name="Python Programming",
        description="Learn Python programming from basics to advanced concepts",
        difficulty_level="beginner"
    )

    # Upload from file
    file_path = os.path.join(
        os.path.dirname(__file__),
        "python_basics.txt"
    )

    if os.path.exists(file_path):
        cm.upload_from_file(file_path, "Python Programming")
        print("\n✓ Content uploaded from file successfully!")

        # Show what was uploaded
        topic = cm.get_topic("Python Programming")
        print(f"\nUploaded {len(topic['concepts'])} concepts:")
        for concept in topic['concepts']:
            print(f"  - {concept['title']}")
    else:
        print(f"Example file not found: {file_path}")


if __name__ == "__main__":
    print("=== Educational Chatbot Framework - Examples ===\n")

    print("1. Demonstrating programmatic content creation and chatbot...")
    demonstrate_chatbot()

    print("\n" + "="*70 + "\n")

    print("2. Demonstrating file upload...")
    demonstrate_file_upload()

    print("\n" + "="*70)
    print("Demo completed! Check the generated knowledge bases:")
    print("  - example_knowledge_base/")
    print("  - file_upload_demo/")
