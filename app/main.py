from app.agents.main_agent import create_agent

agent = create_agent()

print("Agentic RAG system ready 🚀")

while True:
    query = input("\nUser: ")
    if query.lower() == "exit":
        break

    response = agent.invoke({"input": query})
    print("\nAgent:", response["output"])
