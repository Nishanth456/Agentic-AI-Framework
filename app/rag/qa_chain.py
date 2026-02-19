from langchain_openai import ChatOpenAI
from langchain_classic.chains.retrieval_qa.base import RetrievalQA

from app.config import BASE_URL, LLM_MODEL, API_KEY, HTTP_CLIENT

def get_rag_chain(vectordb):
    llm = ChatOpenAI(
        base_url=BASE_URL,
        model=LLM_MODEL,
        api_key=API_KEY,
        http_client=HTTP_CLIENT
    )

    retriever = vectordb.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5}
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )
