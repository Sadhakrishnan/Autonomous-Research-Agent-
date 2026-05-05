from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from dotenv import load_dotenv

load_dotenv()

class VectorStoreManager:
    def __init__(self, embedding_model=None):
        if embedding_model is None:
            self.embeddings = OpenAIEmbeddings()
        else:
            self.embeddings = embedding_model
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        self.vector_db = None

    def add_texts(self, texts, metadatas=None):
        """
        Split texts and add to the vector store.
        """
        docs = self.text_splitter.create_documents(texts, metadatas=metadatas)
        if self.vector_db is None:
            self.vector_db = FAISS.from_documents(docs, self.embeddings)
        else:
            self.vector_db.add_documents(docs)

    def similarity_search(self, query, k=4):
        """
        Search for similar documents.
        """
        if self.vector_db is None:
            return []
        return self.vector_db.similarity_search(query, k=k)

    def get_context(self, query, k=4):
        """
        Retrieve context string for a query.
        """
        results = self.similarity_search(query, k=k)
        return "\n\n".join([doc.page_content for doc in results])

if __name__ == "__main__":
    # Test with mock data if API key is not present
    if not os.getenv("OPENAI_API_KEY"):
        print("OPENAI_API_KEY not found. Skipping test.")
    else:
        vsm = VectorStoreManager()
        vsm.add_texts(["AI in healthcare is transforming diagnostics.", "Ethical AI is a major concern in modern medicine."])
        print(vsm.get_context("healthcare diagnostics"))
