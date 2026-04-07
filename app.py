import streamlit as st
import docx
import google.generativeai as genai
import os

# --- 1. SETUP YOUR API ---
# In a real app, securely set this in Streamlit's secrets manager
API_KEY = "AIzaSyCsXL7XQ4JtLR40wThSvzlCb59vQZ7p6ck" 
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- 2. EXTRACTION LOGIC ---
def extract_text_from_docx(uploaded_file):
    """Cracks open the Word doc and extracts all paragraph text."""
    doc = docx.Document(uploaded_file)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

# --- 3. THE UI (STREAMLIT) ---
st.set_page_config(page_title="Spec Extractor AI", layout="centered")
st.title("📄 Smart Document Extractor")
st.write("Upload a Word document. The AI will read the text and extract the core specifications.")

# The File Uploader Widget
uploaded_file = st.file_uploader("Upload a .docx file", type=["docx"])

if uploaded_file is not None:
    # Step A: Get the raw text
    with st.spinner("Extracting text from document..."):
        raw_text = extract_text_from_docx(uploaded_file)
        
    st.success("Text extracted successfully!")
    
    # Optional: Show a preview of the raw text
    with st.expander("View Raw Extracted Text"):
        st.write(raw_text)

    # Step B: Pass it to the AI for processing
    st.markdown("### AI Analysis")
    if st.button("Analyze Specifications"):
        with st.spinner("AI is analyzing the document..."):
            
            # The System Prompt - This is where the magic happens
            prompt = f"""
            You are an expert engineering assistant. Read the following text extracted from a Word document.
            Identify and extract all mechanical and fire protection specifications (e.g., required sprinkler pressure, piping materials, pump capacities). 
            Format the output as a clean, bulleted list. If no specifications are found, politely state that.
            
            Document Text:
            {raw_text}
            """
            
            # Call the API
            try:
                response = model.generate_content(prompt)
                st.write(response.text)
            except Exception as e:
                st.error(f"API Error: {e}")
                