"""
Educational Chatbot Engine
Provides interactive teaching based on uploaded content
"""

import random
from typing import Dict, List, Optional, Tuple
from content_manager import ContentManager


class EducationalChatbot:
    """Interactive chatbot for teaching educational content"""

    def __init__(self, content_manager: ContentManager):
        """
        Initialize the chatbot

        Args:
            content_manager: ContentManager instance for accessing knowledge base
        """
        self.content_manager = content_manager
        self.current_topic = None
        self.current_concept_index = 0
        self.user_level = "beginner"  # beginner, intermediate, advanced
        self.conversation_history = []
        self.quiz_mode = False

    def greet(self) -> str:
        """Return greeting message"""
        return """
Welcome to the Educational Chatbot! 🎓

I'm here to help you learn about various topics. I can:
- Teach you about different subjects step by step
- Answer questions about specific concepts
- Quiz you to test your understanding
- Adapt to your learning level

To get started, try:
- "What topics can you teach?"
- "Teach me about [topic name]"
- "Explain [concept]"
- "Quiz me on [topic]"
- "Help" for more commands

What would you like to learn today?
"""

    def process_message(self, user_input: str) -> str:
        """
        Process user input and generate appropriate response

        Args:
            user_input: User's message

        Returns:
            Bot's response
        """
        # Store in conversation history
        self.conversation_history.append({
            "role": "user",
            "message": user_input
        })

        user_input_lower = user_input.lower().strip()

        # Handle different types of queries
        response = None

        # Command handling
        if user_input_lower in ["help", "commands", "what can you do"]:
            response = self._help_message()

        elif any(phrase in user_input_lower for phrase in ["topics", "what topics", "list topics", "what can you teach", "what do you know"]):
            response = self._list_topics()

        elif user_input_lower.startswith("teach me about ") or user_input_lower.startswith("learn about "):
            topic = user_input[15:] if user_input_lower.startswith("teach me about ") else user_input[12:]
            response = self._start_teaching(topic.strip())

        elif user_input_lower.startswith("explain ") or user_input_lower.startswith("what is "):
            query = user_input[8:] if user_input_lower.startswith("explain ") else user_input[8:]
            response = self._explain_concept(query.strip())

        elif user_input_lower.startswith("quiz me") or user_input_lower.startswith("test me"):
            if "on " in user_input_lower:
                topic = user_input.split("on ", 1)[1].strip()
                response = self._start_quiz(topic)
            else:
                response = self._start_quiz(self.current_topic)

        elif user_input_lower in ["next", "continue", "next concept"]:
            response = self._next_concept()

        elif user_input_lower in ["repeat", "again", "say that again"]:
            response = self._repeat_current()

        elif any(phrase in user_input_lower for phrase in ["example", "show example", "give example"]):
            response = self._provide_example()

        elif user_input_lower in ["stats", "statistics", "progress"]:
            response = self._show_stats()

        elif user_input_lower in ["bye", "exit", "quit", "goodbye"]:
            response = "Goodbye! Keep learning and growing! 🌟"

        else:
            # Try to answer as a question
            response = self._answer_question(user_input)

        # Store response in history
        self.conversation_history.append({
            "role": "bot",
            "message": response
        })

        return response

    def _help_message(self) -> str:
        """Return help message with available commands"""
        return """
📚 Available Commands:

Learning:
  - "topics" / "what topics" - List all available topics
  - "teach me about [topic]" - Start learning a topic
  - "explain [concept]" - Get explanation of a specific concept
  - "next" / "continue" - Move to next concept
  - "repeat" / "again" - Repeat current concept
  - "example" - Get an example for current concept

Testing:
  - "quiz me on [topic]" - Start a quiz on a topic
  - "test me" - Quiz on current topic

Information:
  - "stats" / "progress" - See learning statistics
  - "help" - Show this message
  - "bye" / "exit" - End session

You can also ask me questions about any topic in natural language!
"""

    def _list_topics(self) -> str:
        """List all available topics"""
        topics = self.content_manager.get_all_topics()

        if not topics:
            return "No topics available yet. Please upload some educational content first."

        response = "📚 Available Topics:\n\n"

        for topic_name in topics:
            topic_data = self.content_manager.get_topic(topic_name)
            response += f"• {topic_name}\n"
            response += f"  Level: {topic_data['difficulty_level'].title()}\n"
            response += f"  Concepts: {len(topic_data['concepts'])}\n"
            response += f"  {topic_data['description']}\n\n"

        response += 'Say "teach me about [topic name]" to start learning!'

        return response

    def _start_teaching(self, topic_name: str) -> str:
        """Start teaching a specific topic"""
        # Find matching topic (case-insensitive)
        all_topics = self.content_manager.get_all_topics()
        matching_topic = None

        for t in all_topics:
            if t.lower() == topic_name.lower():
                matching_topic = t
                break

        if not matching_topic:
            return f"I don't have information about '{topic_name}'. Try 'topics' to see what I can teach."

        topic_data = self.content_manager.get_topic(matching_topic)
        self.current_topic = matching_topic
        self.current_concept_index = 0

        if not topic_data['concepts']:
            return f"The topic '{matching_topic}' exists but has no content yet."

        # Start with first concept
        response = f"Great! Let's learn about {matching_topic}! 🎯\n\n"
        response += f"{topic_data['description']}\n\n"
        response += f"This is a {topic_data['difficulty_level']} level topic with {len(topic_data['concepts'])} concepts.\n\n"
        response += "Let's start with the first concept:\n\n"
        response += self._present_concept(topic_data['concepts'][0])
        response += '\n\nSay "next" when ready to continue, or ask me questions!'

        return response

    def _present_concept(self, concept: Dict) -> str:
        """Present a concept to the user"""
        response = f"📖 {concept['title']}\n\n"
        response += f"{concept['content']}\n"

        if concept['examples']:
            response += f"\n💡 Examples:\n"
            for i, example in enumerate(concept['examples'], 1):
                response += f"{i}. {example}\n"

        return response

    def _next_concept(self) -> str:
        """Move to the next concept in current topic"""
        if not self.current_topic:
            return "You're not currently learning a topic. Say 'teach me about [topic]' to start!"

        topic_data = self.content_manager.get_topic(self.current_topic)
        self.current_concept_index += 1

        if self.current_concept_index >= len(topic_data['concepts']):
            return f"""
🎉 Congratulations! You've completed all concepts in {self.current_topic}!

You've learned {len(topic_data['concepts'])} concepts. Great job!

Would you like to:
- "quiz me on {self.current_topic}" - Test your knowledge
- "topics" - Choose another topic to learn
"""

        concept = topic_data['concepts'][self.current_concept_index]
        response = f"Moving to concept {self.current_concept_index + 1} of {len(topic_data['concepts'])}:\n\n"
        response += self._present_concept(concept)
        response += '\n\nSay "next" to continue, or ask questions!'

        return response

    def _repeat_current(self) -> str:
        """Repeat the current concept"""
        if not self.current_topic:
            return "You're not currently learning a topic. Say 'teach me about [topic]' to start!"

        topic_data = self.content_manager.get_topic(self.current_topic)
        concept = topic_data['concepts'][self.current_concept_index]

        return f"Let me repeat:\n\n{self._present_concept(concept)}"

    def _explain_concept(self, query: str) -> str:
        """Explain a specific concept"""
        results = self.content_manager.search_concepts(query)

        if not results:
            return f"I couldn't find information about '{query}'. Try rephrasing or check available topics."

        # Return the most relevant result
        best_match = results[0]
        concept = best_match['concept']
        topic = best_match['topic']

        response = f"From the topic '{topic}':\n\n"
        response += self._present_concept(concept)

        return response

    def _provide_example(self) -> str:
        """Provide an example for the current concept"""
        if not self.current_topic:
            return "You're not currently learning a topic. Say 'teach me about [topic]' to start!"

        topic_data = self.content_manager.get_topic(self.current_topic)
        concept = topic_data['concepts'][self.current_concept_index]

        if not concept['examples']:
            return "This concept doesn't have any examples available."

        response = f"💡 Examples for '{concept['title']}':\n\n"
        for i, example in enumerate(concept['examples'], 1):
            response += f"{i}. {example}\n\n"

        return response

    def _answer_question(self, question: str) -> str:
        """Try to answer a general question"""
        # Search for relevant concepts
        results = self.content_manager.search_concepts(question)

        if not results:
            return """I'm not sure about that. Could you try:
- Being more specific
- Checking 'topics' to see what I know about
- Rephrasing your question
"""

        # Build answer from top results
        response = "Based on what I know:\n\n"

        for i, result in enumerate(results[:3], 1):  # Top 3 results
            concept = result['concept']
            topic = result['topic']

            response += f"{i}. From '{topic}' - {concept['title']}:\n"
            # First 200 characters of content
            content_preview = concept['content'][:200]
            if len(concept['content']) > 200:
                content_preview += "..."
            response += f"   {content_preview}\n\n"

        response += "Would you like me to explain any of these in more detail?"

        return response

    def _start_quiz(self, topic_name: Optional[str]) -> str:
        """Start a quiz on a topic"""
        if not topic_name:
            return "Please specify a topic: 'quiz me on [topic name]'"

        # Find matching topic
        all_topics = self.content_manager.get_all_topics()
        matching_topic = None

        for t in all_topics:
            if t.lower() == topic_name.lower():
                matching_topic = t
                break

        if not matching_topic:
            return f"I don't have a topic called '{topic_name}'. Try 'topics' to see available subjects."

        topic_data = self.content_manager.get_topic(matching_topic)

        # Collect all quiz questions
        all_questions = []
        for concept in topic_data['concepts']:
            all_questions.extend(concept.get('quiz_questions', []))

        if not all_questions:
            return f"No quiz questions available for '{matching_topic}' yet."

        # Select random question
        question = random.choice(all_questions)

        response = f"🎯 Quiz Time: {matching_topic}\n\n"
        response += f"Q: {question['question']}\n\n"

        if 'options' in question and question['options']:
            for i, option in enumerate(question['options'], 1):
                response += f"{i}. {option}\n"

        response += "\nWhat's your answer?"

        self.quiz_mode = True
        return response

    def _show_stats(self) -> str:
        """Show knowledge base statistics"""
        stats = self.content_manager.get_stats()

        response = "📊 Knowledge Base Statistics:\n\n"
        response += f"Total Topics: {stats['total_topics']}\n"
        response += f"Total Concepts: {stats['total_concepts']}\n"
        response += f"Last Updated: {stats['last_updated']}\n\n"

        if stats['topics']:
            response += "Topics breakdown:\n"
            for topic in stats['topics']:
                response += f"  • {topic['name']} ({topic['difficulty']}): {topic['concepts_count']} concepts\n"

        return response

    def get_conversation_history(self) -> List[Dict]:
        """Return conversation history"""
        return self.conversation_history
