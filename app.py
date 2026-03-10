from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

from src.retrieval import retrieve_docs
from src.rag_chain import generate_answer

import gradio as gr


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS vector store
vector_store = FAISS.load_local(
    "embeddings",
    embeddings,
    allow_dangerous_deserialization=True
)


def ask_question(question):

    docs = retrieve_docs(vector_store, question)

    context = "\n".join([doc.page_content for doc in docs])

    answer = generate_answer(context, question)

    return answer


demo = gr.Interface(
    fn=ask_question,
    inputs="text",
    outputs="text",
    title="Ask Questions About Your PDF"
)

demo.launch()