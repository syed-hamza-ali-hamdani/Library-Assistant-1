"""
Library catalog management
"""

from typing import Dict, Any, List, Optional
from config import Config

class LibraryCatalog:
    """Manages the in-memory book database with additional features"""

    def __init__(self):
        self.books = {
            "Dune": {"copies": 3, "author": "Frank Herbert", "genre": "Science Fiction"},
            "The Hobbit": {"copies": 0, "author": "J.R.R. Tolkien", "genre": "Fantasy"},
            "The Pragmatic Programmer": {"copies": 5, "author": "Andrew Hunt, David Thomas", "genre": "Technology"},
            "Clean Code": {"copies": 2, "author": "Robert C. Martin", "genre": "Technology"},
            "The Lord of the Rings": {"copies": 1, "author": "J.R.R. Tolkien", "genre": "Fantasy"},
        }
        self.valid_members = {
            "M-1001": {"name": "John Doe", "status": "active"},
            "M-2002": {"name": "Jane Smith", "status": "active"},
            Config.TEST_MEMBER_ID: {"name": "Test User", "status": "test"},
        }

    def is_book_available(self, title: str) -> bool:
        """Check if a book exists in the catalog"""
        return title in self.books

    def get_book_details(self, title: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a book"""
        if title not in self.books:
            return None
        return self.books[title]

    def search_books(self, query: str) -> List[Dict[str, Any]]:
        """Search for books by title, author, or genre"""
        results = []
        query = query.lower()
        
        for title, details in self.books.items():
            if (query in title.lower() or 
                query in details["author"].lower() or 
                query in details["genre"].lower()):
                results.append({
                    "title": title,
                    "author": details["author"],
                    "genre": details["genre"],
                    "available_copies": details["copies"]
                })
        
        return results

    def is_valid_member(self, member_id: str) -> bool:
        """Check if a member ID is valid"""
        return member_id in self.valid_members

    def get_member_status(self, member_id: str) -> Optional[str]:
        """Get member status"""
        if member_id in self.valid_members:
            return self.valid_members[member_id]["status"]
        return None

# Global catalog instance
CATALOG = LibraryCatalog()