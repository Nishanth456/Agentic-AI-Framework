from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from app.config import BASE_URL, EMBED_MODEL, API_KEY, HTTP_CLIENT, CHROMA_DIR

def get_embedding_model():
    return OpenAIEmbeddings(
        base_url=BASE_URL,
        model=EMBED_MODEL,
        api_key=API_KEY,
        http_client=HTTP_CLIENT
    )

def get_vectorstore(texts):
    embeddings = get_embedding_model()
    vectordb = Chroma.from_texts(
        texts,
        embedding=embeddings,
        persist_directory=CHROMA_DIR
    )
    vectordb.persist()
    return vectordb
