"""
Main entry point for the Library Assistant
"""

import logging
from models import UserContext
from agent import library_agent
from config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("LibraryAssistant")

def run_demo():
    """Run a demonstration of the library assistant"""
    print("=== Professional Library Assistant Demo ===\n")
    
    # Test cases
    test_cases = [
        # (context, query, description)
        (UserContext(name="Ali", member_id=None), 
         "Do you have 'Dune' in the library?", 
         "Non-member book search"),
        
        (UserContext(name="Ali", member_id=None), 
         "What's your favorite movie?", 
         "Non-library query (should be blocked)"),
        
        (UserContext(name="Sara", member_id="M-1001"), 
         "How many copies of 'The Pragmatic Programmer' are available?", 
         "Member availability check"),
        
        (UserContext(name="John", member_id="M-1001"), 
         "Find books by Tolkien", 
         "Author search"),
        
        (UserContext(name="Jane", member_id=None), 
         "What technology books do you have?", 
         "Genre search"),
        
        (UserContext(name="Test", member_id=Config.TEST_MEMBER_ID), 
         "Check availability for 'The Hobbit'", 
         "Test member availability check"),
    ]
    
    for i, (ctx, query, description) in enumerate(test_cases, 1):
        print(f"Test Case {i}: {description}")
        print(f"User: {query}")
        response = library_agent(ctx, query)
        print(f"Assistant: {response}\n")

if __name__ == "__main__":
    run_demo()