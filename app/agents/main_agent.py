from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_classic.memory import ConversationBufferMemory

from app.tools.tavily_tool import get_tavily_tool
from app.tools.math_tool import calculator_tool
from app.tools.rag_pdf_tool import get_rag_tool
from app.config import LLM_MODEL, BASE_URL, API_KEY, HTTP_CLIENT

def create_agent():
    # 1. Tools
    tools = [
        get_tavily_tool(),
        calculator_tool(),
        get_rag_tool()
    ]

    # 2. Memory
    history = ChatMessageHistory()
    memory = ConversationBufferMemory(
        chat_memory=history,
        return_messages=True,
        memory_key="chat_history"
    )

    # 3. LLM
    llm = ChatOpenAI(
        base_url=BASE_URL,
        model=LLM_MODEL,
        api_key=API_KEY,
        http_client=HTTP_CLIENT,
        temperature=0
    )

    # 4. CORRECT Prompt for Tool-Calling Agent
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an intelligent agent. "
            "You can use tools when needed to answer the user's question. "
            "Use tools only if they help you get a better answer."
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])

    # 5. Agent
    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    # 6. Executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=memory,
        verbose=True,
        return_intermediate_steps=True
    )

    return agent_executor
