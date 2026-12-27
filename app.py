import streamlit as st
from pypdf import PdfReader

st.title("Document Q&A")
file = st.file_uploader("Upload a PDF", type="pdf")

if file:
    pages = [p.extract_text() or "" for p in PdfReader(file).pages]
    st.success(f"Read {len(pages)} pages")
    st.text(pages[0][:1000])
