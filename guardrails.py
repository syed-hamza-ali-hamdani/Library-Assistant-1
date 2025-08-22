"""
Guardrail system for filtering inappropriate queries
"""

from typing import Optional

class GuardrailSystem:
    """System to filter out inappropriate or non-library queries"""
    
    def __init__(self):
        self.blocked_topics = [
            "movie", "film", "cinema", "entertainment",
            "music", "song", "artist",
            "sport", "game", "gaming",
            "politics", "religion", "personal"
        ]
        
        self.blocked_phrases = [
            "favorite", "best", "worst", "opinion",
            "what do you think", "how do you feel"
        ]
    
    def check_query(self, query: str) -> Optional[str]:
        """Check if a query should be blocked with a reason"""
        query_lower = query.lower()
        
        # Check for explicitly blocked topics
        for topic in self.blocked_topics:
            if topic in query_lower and not any(lib_term in query_lower for lib_term in ["book", "library", "read"]):
                return f"Query blocked: Topic '{topic}' is not library-related"
        
        # Check for blocked phrases that aren't related to library context
        for phrase in self.blocked_phrases:
            if phrase in query_lower and not any(lib_term in query_lower for lib_term in ["book", "library", "read", "copy", "available"]):
                return f"Query blocked: Phrase '{phrase}' is not appropriate for a library assistant"
        
        # Additional context-based checks
        library_keywords = ["book", "library", "read", "author", "genre", "copy", "available", "borrow", "lend"]
        if not any(keyword in query_lower for keyword in library_keywords):
            # Allow short questions that might be about the library
            if len(query.split()) > 8:  # Longer queries without library keywords
                return "Query blocked: Does not appear to be library-related"
        
        return None

# Initialize guardrail system
GUARDRAILS = GuardrailSystem()