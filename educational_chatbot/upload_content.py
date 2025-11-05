#!/usr/bin/env python3
"""
Content Uploader Utility
Tool for uploading educational content to the chatbot
"""

import sys
import argparse
from content_manager import ContentManager


def interactive_upload(content_manager: ContentManager):
    """Interactive mode for uploading content"""
    print("\n=== Interactive Content Upload ===\n")

    # Get topic information
    topic_name = input("Enter topic name: ").strip()
    if not topic_name:
        print("Topic name cannot be empty!")
        return

    description = input("Enter topic description: ").strip()
    if not description:
        print("Description cannot be empty!")
        return

    difficulty = input("Enter difficulty level (beginner/intermediate/advanced) [beginner]: ").strip().lower()
    if difficulty not in ['beginner', 'intermediate', 'advanced']:
        difficulty = 'beginner'

    # Add topic
    content_manager.add_topic(topic_name, description, difficulty)

    # Add concepts
    print(f"\nNow let's add concepts to '{topic_name}'")
    print("(Press Ctrl+C when done adding concepts)\n")

    concept_count = 0
    try:
        while True:
            print(f"\n--- Concept {concept_count + 1} ---")

            concept_title = input("Concept title (or press Enter to finish): ").strip()
            if not concept_title:
                break

            print("Enter concept content (press Enter twice to finish):")
            content_lines = []
            empty_count = 0
            while empty_count < 2:
                line = input()
                if line.strip() == "":
                    empty_count += 1
                else:
                    empty_count = 0
                content_lines.append(line)

            content = '\n'.join(content_lines).strip()

            # Get examples
            examples = []
            print("\nAdd examples? (y/n) [n]: ", end="")
            if input().strip().lower() == 'y':
                print("Enter examples (one per line, empty line to finish):")
                while True:
                    example = input("Example: ").strip()
                    if not example:
                        break
                    examples.append(example)

            # Get quiz questions
            quiz_questions = []
            print("\nAdd quiz questions? (y/n) [n]: ", end="")
            if input().strip().lower() == 'y':
                print("Enter quiz questions (empty question to finish):")
                while True:
                    question = input("Question: ").strip()
                    if not question:
                        break

                    answer = input("Answer: ").strip()

                    print("Add multiple choice options? (y/n) [n]: ", end="")
                    options = []
                    if input().strip().lower() == 'y':
                        print("Enter options (empty to finish):")
                        while True:
                            option = input("Option: ").strip()
                            if not option:
                                break
                            options.append(option)

                    quiz_questions.append({
                        "question": question,
                        "answer": answer,
                        "options": options
                    })

            # Add concept
            content_manager.add_concept(
                topic_name=topic_name,
                concept_title=concept_title,
                content=content,
                examples=examples if examples else None,
                quiz_questions=quiz_questions if quiz_questions else None
            )

            concept_count += 1

    except KeyboardInterrupt:
        print("\n\nFinished adding concepts.")

    print(f"\n✓ Topic '{topic_name}' created with {concept_count} concepts!")


def upload_from_file(content_manager: ContentManager, file_path: str, topic_name: str):
    """Upload content from a file"""
    if content_manager.upload_from_file(file_path, topic_name):
        print(f"✓ Content uploaded successfully to topic '{topic_name}'")
    else:
        print("✗ Failed to upload content")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Upload educational content to the chatbot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python upload_content.py

  # Upload from file
  python upload_content.py --file content.txt --topic "Python Basics"

  # Quick add topic
  python upload_content.py --quick-topic "Math" --description "Basic mathematics"
        """
    )

    parser.add_argument(
        '--file', '-f',
        help='Path to content file to upload'
    )

    parser.add_argument(
        '--topic', '-t',
        help='Topic name for the content'
    )

    parser.add_argument(
        '--quick-topic',
        help='Quickly create a topic with just name and description'
    )

    parser.add_argument(
        '--description', '-d',
        help='Topic description (for quick-topic mode)'
    )

    parser.add_argument(
        '--difficulty',
        choices=['beginner', 'intermediate', 'advanced'],
        default='beginner',
        help='Difficulty level (default: beginner)'
    )

    parser.add_argument(
        '--storage-path',
        default='knowledge_base',
        help='Path to knowledge base storage (default: knowledge_base)'
    )

    args = parser.parse_args()

    # Initialize content manager
    content_manager = ContentManager(storage_path=args.storage_path)

    # Handle different modes
    if args.quick_topic:
        # Quick topic creation
        if not args.description:
            print("Error: --description required for --quick-topic")
            sys.exit(1)

        content_manager.add_topic(
            args.quick_topic,
            args.description,
            args.difficulty
        )
        print(f"✓ Topic '{args.quick_topic}' created!")

    elif args.file:
        # File upload mode
        if not args.topic:
            print("Error: --topic required when using --file")
            sys.exit(1)

        upload_from_file(content_manager, args.file, args.topic)

    else:
        # Interactive mode
        interactive_upload(content_manager)


if __name__ == "__main__":
    main()
