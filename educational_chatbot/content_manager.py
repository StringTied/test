"""
Content Manager for Educational Chatbot
Handles uploading, storing, and retrieving educational content
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import hashlib


class ContentManager:
    """Manages educational content storage and retrieval"""

    def __init__(self, storage_path: str = "knowledge_base"):
        """
        Initialize the content manager

        Args:
            storage_path: Directory path for storing knowledge base files
        """
        self.storage_path = storage_path
        self.knowledge_base_file = os.path.join(storage_path, "knowledge_base.json")
        self.metadata_file = os.path.join(storage_path, "metadata.json")

        # Create storage directory if it doesn't exist
        os.makedirs(storage_path, exist_ok=True)

        # Initialize or load knowledge base
        self.knowledge_base = self._load_knowledge_base()
        self.metadata = self._load_metadata()

    def _load_knowledge_base(self) -> Dict:
        """Load existing knowledge base or create new one"""
        if os.path.exists(self.knowledge_base_file):
            with open(self.knowledge_base_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"topics": {}}

    def _load_metadata(self) -> Dict:
        """Load metadata or create new"""
        if os.path.exists(self.metadata_file):
            with open(self.metadata_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"last_updated": None, "total_topics": 0, "total_concepts": 0}

    def _save_knowledge_base(self):
        """Save knowledge base to file"""
        with open(self.knowledge_base_file, 'w', encoding='utf-8') as f:
            json.dump(self.knowledge_base, f, indent=2, ensure_ascii=False)

    def _save_metadata(self):
        """Save metadata to file"""
        with open(self.metadata_file, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f, indent=2)

    def add_topic(self, topic_name: str, description: str, difficulty_level: str = "beginner") -> bool:
        """
        Add a new topic to the knowledge base

        Args:
            topic_name: Name of the topic
            description: Brief description of the topic
            difficulty_level: beginner, intermediate, or advanced

        Returns:
            True if successful, False otherwise
        """
        if topic_name in self.knowledge_base["topics"]:
            print(f"Topic '{topic_name}' already exists. Use update_topic to modify.")
            return False

        self.knowledge_base["topics"][topic_name] = {
            "description": description,
            "difficulty_level": difficulty_level,
            "concepts": [],
            "prerequisites": [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }

        self._update_metadata()
        self._save_knowledge_base()
        self._save_metadata()

        print(f"Topic '{topic_name}' added successfully!")
        return True

    def add_concept(self, topic_name: str, concept_title: str, content: str,
                   examples: Optional[List[str]] = None,
                   quiz_questions: Optional[List[Dict]] = None) -> bool:
        """
        Add a concept to an existing topic

        Args:
            topic_name: Name of the topic to add concept to
            concept_title: Title of the concept
            content: Detailed explanation of the concept
            examples: List of example explanations
            quiz_questions: List of quiz questions with format:
                [{"question": "...", "answer": "...", "options": [...]}]

        Returns:
            True if successful, False otherwise
        """
        if topic_name not in self.knowledge_base["topics"]:
            print(f"Topic '{topic_name}' does not exist. Create it first.")
            return False

        concept_id = self._generate_concept_id(topic_name, concept_title)

        concept = {
            "id": concept_id,
            "title": concept_title,
            "content": content,
            "examples": examples or [],
            "quiz_questions": quiz_questions or [],
            "created_at": datetime.now().isoformat()
        }

        self.knowledge_base["topics"][topic_name]["concepts"].append(concept)
        self.knowledge_base["topics"][topic_name]["updated_at"] = datetime.now().isoformat()

        self._update_metadata()
        self._save_knowledge_base()
        self._save_metadata()

        print(f"Concept '{concept_title}' added to topic '{topic_name}'!")
        return True

    def upload_from_file(self, file_path: str, topic_name: str) -> bool:
        """
        Upload content from a text file

        Args:
            file_path: Path to the text file
            topic_name: Name of the topic this content belongs to

        Returns:
            True if successful, False otherwise
        """
        if not os.path.exists(file_path):
            print(f"File '{file_path}' not found.")
            return False

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Parse the content (expecting simple format with sections)
        sections = self._parse_content(content)

        for section in sections:
            self.add_concept(
                topic_name=topic_name,
                concept_title=section["title"],
                content=section["content"],
                examples=section.get("examples", [])
            )

        return True

    def _parse_content(self, content: str) -> List[Dict]:
        """Parse text content into structured sections"""
        sections = []
        current_section = None

        lines = content.split('\n')

        for line in lines:
            line = line.strip()

            # Check for section headers (lines starting with ##)
            if line.startswith('##'):
                if current_section:
                    sections.append(current_section)

                current_section = {
                    "title": line.lstrip('#').strip(),
                    "content": "",
                    "examples": []
                }
            elif line.startswith('Example:') or line.startswith('EXAMPLE:'):
                if current_section:
                    example_text = line.split(':', 1)[1].strip()
                    current_section["examples"].append(example_text)
            elif current_section is not None:
                if line:  # Skip empty lines
                    current_section["content"] += line + " "

        if current_section:
            sections.append(current_section)

        return sections

    def get_topic(self, topic_name: str) -> Optional[Dict]:
        """Retrieve a specific topic"""
        return self.knowledge_base["topics"].get(topic_name)

    def get_all_topics(self) -> List[str]:
        """Get list of all topic names"""
        return list(self.knowledge_base["topics"].keys())

    def search_concepts(self, query: str) -> List[Dict]:
        """
        Search for concepts matching a query

        Args:
            query: Search query string

        Returns:
            List of matching concepts with topic information
        """
        results = []
        query_lower = query.lower()

        for topic_name, topic_data in self.knowledge_base["topics"].items():
            for concept in topic_data["concepts"]:
                # Simple keyword matching
                if (query_lower in concept["title"].lower() or
                    query_lower in concept["content"].lower()):

                    results.append({
                        "topic": topic_name,
                        "concept": concept,
                        "relevance": self._calculate_relevance(query_lower, concept)
                    })

        # Sort by relevance
        results.sort(key=lambda x: x["relevance"], reverse=True)
        return results

    def _calculate_relevance(self, query: str, concept: Dict) -> float:
        """Calculate relevance score for a concept"""
        score = 0.0

        # Title match is more important
        if query in concept["title"].lower():
            score += 10.0

        # Content match
        content_lower = concept["content"].lower()
        score += content_lower.count(query) * 2.0

        return score

    def _generate_concept_id(self, topic_name: str, concept_title: str) -> str:
        """Generate unique ID for a concept"""
        unique_string = f"{topic_name}_{concept_title}_{datetime.now().isoformat()}"
        return hashlib.md5(unique_string.encode()).hexdigest()[:12]

    def _update_metadata(self):
        """Update metadata statistics"""
        total_topics = len(self.knowledge_base["topics"])
        total_concepts = sum(
            len(topic["concepts"])
            for topic in self.knowledge_base["topics"].values()
        )

        self.metadata.update({
            "last_updated": datetime.now().isoformat(),
            "total_topics": total_topics,
            "total_concepts": total_concepts
        })

    def get_stats(self) -> Dict:
        """Get statistics about the knowledge base"""
        return {
            "total_topics": self.metadata["total_topics"],
            "total_concepts": self.metadata["total_concepts"],
            "last_updated": self.metadata["last_updated"],
            "topics": [
                {
                    "name": name,
                    "difficulty": data["difficulty_level"],
                    "concepts_count": len(data["concepts"])
                }
                for name, data in self.knowledge_base["topics"].items()
            ]
        }

    def export_topic(self, topic_name: str, output_file: str) -> bool:
        """Export a topic to a JSON file"""
        topic = self.get_topic(topic_name)
        if not topic:
            print(f"Topic '{topic_name}' not found.")
            return False

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump({topic_name: topic}, f, indent=2, ensure_ascii=False)

        print(f"Topic '{topic_name}' exported to {output_file}")
        return True
