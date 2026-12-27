
import re
import streamlit as st
from pypdf import PdfReader

def words(text):
    skip = {"the", "is", "a", "an", "of", "to", "in", "what", "how", "for", "and", "are"}
    return set(re.findall(r"\w+", text.lower())) - skip

st.title("Document Q&A")
file = st.file_uploader("Upload a PDF", type="pdf")

if file:
    pages = [p.extract_text() or "" for p in PdfReader(file).pages]
    st.success(f"Read {len(pages)} pages")
    question = st.text_input("Ask a question")

    if question:
        q = words(question)
        scores = [len(q & words(page)) for page in pages]
        best = scores.index(max(scores))

        if scores[best] == 0:
            st.warning("No matching page found.")
        else:
            st.subheader(f"Best match: page {best + 1}")
            st.text(pages[best][:1500])
