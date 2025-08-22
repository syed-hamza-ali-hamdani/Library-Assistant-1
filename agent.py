"""
Main agent logic for the Library Assistant
"""

import logging
import google.generativeai as genai
from typing import Dict, Any
from config import Config
from models import UserContext
from tools import library_tools, search_book, check_availability, search_books_by_query
from guardrails import GUARDRAILS

# Configure logging
logger = logging.getLogger("LibraryAssistant")

def format_search_result(result: Dict[str, Any]) -> str:
    """Format the search result for user display"""
    if not result["exists"]:
        return f"I couldn't find '{result['title']}' in our catalog. Please check the title or try a different book."
    
    details = []
    if "author" in result:
        details.append(f"Author: {result['author']}")
    if "genre" in result:
        details.append(f"Genre: {result['genre']}")
    if "available_copies" in result:
        status = "Available" if result['available_copies'] > 0 else "Checked out"
        details.append(f"Status: {status} ({result['available_copies']} copies)")
    
    return f"Found '{result['title']}': {', '.join(details)}"

def format_availability_result(result: Dict[str, Any]) -> str:
    """Format the availability result for user display"""
    if not result["allowed"]:
        return result["message"]
    
    if result["available_copies"] > 0:
        return f"'{result['title']}' is available. We have {result['available_copies']} copy/copies."
    else:
        return f"Sorry, '{result['title']}' is currently checked out. Please try again later."

def format_search_query_result(result: Dict[str, Any]) -> str:
    """Format the search query result for user display"""
    if result["count"] == 0:
        return f"No books found for your search. Please try different keywords."
    
    books_list = []
    for book in result["results"]:
        status = "Available" if book["available_copies"] > 0 else "Checked out"
        books_list.append(f"- {book['title']} by {book['author']} ({book['genre']}, {status})")
    
    return f"I found {result['count']} book(s):\n" + "\n".join(books_list)

def library_agent(ctx: UserContext, query: str) -> str:
    """Main agent logic using Gemini with tool calling"""
    # Check guardrails first
    guardrail_result = GUARDRAILS.check_query(query)
    if guardrail_result:
        logger.warning(f"Guardrail triggered: {guardrail_result} for query: {query}")
        return "I'm sorry, I can only assist with library-related queries like book searches, availability checks, and reading recommendations."
    
    try:
        # Initialize the model with tools
        model = genai.GenerativeModel(
            Config.MODEL_NAME,
            tools=[library_tools],
            generation_config={"temperature": 0.2}
        )
        
        # Create a chat session
        chat = model.start_chat()
        
        # Prepare the context message
        context_message = f"User: {ctx.name}"
        if ctx.member_id:
            context_message += f" (Member ID: {ctx.member_id})"
        
        # Send the query to Gemini
        response = chat.send_message(
            f"{context_message}\nQuery: {query}",
            tool_config={"function_calling_config": "ANY"}
        )
        
        # Check if the response contains a function call
        if response.candidates and response.candidates[0].content.parts:
            part = response.candidates[0].content.parts[0]
            
            if hasattr(part, 'function_call') and part.function_call:
                function_call = part.function_call
                logger.info(f"Function call detected: {function_call.name}")
                
                # Handle the function call
                if function_call.name == "search_book":
                    result = search_book(**function_call.args)
                    return format_search_result(result)
                
                elif function_call.name == "check_availability":
                    result = check_availability(ctx, **function_call.args)
                    return format_availability_result(result)
                
                elif function_call.name == "search_books_by_query":
                    result = search_books_by_query(**function_call.args)
                    return format_search_query_result(result)
        
        # If no function call, return the text response
        return response.text
        
    except Exception as e:
        logger.error(f"Error in library_agent: {str(e)}")
        return "I'm sorry, I'm experiencing technical difficulties. Please try again later."