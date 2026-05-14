import os
from langchain_community.vectorstores import FAISS
from utils.embeddings import get_embeddings
from utils.loader import load_and_split_data

def get_vector_store(index_path="vectorstore/faiss_index", data_path="data/company_data.pdf"):
    embeddings = get_embeddings()

    # Make sure the vectorstore folder exists
    os.makedirs("vectorstore", exist_ok=True)

    if os.path.exists(index_path):
        vector_store = FAISS.load_local(
            index_path,
            embeddings,
            allow_dangerous_deserialization=True
        )
    else:
        texts = load_and_split_data(data_path)
        vector_store = FAISS.from_documents(texts, embeddings)
        vector_store.save_local(index_path)

    return vector_store