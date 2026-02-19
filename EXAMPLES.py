"""
ADVANCED USAGE EXAMPLES - Agentic AI Framework
Use these templates during the hackathon for quick implementation
"""

# ============================================================================
# EXAMPLE 1: Basic Agent Usage
# ============================================================================

def example_basic_usage():
    """Simple agent usage"""
    from app.agents.main_agent import create_agent
    
    agent = create_agent()
    
    # Single query
    response = agent.invoke({"input": "What is the weather today?"})
    print(response["output"])


# ============================================================================
# EXAMPLE 2: Multi-Turn Conversation
# ============================================================================

def example_conversation():
    """Interactive conversation with context"""
    from app.agents.main_agent import create_agent
    
    agent = create_agent()
    
    queries = [
        "What is machine learning?",
        "Tell me more about neural networks",  # Agent remembers previous context
        "What companies use this?"
    ]
    
    for query in queries:
        response = agent.invoke({"input": query})
        print(f"User: {query}")
        print(f"Agent: {response['output']}\n")


# ============================================================================
# EXAMPLE 3: Custom Tool Addition
# ============================================================================

def example_custom_tool():
    """How to add a custom tool"""
    from langchain.tools import Tool
    from langchain_openai import ChatOpenAI
    from langchain.agents import create_tool_calling_agent, AgentExecutor
    from app.prompts.agent_prompt import get_agent_prompt
    from app.memory.memory import get_memory
    from app.tools.tavily_tool import get_tavily_tool
    from app.tools.math_tool import calculator_tool
    from app.tools.rag_pdf_tool import get_rag_tool
    from app.config import BASE_URL, LLM_MODEL, API_KEY, HTTP_CLIENT
    
    # Create custom tool
    def get_weather(city: str) -> str:
        """Get weather for a city"""
        return f"Weather in {city}: 72°F, Sunny"
    
    weather_tool = Tool(
        name="weather",
        func=get_weather,
        description="Get weather information for a city"
    )
    
    # Create agent with custom tool
    llm = ChatOpenAI(
        base_url=BASE_URL,
        model=LLM_MODEL,
        api_key=API_KEY,
        http_client=HTTP_CLIENT,
        temperature=0
    )
    
    tools = [
        get_tavily_tool(),
        calculator_tool(),
        get_rag_tool(),
        weather_tool  # Add your custom tool
    ]
    
    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=get_agent_prompt()
    )
    
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=get_memory(),
        verbose=True
    )
    
    response = executor.invoke({"input": "What's the weather in Paris?"})
    print(response["output"])


# ============================================================================
# EXAMPLE 4: Direct LLM Usage (Without Agent)
# ============================================================================

def example_direct_llm():
    """Direct LLM usage without agent"""
    from langchain_openai import ChatOpenAI
    from app.config import BASE_URL, LLM_MODEL, API_KEY, HTTP_CLIENT
    
    llm = ChatOpenAI(
        base_url=BASE_URL,
        model=LLM_MODEL,
        api_key=API_KEY,
        http_client=HTTP_CLIENT,
        temperature=0.7
    )
    
    response = llm.invoke("What is quantum computing?")
    print(response.content)


# ============================================================================
# EXAMPLE 5: PDF Processing Only (No Agent)
# ============================================================================

def example_pdf_only():
    """Direct PDF processing without agent"""
    from app.rag.loader import load_and_chunk_pdf
    from app.rag.vectorstore import get_vectorstore
    from app.rag.qa_chain import get_rag_chain
    
    pdf_path = "./data/sample.pdf"
    
    # Load and chunk
    chunks = load_and_chunk_pdf(pdf_path)
    print(f"Loaded {len(chunks)} chunks")
    
    # Create vectorstore
    vectorstore = get_vectorstore(chunks)
    
    # Create QA chain
    qa_chain = get_rag_chain(vectorstore)
    
    # Query
    result = qa_chain.invoke({"query": "What is the main topic?"})
    print(result["result"])


# ============================================================================
# EXAMPLE 6: Batch Processing
# ============================================================================

def example_batch_processing():
    """Process multiple queries efficiently"""
    from app.agents.main_agent import create_agent
    
    agent = create_agent()
    
    queries = [
        "What is AI?",
        "Latest news about LLMs",
        "Calculate 2^10"
    ]
    
    results = []
    for query in queries:
        response = agent.invoke({"input": query})
        results.append({
            "query": query,
            "response": response["output"]
        })
    
    for r in results:
        print(f"Q: {r['query']}\nA: {r['response']}\n")


