import streamlit as st
from ingestion.pdf_text import extract_text
from ingestion.table_parser import extract_tables
from ingestion.image_ocr import extract_images_ocr
from chunking.chunker import chunk_documents
from embeddings.embedder import Embedder
from retrieval.retriever import Retriever
from generation.qa_chain import generate_answer

PDF_PATH = "data/raw/qatar_test_doc.pdf"

st.set_page_config(page_title="Multi-Modal Document QA")
st.title("Multi-Modal Document QA")

if "retriever" not in st.session_state:
    st.session_state["retriever"] = None
st.markdown("### Step 1: Build the document index")
if st.button("Build Index"):
    with st.spinner("Processing document and building index..."):
        try:
            text = extract_text(PDF_PATH)
            tables = extract_tables(PDF_PATH)
            images = extract_images_ocr(PDF_PATH)
            docs = text + tables + images
            chunks = chunk_documents(docs)
            embedder = Embedder()
            embedder.build_index(chunks)
            st.session_state["retriever"] = Retriever(embedder)
            st.success("Index built successfully! You can now ask questions.")
        except Exception as e:
            st.error(f"Index build failed: {e}")
st.markdown("---")
st.markdown("### Step 2: Ask a question")
query = st.text_input(
    "Enter your question",
    disabled=st.session_state["retriever"] is None
)
if query and st.session_state["retriever"] is not None:
    with st.spinner("Generating answer..."):
        results = st.session_state["retriever"].retrieve(query)
        answer = generate_answer(query, results)
        st.markdown(answer)
