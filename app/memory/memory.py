from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage
from typing import List

class SimpleMemory(BaseChatMessageHistory):
    """Simple in-memory chat history"""
    def __init__(self):
        self.messages: List[BaseMessage] = []
    
    def add_message(self, message: BaseMessage) -> None:
        self.messages.append(message)
    
    def clear(self) -> None:
        self.messages = []

def get_memory():
    """
    Get conversation memory for the agent
    Using simple in-memory message history
    """
    try:
        return SimpleMemory()
    except Exception as e:
        print(f"Warning: Memory initialization failed. Using basic buffer. Error: {e}")
        return SimpleMemory()
