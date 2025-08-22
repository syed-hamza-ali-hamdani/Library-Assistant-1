"""
Function tools for Gemini API integration
"""

import google.generativeai as genai
from google.generativeai.types import FunctionDeclaration, Tool
from catalog import CATALOG
from models import UserContext
from typing import Dict, Any

def search_book(title: str) -> Dict[str, Any]:
    """Search the catalog by exact title and provide a clear status."""
    if not isinstance(title, str) or not title.strip():
        return {"exists": False, "message": "Invalid title provided.", "title": title}
    
    exists = CATALOG.is_book_available(title)
    details = CATALOG.get_book_details(title) if exists else None
    
    result = {
        "exists": exists,
        "title": title,
        "message": "Book found." if exists else "Book not found.",
    }
    
    if exists and details:
        result.update({
            "author": details["author"],
            "genre": details["genre"],
            "available_copies": details["copies"]
        })
    
    return result

def check_availability(ctx: UserContext, title: str) -> Dict[str, Any]:
    """Return available copies (only for registered members)."""
    if not isinstance(title, str) or not title.strip():
        return {
            "allowed": False,
            "message": "Invalid title.",
            "available_copies": None,
            "title": title,
        }

    member_id = ctx.member_id
    if not member_id or not CATALOG.is_valid_member(member_id):
        return {
            "allowed": False,
            "message": "Availability lookup is only for registered members. Please provide a valid member ID.",
            "available_copies": None,
            "title": title,
        }

    copies = CATALOG.get_book_details(title)
    if copies is None:
        return {
            "allowed": True,
            "message": "Book not found.",
            "available_copies": 0,
            "title": title,
        }

    return {
        "allowed": True,
        "message": "OK",
        "available_copies": copies["copies"],
        "title": title,
    }

def search_books_by_query(query: str) -> Dict[str, Any]:
    """Search for books by title, author, or genre."""
    if not isinstance(query, str) or not query.strip():
        return {"results": [], "message": "Invalid search query."}
    
    results = CATALOG.search_books(query)
    return {
        "results": results,
        "count": len(results),
        "message": f"Found {len(results)} results for '{query}'"
    }

# Tool declarations
search_book_tool = FunctionDeclaration(
    name='search_book',
    description='Search the library catalog for a specific book by exact title match.',
    parameters={
        "type": "object",
        "properties": {
            "title": {"type": "string", "description": "The exact title of the book to search for"}
        },
        "required": ["title"]
    }
)

check_availability_tool = FunctionDeclaration(
    name='check_availability',
    description='Check the number of available copies for a book. Requires user to be a registered member.',
    parameters={
        "type": "object",
        "properties": {
            "title": {"type": "string", "description": "The exact title of the book to check availability for"}
        },
        "required": ["title"]
    }
)

search_books_query_tool = FunctionDeclaration(
    name='search_books_by_query',
    description='Search for books by title, author, or genre using a search query.',
    parameters={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Search query to find books by title, author, or genre"}
        },
        "required": ["query"]
    }
)

# Create a tool that contains all function declarations
library_tools = Tool(
    function_declarations=[
        search_book_tool,
        check_availability_tool,
        search_books_query_tool
    ]
)