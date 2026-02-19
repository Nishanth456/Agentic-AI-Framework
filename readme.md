# Agentic AI Framework 🤖

A lightweight, production-ready LangChain-based agentic AI framework designed for hackathons and quick prototyping. This framework provides tool calling, web search, PDF RAG, and conversation memory out of the box.

## Features ✨

- **Tool Calling Agent**: LangChain's tool-calling agent with built-in tool support
- **Web Search**: Tavily integration for real-time web search
- **PDF RAG**: Retrieve Augmented Generation for PDF document Q&A
- **Math Calculations**: Built-in calculator tool
- **Conversation Memory**: Maintains chat history across interactions
- **Modular Architecture**: Easy to extend with custom tools and prompts
- **Custom LLM Support**: Works with any LLM via OpenAI-compatible API

## Quick Start 🚀

### 1. Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### 2. Installation

```bash
# Clone/navigate to project
cd agentic-ai-framework

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your API keys
# Required:
# - API_KEY: Your LLM API key
# - TAVILY_API_KEY: Your Tavily API key (for web search)
```

### 4. Run the Framework

```bash
python app/main.py
```

You'll see an interactive chat prompt. Type your queries and the agent will use available tools to answer them!

```
Agentic RAG system ready 🚀

User: What is the capital of France?
Agent: [Uses tavily_search to find current information]
The capital of France is Paris.

User: What is 25 * 4?
Agent: [Uses calculator tool]
The result is 100.

User: Summarize this PDF...
Agent: [Uses PDF_RAG_Tool if PDF is loaded]
...

User: exit
```

## Project Structure 📁

```
agentic-ai-framework/
├── app/
│   ├── agents/
│   │   └── main_agent.py          # Agent initialization and configuration
│   ├── tools/
│   │   ├── tavily_tool.py         # Web search tool
│   │   ├── math_tool.py           # Calculator tool
│   │   └── rag_pdf_tool.py        # PDF RAG tool
│   ├── rag/
│   │   ├── loader.py              # PDF document loading and chunking
│   │   ├── vectorstore.py         # Vector database management
│   │   └── qa_chain.py            # RAG chain initialization
│   ├── memory/
│   │   └── memory.py              # Conversation memory management
│   ├── prompts/
│   │   └── agent_prompt.py        # System prompts and configurations
│   ├── config.py                  # Global configuration
│   └── main.py                    # Entry point
├── data/
│   └── sample.pdf                 # Sample PDF for testing
├── chroma_index/                  # Vector store persistence
├── .env                           # Environment variables (DO NOT commit)
├── .env.example                   # Example env file
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Available Tools 🛠️

### 1. **Web Search (Tavily)**
- Search the web for current information
- Find news, facts, and real-time data
- Returns summarized results with sources

### 2. **Calculator**
- Perform mathematical operations
- Solve equations
- Execute numerical computations

### 3. **PDF RAG (Retrieval Augmented Generation)**
- Load and process PDF documents
- Ask questions about PDF content
- Get accurate answers based on document context
- Supports semantic search and similarity matching

## Extending the Framework 🔧

### Adding a Custom Tool

1. Create a new file in `app/tools/`:

```python
# app/tools/custom_tool.py
from langchain.tools import Tool

def custom_function(input: str):
    # Your implementation
    return f"Result: {input}"

def get_custom_tool():
    return Tool(
        name="custom_tool",
        func=custom_function,
        description="Description of what this tool does"
    )
```

2. Update `app/agents/main_agent.py` to include your tool:

```python
from app.tools.custom_tool import get_custom_tool

tools = [
    get_tavily_tool(),
    calculator_tool(),
    get_rag_tool(),
    get_custom_tool()  # Add your tool
]
```

### Modifying the Agent Prompt

Edit `app/prompts/agent_prompt.py` to customize agent behavior:

```python
def get_agent_prompt():
    system_prompt = """Your custom system prompt here..."""
    # Rest of implementation
```

## Configuration Options ⚙️

In `.env` or `app/config.py`:

- `BASE_URL`: LLM API endpoint
- `LLM_MODEL`: Model identifier
- `API_KEY`: Authentication key
- `EMBED_MODEL`: Embedding model for RAG
- `TAVILY_API_KEY`: Web search API key
- `CHROMA_DIR`: Vector store directory
- `AGENT_VERBOSE`: Enable debug logging (true/false)

## Troubleshooting 🔍

### Issue: "ModuleNotFoundError"
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

### Issue: "API key not found"
```bash
# Check .env file is in project root
# Verify TAVILY_API_KEY is set
# For custom LLM, ensure API_KEY is correct
```

### Issue: PDF not loading
```bash
# Verify PDF path in .env (PDF_DATA_PATH)
# Check file exists: ./data/sample.pdf
# Ensure pdfminer.six is installed: pip install pdfminer.six
```

## Performance Tips ⚡

- Use `AGENT_VERBOSE=false` in production
- Adjust `MEMORY_WINDOW_SIZE` based on needs (default: 5)
- Pre-load PDFs during initialization for faster queries
- Cache embeddings to avoid recomputation

## Contributing & Support 💡

This is a hackathon-ready framework. Feel free to:
- Add more tools
- Modify prompts for your use case
- Integrate additional data sources
- Customize the memory system

## API Reference 📚

### Main Functions

```python
from app.agents.main_agent import create_agent

# Initialize agent
agent = create_agent()

# Use agent
response = agent.invoke({"input": "Your query here"})
print(response["output"])
```

### Available Imports

```python
from app.tools import get_tavily_tool, calculator_tool, get_rag_tool
from app.memory import get_memory
from app.prompts import get_agent_prompt
from app.rag import load_and_chunk_pdf, get_vectorstore, get_rag_chain
from app.config import BASE_URL, LLM_MODEL, API_KEY
```

## License 📄

Open source - Use freely for your hackathon!

## Notes for Hackathon 🎯

- This framework is designed to work with any problem statement
- Easily adaptable for different domains
- Add domain-specific tools as needed
- Modify prompts to specialize behavior
- Can handle multi-step reasoning tasks
- Supports both sync and async operations

---

**Happy hacking! 🚀**

For questions or improvements, feel free to modify and extend the framework as needed!
