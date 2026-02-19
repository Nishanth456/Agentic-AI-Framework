#!/usr/bin/env python
"""
Test script to verify the agentic AI framework is properly configured
Run this before the hackathon to ensure everything works!
"""

import sys
import importlib
from pathlib import Path

def test_imports():
    """Test all required imports"""
    print("🔍 Testing imports...")
    required_modules = [
        "langchain",
        "langchain_openai",
        "langchain_community",
        "chromadb",
        "pdfminer",
        "dotenv"
    ]
    
    failed = []
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            failed.append(module)
    
    if failed:
        print(f"\n⚠️  Missing modules: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    return True

def test_config():
    """Test configuration loading"""
    print("\n🔍 Testing configuration...")
    try:
        from app.config import BASE_URL, LLM_MODEL, API_KEY, CHROMA_DIR
        print(f"  ✅ BASE_URL: {BASE_URL}")
        print(f"  ✅ LLM_MODEL: {LLM_MODEL}")
        print(f"  ✅ CHROMA_DIR: {CHROMA_DIR}")
        if not API_KEY or API_KEY == "your_api_key_here":
            print(f"  ⚠️  API_KEY not set in .env")
            return False
        print(f"  ✅ API_KEY: {'*' * 10}...{API_KEY[-10:]}")
        return True
    except Exception as e:
        print(f"  ❌ Configuration error: {e}")
        return False

def test_agent_creation():
    """Test agent initialization"""
    print("\n🔍 Testing agent creation...")
    try:
        from app.agents.main_agent import create_agent
        print("  ✅ Importing agent...")
        agent = create_agent()
        # Check for invoke method (AgentExecutor)
        if not hasattr(agent, "invoke"):
            print("  ❌ Agent does not have 'invoke' method (expected AgentExecutor)")
            return False
        print("  ✅ Agent created successfully (AgentExecutor)")
        return True
    except Exception as e:
        print(f"  ❌ Agent creation failed: {e}")
        return False

def test_tools():
    """Test individual tools"""
    print("\n🔍 Testing tools...")
    try:
        from app.tools.tavily_tool import get_tavily_tool
        from app.tools.math_tool import calculator_tool
        from app.tools.rag_pdf_tool import get_rag_tool
        
        print("  ✅ Tavily tool")
        print("  ✅ Math calculator tool")
        print("  ✅ RAG PDF tool")
        return True
    except Exception as e:
        print(f"  ❌ Tools error: {e}")
        return False

def test_memory():
    """Test memory module"""
    print("\n🔍 Testing memory...")
    try:
        from app.memory.memory import get_memory
        memory = get_memory()
        # Check for add_message and clear methods
        if not (hasattr(memory, "add_message") and hasattr(memory, "clear")):
            print("  ❌ Memory object missing required methods")
            return False
        print("  ✅ Memory initialized")
        return True
    except Exception as e:
        print(f"  ❌ Memory error: {e}")
        return False

def test_prompts():
    """Test prompts"""
    print("\n🔍 Testing prompts...")
    try:
        from app.prompts.agent_prompt import get_agent_prompt
        prompt = get_agent_prompt()
        # Check for from_messages method (ChatPromptTemplate)
        if not hasattr(prompt, "format_messages"):
            print("  ❌ Prompt object missing 'format_messages' method (expected ChatPromptTemplate)")
            return False
        print("  ✅ Agent prompt loaded")
        return True
    except Exception as e:
        print(f"  ❌ Prompts error: {e}")
        return False

def test_env_file():
    """Test .env file exists"""
    print("\n🔍 Testing .env file...")
    env_path = Path(".env")
    if env_path.exists():
        print("  ✅ .env file found")
        return True
    else:
        print("  ⚠️  .env file not found")
        print("  Run: copy .env.example .env")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("Agentic AI Framework - Pre-Hackathon Test")
    print("=" * 50)
    
    tests = [
        ("Environment File", test_env_file),
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Tools", test_tools),
        ("Memory", test_memory),
        ("Prompts", test_prompts),
        ("Agent Creation", test_agent_creation),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"  ❌ Unexpected error: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nResult: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Framework is ready for the hackathon!")
        print("Run: python app/main.py")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix above issues.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
