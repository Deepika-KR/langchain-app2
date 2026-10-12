from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)
from langchain_pinecone import PineconeVectorStore

from config import (
    GEMINI_API_KEY,
    LLM_MODEL,
    EMBEDDING_MODEL,
    PINECONE_INDEX_NAME
)

# =====================================================
# GEMINI LLM
# =====================================================

llm = ChatGoogleGenerativeAI(
    model=LLM_MODEL,
    google_api_key=GEMINI_API_KEY,
    temperature=0
)

# =====================================================
# GEMINI EMBEDDINGS
# =====================================================

embeddings = GoogleGenerativeAIEmbeddings(
    model=EMBEDDING_MODEL,
    google_api_key=GEMINI_API_KEY,
    output_dimensionality=1536,
)

test_vector = embeddings.embed_query(
    "Test embedding dimension"
)

print("Query embedding dimension:", len(test_vector))

assert len(test_vector) == 1536
# =====================================================
# PINECONE VECTOR DATABASE
# =====================================================

vector_store = PineconeVectorStore(
    index_name=PINECONE_INDEX_NAME,
    embedding=embeddings
)