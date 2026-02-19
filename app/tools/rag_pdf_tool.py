from langchain_core.tools.simple import Tool
from app.rag.loader import load_and_chunk_pdf
from app.rag.vectorstore import get_vectorstore
from app.rag.qa_chain import get_rag_chain

PDF_PATH = "./data/sample.pdf"   # replace dynamically in hackathon

def get_rag_tool():
    def pdf_rag_wrapper(query: str) -> str:
        """Answer questions or summarize a PDF document"""
        try:
            chunks = load_and_chunk_pdf(PDF_PATH)
            vectordb = get_vectorstore(chunks)
            rag_chain = get_rag_chain(vectordb)
            result = rag_chain.invoke(query)
            return result.get("result", str(result))
        except FileNotFoundError:
            return f"PDF not found at {PDF_PATH}. Please place a PDF file there."
        except Exception as e:
            return f"Error processing PDF: {str(e)}"
    
    return Tool(
        name="pdf_rag",
        func=pdf_rag_wrapper,
        description="Answer questions or summarize a PDF document"
    )
