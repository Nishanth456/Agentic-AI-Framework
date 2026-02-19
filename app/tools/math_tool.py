from langchain_core.tools.simple import Tool
import re

def calculator_tool():
    """
    Get calculator tool for mathematical operations
    """
    def math_wrapper(query: str) -> str:
        """Perform mathematical calculations and solve equations"""
        try:
            # Remove common text and extract just the math expression
            query = query.replace("What is ", "").replace("Calculate ", "").strip()
            
            # Safe evaluation - only allow numbers and basic operators
            if not re.match(r'^[\d\s\+\-\*/()\.]+$', query):
                return "Invalid mathematical expression. Only numbers and +, -, *, / are allowed."
            
            result = eval(query)
            return str(result)
        except Exception as e:
            return f"Calculation error: {str(e)}. Please provide a valid mathematical expression (e.g., '2+2' or '10*5')."
    
    return Tool(
        name="calculator",
        func=math_wrapper,
        description="Perform mathematical calculations and solve equations"
    )
