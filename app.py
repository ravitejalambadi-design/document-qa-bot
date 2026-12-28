import streamlit as st
from pypdf import PdfReader
from google import genai

st.title("Ravi pdf assistant")
file = st.file_uploader("Upload a PDF", type="pdf")

if file:
    pages = [p.extract_text() or "" for p in PdfReader(file).pages]
    st.success(f"Read {len(pages)} pages")
    question = st.text_input("Ask a question and press Enter")

    if question:
        document = "\n\n".join(f"[Page {n}]\n{t}" for n, t in enumerate(pages, 1))
        prompt = f"""Answer using only the document below.
Give a short, direct answer, then 'Page: <number>'.
If the answer is not in the document, say 'Not found in the document'.

{document}

Question: {question}"""
        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"],
                http_options={"api_version": "v1beta"},
            )
            reply = client.models.generate_content(
                model="gemini-3.5-flash", contents=prompt
            )
            st.subheader("Answer")
            st.write(reply.text)
        except Exception as error:
            st.error(f"Could not get an answer: {error}")
