# Educational Chatbot Framework 🎓

A powerful, flexible framework for creating educational chatbots that can teach any subject matter. Upload your content, and let the chatbot teach it interactively to users!

## Features

✨ **Easy Content Management**
- Upload educational content via files or interactive CLI
- Organize content into topics and concepts
- Support for examples and quiz questions
- JSON-based knowledge storage

🤖 **Intelligent Teaching**
- Interactive conversational interface
- Adaptive teaching based on user queries
- Progressive learning through structured concepts
- Natural language question answering

📚 **Rich Learning Experience**
- Step-by-step concept presentation
- Real-world examples
- Interactive quizzes
- Progress tracking

🔧 **Developer Friendly**
- Simple Python API
- Modular architecture
- Easy to extend and customize
- Well-documented code

## Installation

### Requirements

- Python 3.7 or higher
- No external dependencies (uses only Python standard library)

### Setup

1. Clone or download this repository
2. Navigate to the `educational_chatbot` directory
3. You're ready to go! No pip install needed.

```bash
cd educational_chatbot
```

## Quick Start

### 1. Upload Content

**Option A: Interactive Mode**

```bash
python upload_content.py
```

Follow the prompts to create a topic and add concepts.

**Option B: From a Text File**

Create a text file with your content (see `examples/python_basics.txt` for format):

```text
## Concept Title 1

Concept explanation goes here...

Example: An example of the concept

## Concept Title 2

Another concept explanation...
```

Then upload it:

```bash
python upload_content.py --file my_content.txt --topic "My Topic"
```

**Option C: Quick Topic Creation**

```bash
python upload_content.py --quick-topic "Mathematics" --description "Basic math concepts" --difficulty beginner
```

### 2. Start the Chatbot

```bash
python main.py
```

Or make it executable and run directly:

```bash
chmod +x main.py
./main.py
```

### 3. Interact and Learn!

```
You: What topics can you teach?
Bot: [Lists available topics]

You: Teach me about Python Programming
Bot: [Starts teaching the first concept]

You: next
Bot: [Shows next concept]

You: explain variables
Bot: [Explains variables in detail]

You: quiz me on Python Programming
Bot: [Starts a quiz]
```

## Content Format

### Text File Format

Content files should use markdown-style headers (`##`) for concept titles:

```text
## Concept Title

Detailed explanation of the concept here. You can write multiple paragraphs.

Example: First example showing how to use this concept

Example: Second example with more details

## Another Concept

More content here...
```

### Programmatic API

```python
from content_manager import ContentManager
from chatbot_engine import EducationalChatbot

# Initialize
cm = ContentManager(storage_path="my_knowledge_base")

# Create a topic
cm.add_topic(
    topic_name="Physics",
    description="Fundamental physics concepts",
    difficulty_level="intermediate"
)

# Add a concept
cm.add_concept(
    topic_name="Physics",
    concept_title="Newton's First Law",
    content="An object at rest stays at rest, and an object in motion...",
    examples=[
        "A book on a table remains still until pushed",
        "A hockey puck slides on ice with minimal friction"
    ],
    quiz_questions=[
        {
            "question": "What is Newton's First Law also called?",
            "answer": "Law of Inertia",
            "options": ["Law of Inertia", "Law of Acceleration", "Law of Gravity"]
        }
    ]
)

# Use the chatbot
bot = EducationalChatbot(cm)
response = bot.process_message("Teach me about Physics")
print(response)
```

## Available Commands

### In the Chatbot

| Command | Description |
|---------|-------------|
| `topics` | List all available topics |
| `teach me about [topic]` | Start learning a specific topic |
| `explain [concept]` | Get explanation of a concept |
| `next` | Move to next concept |
| `repeat` | Repeat current concept |
| `example` | Show examples for current concept |
| `quiz me on [topic]` | Start a quiz |
| `stats` | Show knowledge base statistics |
| `help` | Show all commands |
| `exit` | Quit the chatbot |

### Content Upload Utility

```bash
# Interactive mode
python upload_content.py

# Upload from file
python upload_content.py --file content.txt --topic "Topic Name"

# Quick topic creation
python upload_content.py --quick-topic "Name" --description "Description"

# Specify storage location
python upload_content.py --storage-path /path/to/storage

# Set difficulty level
python upload_content.py --quick-topic "Advanced Math" --description "..." --difficulty advanced
```

## Project Structure

```
educational_chatbot/
├── __init__.py              # Package initialization
├── content_manager.py       # Content storage and retrieval
├── chatbot_engine.py        # Teaching logic and conversation
├── main.py                  # Interactive CLI interface
├── upload_content.py        # Content upload utility
├── README.md               # This file
├── examples/               # Example content and usage
│   ├── example_usage.py   # Programmatic usage examples
│   └── python_basics.txt  # Sample content file
└── knowledge_base/         # Default storage location (created on first run)
    ├── knowledge_base.json # Stored educational content
    └── metadata.json      # Statistics and metadata
```

