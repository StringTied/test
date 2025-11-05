# Quick Start Guide 🚀

Get started with the Educational Chatbot Framework in 5 minutes!

## Step 1: Upload Your First Content (2 minutes)

### Option A: Use the Example Content

```bash
cd educational_chatbot
python upload_content.py --quick-topic "Python Programming" \
    --description "Learn Python from basics" \
    --difficulty beginner

python upload_content.py --file examples/python_basics.txt \
    --topic "Python Programming"
```

### Option B: Create Your Own

```bash
python upload_content.py
```

Then follow the interactive prompts:
- Enter a topic name (e.g., "History")
- Add a description (e.g., "World History")
- Choose difficulty (beginner/intermediate/advanced)
- Add concepts one by one

## Step 2: Start the Chatbot (1 minute)

```bash
python main.py
```

## Step 3: Start Learning! (2 minutes)

Try these commands in the chatbot:

```
You: topics
→ See what's available

You: teach me about Python Programming
→ Start learning

You: next
→ Move to next concept

You: example
→ See examples

You: quiz me
→ Test your knowledge
```

## That's It! 🎉

You now have a working educational chatbot!

## What's Next?

### Add More Content

```bash
# Create a new topic
python upload_content.py --quick-topic "Mathematics" \
    --description "Basic math concepts" \
    --difficulty beginner
```

### Use Programmatically

```python
from content_manager import ContentManager
from chatbot_engine import EducationalChatbot

cm = ContentManager()
bot = EducationalChatbot(cm)
response = bot.process_message("What can you teach?")
print(response)
```

### Run the Demo

```bash
cd examples
python example_usage.py
```

### Read the Full Documentation

Check out [README.md](README.md) for complete documentation.

## Troubleshooting

**Nothing to teach?**
→ Upload content first using `upload_content.py`

**Can't find a topic?**
→ Type `topics` in the chatbot to see available topics

**Need help?**
→ Type `help` in the chatbot

---

**Ready to build your own educational assistant? Start uploading content!** 📚
