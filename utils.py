from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


def process_pdf(pdf_file):
    loader = PyPDFLoader(pdf_file)
    documents = loader.load()

    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings()
    db = FAISS.from_documents(texts, embeddings)

    return db

def get_answer(db, query):
    docs = db.similarity_search(query)
    context = " ".join([doc.page_content for doc in docs])

    return context
