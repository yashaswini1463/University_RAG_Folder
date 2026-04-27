import streamlit as st
from utils import process_pdf, get_answer

st.title("🎓 University RAG Assistant")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    db = process_pdf("temp.pdf")

    question = st.text_input("Ask a question")

    if question:
        answer = get_answer(db, question)
        st.write("📘 Answer:")
        st.write(answer)
