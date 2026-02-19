# QUICK START GUIDE - Agentic AI Framework 🚀

## What You Have ✅

A complete, production-ready agentic AI framework with:
- ✅ LangChain agent with tool calling
- ✅ Web search (Tavily integration)
- ✅ PDF RAG (question answering on PDFs)
- ✅ Math calculator
- ✅ Conversation memory
- ✅ Modular, extensible architecture
- ✅ Works with any LLM (tested with custom APIs)

## Pre-Hackathon Checklist 📋

### 1. **Verify Setup**
```bash
# Navigate to project
cd agentic-ai-framework

# Check Python version (3.8+)
python --version

# Verify virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # macOS/Linux
```

### 2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 3. **Setup Environment**
```bash
# Copy example to .env
copy .env.example .env

# Edit .env with your API keys:
# - API_KEY: Your LLM endpoint key
# - TAVILY_API_KEY: Get from https://tavily.com (free trial available)
```

### 4. **Test the Framework**
```bash
# Run the agent
python app/main.py

# Try these commands:
# User: Who won the latest soccer match?
# User: What is 15 * 8?
# User: exit
```

## Framework Structure 📂

```
app/
├── agents/       → Agent initialization & tool setup
├── tools/        → tavily_search, calculator, pdf_rag
├── memory/       → Conversation context management
├── prompts/      → System prompt for agent behavior
├── rag/          → PDF processing & vector DB
├── config.py     → API configuration
└── main.py       → CLI entry point
```

## How to Use During Hackathon 🎯

### Scenario 1: Text QA with Web Search
```python
from app.agents.main_agent import create_agent

agent = create_agent()
response = agent.invoke({"input": "Latest news about AI?"})
print(response["output"])
```

### Scenario 2: PDF Analysis
1. Place your PDF in `data/` folder
2. Update `PDF_PATH` in `app/tools/rag_pdf_tool.py`
3. Ask questions about the PDF

### Scenario 3: Math/Calculations
Agent automatically uses calculator for math queries

### Scenario 4: Custom Domain
1. Create new tool in `app/tools/your_tool.py`
2. Add to `app/agents/main_agent.py` tools list
3. Update prompt in `app/prompts/agent_prompt.py` if needed

## Quick Tool Addition 🔧

```python
# 1. Create app/tools/your_tool.py
from langchain.tools import Tool

def get_your_tool():
    def your_function(query: str):
        # Your logic here
        return f"Result: {query}"
    
    return Tool(
        name="your_tool",
        func=your_function,
        description="What your tool does"
    )

# 2. Add to app/agents/main_agent.py
from app.tools.your_tool import get_your_tool

tools = [
    get_tavily_tool(),
    calculator_tool(),
    get_rag_tool(),
    get_your_tool()  # Add here
]
```

## Available APIs/Keys Needed 🔑

1. **Tavily Search** (Free tier available)
   - Sign up: https://tavily.com
   - Get API key
   - Add to .env as `TAVILY_API_KEY`

2. **LLM API** (if using custom endpoint)
   - Use provided BASE_URL in config.py
   - Add API_KEY to .env

## Pro Tips ⚡

- **Test locally first**: Run `python app/main.py` to verify everything works
- **Customize prompt**: Modify `app/prompts/agent_prompt.py` for domain specialization
- **Add tools dynamically**: Tools can be added without modifying core agent logic
- **Use memory**: Agent maintains conversation context across 5 exchanges
- **Debug mode**: Set `verbose=True` in agent to see tool calls

## Common Issues & Fixes 🔧

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError` | `pip install -r requirements.txt` (ensure venv activated) |
| Tavily API error | Check `TAVILY_API_KEY` in .env |
| PDF not found | Verify file path in `app/tools/rag_pdf_tool.py` |
| LLM connection error | Check `BASE_URL` and `API_KEY` in config.py |
| Memory issues | Ensure `langchain.memory` is imported |

## Deployment Notes 🌐

For deploying/sharing:
1. Never commit `.env` file
2. Use `.env.example` as template for others
3. All dependencies in `requirements.txt`
4. Framework runs on CPU (no GPU needed)
5. Minimal dependencies for fast setup

## Framework Capabilities 🎓

✅ **Supports:**
- Multi-tool coordination
- Streaming responses
- Error handling & fallbacks
- Async operations (can add later)
- Custom LLMs
- Multi-modal inputs (extensible)
- Agent reasoning & planning

❌ **Does NOT require:**
- GPU
- Special hardware
- Complex setup
- External databases (uses Chroma locally)

## Emergency Fallback 🆘

If everything fails, minimal working version:
```python
from app.config import BASE_URL, LLM_MODEL, API_KEY, HTTP_CLIENT
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    base_url=BASE_URL,
    model=LLM_MODEL,
    api_key=API_KEY,
    http_client=HTTP_CLIENT
)

while True:
    query = input("Q: ")
    if query.lower() == "exit":
        break
    response = llm.invoke(query)
    print(f"A: {response.content}")
```

## Next Steps 🎯

1. ✅ Complete this checklist
2. ✅ Test `python app/main.py`
3. ✅ Verify all tools working
4. ✅ Customize prompt if needed
5. ✅ Add domain-specific tools
6. ✅ Ready for hackathon! 🚀

---

**Questions?** Check the main README.md for detailed documentation.

**Good luck at the hackathon! 🎊**
