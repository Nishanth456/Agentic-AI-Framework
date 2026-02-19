import httpx

BASE_URL = "https://genailab.tcs.in"

LLM_MODEL = "azure_ai/genailab-maas-DeepSeek-V3-0324"
EMBED_MODEL = "azure/genailab-maas-text-embedding-3-large"

API_KEY = "sk-"   # hackathon key

HTTP_CLIENT = httpx.Client(verify=False)

CHROMA_DIR = "./chroma_index"
