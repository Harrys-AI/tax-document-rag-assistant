from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


def create_chunks(text: str):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    return splitter.split_text(text)


def build_vector_store(chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings
    )

    return vector_store


def ask_question(question: str, text: str):
    chunks = create_chunks(text)
    vector_store = build_vector_store(chunks)

    docs = vector_store.similarity_search(question, k=3)

    answer = "Based on the document, the most relevant information is:\n\n"

    for i, doc in enumerate(docs):
        answer += f"Source {i + 1}: {doc.page_content}\n\n"

    return {
        "question": question,
        "answer": answer,
        "sources": [doc.page_content for doc in docs]
    }