# ============================================================================
# EXAMPLE 7: Memory Management
# ============================================================================

def example_memory():
    """Working with conversation memory"""
    from app.agents.main_agent import create_agent
    
    agent = create_agent()
    
    # Query 1
    r1 = agent.invoke({"input": "My name is Alice"})
    print(r1["output"])
    
    # Query 2 - agent remembers
    r2 = agent.invoke({"input": "What's my name?"})
    print(r2["output"])
    
    # Access memory directly
    if hasattr(agent, 'memory') and agent.memory:
        print("Chat history:", agent.memory.buffer)


# ============================================================================
# EXAMPLE 8: Error Handling
# ============================================================================

def example_error_handling():
    """Proper error handling"""
    from app.agents.main_agent import create_agent
    
    try:
        agent = create_agent()
        response = agent.invoke({"input": "test query"})
        print(response["output"])
    except ValueError as e:
        print(f"Value error: {e}")
    except ConnectionError as e:
        print(f"Connection error: Check API endpoint - {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


# ============================================================================
# EXAMPLE 9: Specialized Agent for Domain
# ============================================================================

def example_specialized_agent():
    """Create specialized agent for specific domain"""
    from langchain_openai import ChatOpenAI
    from langchain.agents import create_tool_calling_agent, AgentExecutor
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from app.tools.tavily_tool import get_tavily_tool
    from app.tools.math_tool import calculator_tool
    from app.memory.memory import get_memory
    from app.config import BASE_URL, LLM_MODEL, API_KEY, HTTP_CLIENT
    
    # Custom prompt for medical domain
    medical_prompt = """You are an expert medical AI assistant. You can:
1. Search for medical information using tavily_search
2. Do calculations for dosages and conversions using calculator
3. Answer health-related questions

Always:
- Provide scientifically accurate information
- Suggest consulting healthcare professionals for diagnoses
- Include relevant medical disclaimers
- Use plain language for clarity"""

    prompt = ChatPromptTemplate.from_messages([
        ("system", medical_prompt),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ])
    
    llm = ChatOpenAI(
        base_url=BASE_URL,
        model=LLM_MODEL,
        api_key=API_KEY,
        http_client=HTTP_CLIENT,
        temperature=0
    )
    
    tools = [get_tavily_tool(), calculator_tool()]
    
    agent = create_tool_calling_agent(llm=llm, tools=tools, prompt=prompt)
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=get_memory(),
        verbose=True
    )
    
    response = executor.invoke({"input": "What is diabetes?"})
    print(response["output"])


# ============================================================================
# EXAMPLE 10: Async Agent (Advanced)
# ============================================================================

async def example_async_agent():
    """Async agent usage for high concurrency"""
    from app.agents.main_agent import create_agent
    import asyncio
    
    agent = create_agent()
    
    queries = ["What is AI?", "Calculate 5*5", "Latest tech news"]
    
    # Process queries sequentially with async
    results = []
    for query in queries:
        response = agent.invoke({"input": query})
        results.append(response["output"])
    
    for q, r in zip(queries, results):
        print(f"Q: {q}\nA: {r}\n")


# ============================================================================
# UTILITY: Run Examples
# ============================================================================

if __name__ == "__main__":
    import sys
    
    examples = {
        "1": ("Basic Usage", example_basic_usage),
        "2": ("Conversation", example_conversation),
        "3": ("Custom Tool", example_custom_tool),
        "4": ("Direct LLM", example_direct_llm),
        "5": ("PDF Only", example_pdf_only),
        "6": ("Batch Processing", example_batch_processing),
        "7": ("Memory", example_memory),
        "8": ("Error Handling", example_error_handling),
        "9": ("Specialized Agent", example_specialized_agent),
    }
    
    print("Available Examples:")
    for key, (name, _) in examples.items():
        print(f"{key}. {name}")
    
    choice = input("\nSelect example (1-9): ").strip()
    
    if choice in examples:
        name, func = examples[choice]
        print(f"\n{'='*50}")
        print(f"Running: {name}")
        print(f"{'='*50}\n")
        try:
            func()
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("Invalid choice")
