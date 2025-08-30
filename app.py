import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai
import PyPDF2

# 🔑 Load .env file
load_dotenv()

# 🔑 Get API key from .env
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("❌ Gemini API Key not found! Please add it to your .env file.")
else:
    genai.configure(api_key=GEMINI_API_KEY)

st.set_page_config(page_title="Chat with Documents", page_icon="📄")

st.title("📄 Chat with your PDF (Gemini AI)")

# File upload
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()

    st.text_area("Extracted PDF Text:", text[:2000])  # show only first 2000 chars

    question = st.text_input("Ask something about the PDF:")
    if st.button("Ask") and question:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(
            f"Answer the question based on this text:\n{text}\n\nQuestion: {question}",
            generation_config={"max_output_tokens": 500}
        )
        st.write("### 🤖 AI Answer:")
        st.write(response.text)
