from langchain_community.document_loaders import PyPDFLoader

def load_documents(path):
    loader = PyPDFLoader(path)
    docs = loader.load()
    return docs

from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)
    return chunks

from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

from langchain_community.vectorstores import FAISS

def create_vector_store(chunks, embedding_model):
    vector_store = FAISS.from_documents(
        chunks,
        embedding_model
    )

    vector_store.save_local("embeddings")

if __name__ == "__main__":

    print("Loading PDF...")

    docs = load_documents("data/aws.pdf")

    print(f"Loaded {len(docs)} pages")

    print("Splitting into chunks...")

    chunks = split_documents(docs)

    print(f"Created {len(chunks)} chunks")

    print("Generating embeddings...")

    embeddings = get_embedding_model()

    print("Creating FAISS vector store...")

    create_vector_store(chunks, embeddings)

    print("Vector store saved in embeddings/")