## Architecture

### Components

1. **ContentManager** (`content_manager.py`)
   - Manages knowledge base storage
   - Handles content upload and retrieval
   - Provides search functionality
   - Maintains metadata and statistics

2. **EducationalChatbot** (`chatbot_engine.py`)
   - Conversational interface
   - Teaching logic
   - Question answering
   - Quiz functionality

3. **Main Interface** (`main.py`)
   - CLI interaction loop
   - User input/output handling

4. **Upload Utility** (`upload_content.py`)
   - Interactive content creation
   - File parsing and upload
   - Quick topic creation

### Data Flow

```
User Input → Chatbot Engine → Content Manager → Knowledge Base (JSON)
                ↓                      ↓
           Teaching Logic      Search & Retrieval
                ↓                      ↓
           Response ← ← ← ← ← ← ← ← ← ←
```

## Examples

See the `examples/` directory for:
- `example_usage.py` - Comprehensive examples of programmatic usage
- `python_basics.txt` - Sample content file showing the text format

Run the example:

```bash
cd examples
python example_usage.py
```

## Use Cases

### Educational Institutions
- Create custom learning materials for students
- Interactive homework help
- Self-paced learning modules

### Corporate Training
- Onboarding new employees
- Technical documentation assistant
- Skill development programs

### Personal Learning
- Study aid for exams
- Learning new programming languages
- Understanding complex topics

### Documentation
- Interactive product documentation
- API learning assistant
- Tutorial systems

## Customization

### Extending the Chatbot

Add new teaching strategies by extending `EducationalChatbot`:

```python
class MyCustomChatbot(EducationalChatbot):
    def custom_teaching_method(self):
        # Your custom logic here
        pass
```

### Custom Content Parsers

Add support for different file formats:

```python
class CustomContentManager(ContentManager):
    def parse_markdown(self, file_path):
        # Parse markdown files
        pass

    def parse_pdf(self, file_path):
        # Extract content from PDFs
        pass
```

### Adding AI/NLP

Integrate with AI services for smarter responses:

```python
# Add to chatbot_engine.py
def _answer_question(self, question: str) -> str:
    # Get relevant context
    results = self.content_manager.search_concepts(question)

    # Call your AI API
    ai_response = your_ai_api.generate_answer(question, results)

    return ai_response
```

## Knowledge Base Format

The knowledge base is stored in JSON format:

```json
{
  "topics": {
    "Topic Name": {
      "description": "Topic description",
      "difficulty_level": "beginner",
      "concepts": [
        {
          "id": "unique_id",
          "title": "Concept Title",
          "content": "Detailed explanation...",
          "examples": ["Example 1", "Example 2"],
          "quiz_questions": [
            {
              "question": "Question text?",
              "answer": "Correct answer",
              "options": ["Option 1", "Option 2", "Option 3"]
            }
          ],
          "created_at": "2025-01-01T12:00:00"
        }
      ],
      "prerequisites": [],
      "created_at": "2025-01-01T12:00:00",
      "updated_at": "2025-01-01T12:00:00"
    }
  }
}
```

## Troubleshooting

### No topics available
- Run `upload_content.py` to add content first
- Check that `knowledge_base/knowledge_base.json` exists

### Content not loading
- Verify JSON format in knowledge base file
- Check file permissions
- Ensure storage path is correct

### Can't find specific concepts
- Use `topics` command to see available topics
- Check spelling of topic/concept names
- Search is case-insensitive but requires exact words

## Future Enhancements

Potential additions to the framework:

- [ ] Web interface (Flask/Django)
- [ ] Integration with OpenAI/Anthropic APIs
- [ ] Voice interaction support
- [ ] Multi-language support
- [ ] Learning analytics dashboard
- [ ] Collaborative learning features
- [ ] Content recommendation engine
- [ ] Mobile app interface
- [ ] Export to different formats (PDF, HTML)
- [ ] Integration with LMS platforms

## Contributing

This is a framework designed to be customized and extended. Feel free to:
- Add new features
- Improve the teaching algorithms
- Create content parsers for different formats
- Build web or mobile interfaces
- Integrate AI/ML capabilities

## License

This educational chatbot framework is provided as-is for educational purposes.

## Support

For questions or issues:
1. Check this README
2. Review the example code in `examples/`
3. Examine the source code (it's well-commented!)

## Acknowledgments

Built with Python's standard library - no external dependencies required!

---

**Happy Teaching! 🎓📚**
