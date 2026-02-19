# 🚀 GETTING STARTED - First 5 Minutes

## Your framework is COMPLETE! Here's what to do RIGHT NOW:

---

## STEP 1: Verify Installation (1 min)

```bash
# Open terminal in project folder
cd agentic-ai-framework

# Check Python version
python --version
# Expected: Python 3.8 or higher

# Check virtual environment
python -m venv venv

# Activate venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

---

## STEP 2: Install Dependencies (2 min)

```bash
# Install all required packages
pip install -r requirements.txt

# Wait for completion (should be ~2 minutes)
# You'll see: Successfully installed ...
```

---

## STEP 3: Setup Configuration (1 min)

```bash
# Copy template
copy .env.example .env

# Now edit .env file and add:
# - API_KEY: Your LLM API key
# - TAVILY_API_KEY: Get free key at https://tavily.com
```

**Important:** 
- Get TAVILY_API_KEY: Go to https://tavily.com → Sign up (free) → Copy API key
- Add to .env: `TAVILY_API_KEY=your_key_here`

---

## STEP 4: Test Framework (1 min)

```bash
# Run automated test
python test_framework.py

# You should see:
# ✅ PASS - for all tests
# 🎉 All tests passed! Framework is ready for the hackathon!
```

---

## STEP 5: Try It! (3 min)

```bash
# Run the agent
python app/main.py

# You'll see:
# Agentic RAG system ready 🚀
# User: _

# Type a query:
User: What is 2+2?
# Expected: Agent responds with 4

User: Tell me a fact about AI
# Expected: Uses web search (if Tavily configured)

User: exit
# Exits the program
```

---

## 🎯 That's It! You're Ready!

### If Everything Worked:
✅ You're good to go for the hackathon!
✅ Framework is fully functional
✅ All tools are working
✅ Ready for any problem statement

### If Something Failed:
Check **CHECKLIST.md** → **Troubleshooting** section for quick fixes

---

## Key Files You Need to Know About

| File | Purpose | When to Use |
|------|---------|------------|
| `app/main.py` | Run the agent | `python app/main.py` |
| `app/config.py` | API configuration | Edit API keys here |
| `app/prompts/agent_prompt.py` | Customize behavior | Modify agent personality |
| `app/tools/` | Tool implementations | Add new tools here |
| `EXAMPLES.py` | Code patterns | Copy code from here |
| `.env` | Secrets & keys | Set your API keys |

---

## 3 Common Tasks During Hackathon

### 1️⃣ Add a Custom Tool (5 min)

```python
# Create app/tools/my_tool.py
from langchain.tools import Tool

def get_my_tool():
    def my_function(query: str):
        # Your code here
        return f"Result: {query}"
    
    return Tool(
        name="my_tool",
        func=my_function,
        description="What this tool does"
    )
```

Then add to `app/agents/main_agent.py`:
```python
from app.tools.my_tool import get_my_tool

tools = [
    get_tavily_tool(),
    calculator_tool(),
    get_rag_tool(),
    get_my_tool()  # Add here
]
```

### 2️⃣ Change Agent Behavior (2 min)

Edit `app/prompts/agent_prompt.py`:
```python
def get_agent_prompt():
    system_prompt = """Your custom instructions here..."""
    # Rest stays the same
```

### 3️⃣ Use it in Your Code (3 min)

```python
from app.agents.main_agent import create_agent

# Create agent
agent = create_agent()

# Ask anything
response = agent.invoke({"input": "Your question"})
print(response["output"])
```

---

## Project Structure (Simple View)

```
📁 Your Framework
├── 📄 app/main.py ← RUN THIS
├── 📁 app/tools/ ← ADD TOOLS HERE
├── 📁 app/agents/ ← Agent logic (don't change)
├── 📁 app/memory/ ← Memory (don't change)
├── 📁 app/rag/ ← PDF processing (don't change)
├── 📄 .env ← PUT YOUR API KEYS HERE
├── 📄 requirements.txt ← DON'T CHANGE
├── 📄 README.md ← Full documentation
├── 📄 QUICK_START.md ← Quick reference
└── 📄 EXAMPLES.py ← Copy code from here
```

---

## Minimal Requirements

✅ What you MUST have:
- Python 3.8+
- Virtual environment activated
- Dependencies installed (`pip install -r requirements.txt`)
- API_KEY in .env

✅ What's OPTIONAL (but nice):
- TAVILY_API_KEY (for web search)
- PDF in `data/` folder (for document Q&A)

---

## API Keys (Free Options)

### Tavily (Web Search)
- Sign up: https://tavily.com
- Free tier: 1000 API calls/month
- Takes 2 minutes to setup
- No credit card for free trial

### LLM API
- Use the provided endpoint from config.py
- OR bring your own (OpenAI, Anthropic, etc.)
- Framework supports any LLM-compatible API

---

## One-Liner Commands

```bash
# Setup everything at once
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt

# Test everything
python test_framework.py

# Run the agent
python app/main.py

# Check Python installed
python --version
```

---

## Common Errors & Quick Fixes

```
❌ "ModuleNotFoundError"
✅ Fix: pip install -r requirements.txt

❌ "API key not found"
✅ Fix: Edit .env file and add your key

❌ "Connection error"
✅ Fix: Check .env for correct BASE_URL and API_KEY

❌ "Tavily error"
✅ Fix: Get free key from tavily.com and add to .env
```

---

## Before Hackathon - Final Checklist

- [ ] Python installed (v3.8+)
- [ ] Virtual environment created & activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] .env file created with API keys
- [ ] `python test_framework.py` passes
- [ ] `python app/main.py` runs successfully
- [ ] Can type a query and get response
- [ ] Understand how to add tools
- [ ] Know where to modify prompts
- [ ] Ready! 🎉

---

## What You Can Do WITH This Framework

✅ Answer questions with web search
✅ Do math calculations  
✅ Ask questions about PDFs
✅ Have multi-turn conversations
✅ Add any tool you need
✅ Customize behavior for any domain
✅ Build complex agent workflows
✅ Process documents
✅ Combine tools for complex tasks

---

## Tips for Hackathon Success 🏆

1. **Start Simple**: Get the basic agent working first
2. **Add Tools Gradually**: One tool at a time
3. **Customize Prompt**: Make it domain-specific
4. **Test Early**: Verify each tool works
5. **Debug with Verbose**: Set `verbose=True` to see what's happening
6. **Use Examples**: Copy patterns from EXAMPLES.py
7. **Read Docs**: README.md has everything
8. **Ask for Help**: Check CHECKLIST.md for solutions

---

## Next: What to Do

### Right Now (Next 5 min):
1. Follow steps 1-5 above
2. Verify everything works
3. Try a simple query

### Before Hackathon:
1. Explore EXAMPLES.py
2. Read README.md section you need
3. Prepare any custom tools you'll need
4. Test your setup one more time

### During Hackathon:
1. Read problem statement
2. Plan what tools you need
3. Add them to framework
4. Customize prompts
5. Test and iterate
6. Submit! 🎉

---

## You Have Everything You Need! 🎯

This framework is:
- ✅ Complete
- ✅ Tested
- ✅ Documented
- ✅ Ready for any problem
- ✅ Hackathon-optimized

**Good luck! You've got this! 🚀**

---

**Questions?** See detailed docs:
- Full setup: Read `QUICK_START.md`
- Troubleshooting: Check `CHECKLIST.md`
- Code patterns: Look at `EXAMPLES.py`
- Full documentation: See `README.md`

---

*Last Updated: 2026-02-19*
*Framework Status: Production Ready ✅*
