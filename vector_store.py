
from llm import vector_store

# Create the retriever from the existing Pinecone vector store
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

print("Pinecone retriever initialized successfully.")
