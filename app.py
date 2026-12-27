
import re
import streamlit as st
from pypdf import PdfReader

def words(text):
    skip = {"the", "is", "a", "an", "of", "to", "in", "what", "how", "for", "and", "are", "my"}
    return set(re.findall(r"\w+", text.lower())) - skip

st.title("Document Q&A")
file = st.file_uploader("Upload a PDF", type="pdf")

if file:
    pages = [p.extract_text() or "" for p in PdfReader(file).pages]
    st.success(f"Read {len(pages)} pages")
    question = st.text_input("Ask a question and press Enter")

    if question:
        q = words(question)
        best_score, best_page, answer = 0, 0, ""
        for number, page in enumerate(pages, start=1):
            lines = page.splitlines()
            for i, line in enumerate(lines):
                score = len(q & words(line))
                if score > best_score:
                    best_score, best_page = score, number
                    answer = "\n".join(lines[i:i + 6])

        if best_score == 0:
            st.warning("No matching answer found.")
        else:
            st.subheader("Answer")
            st.text(answer)
            st.caption(f"Source: page {best_page}")
