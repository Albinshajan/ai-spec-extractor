 import streamlit as st
import google.generativeai as genai

# --- 1. SETUP ---
# Ensure you have GEMINI_API_KEY in your .streamlit/secrets.toml
try:
    genai.configure(api_key=st.secrets["AIzaSyCsXL7XQ4JtLR40wThSvzlCb59vQZ7p6ck"])
    # We use 'gemini-1.5-pro' because it has stronger reasoning for debugging
    model = genai.GenerativeModel('gemini-1.5-pro')
except Exception as e:
    st.error("API Key missing or invalid. Please check your secrets.")

# --- 2. UI LAYOUT ---
st.set_page_config(page_title="AI Code Sensei", page_icon="🥷")
st.title("🥷 AI Code Sensei")
st.markdown("*Stop fearing the red text. Paste your error, and let's find the logic.*")

# Create two columns: one for the code, one for the error message
col1, col2 = st.columns(2)

with col1:
    user_code = st.text_area("Paste your Code here:", height=200, placeholder="print(hello)")

with col2:
    error_msg = st.text_area("Paste the Error Message here:", height=200, placeholder="NameError: name 'hello' is not defined")

# --- 3. THE REASONING ENGINE ---
if st.button("Analyze & Fix"):
    if user_code and error_msg:
        with st.spinner("Sensei is thinking..."):
            # The System Prompt is the most important part of the 'Sensei'
            prompt = f"""
            You are a master computer science tutor. A student is stuck.
            
            CODE:
            {user_code}
            
            ERROR MESSAGE:
            {error_msg}
            
            Please provide a response in exactly three sections:
            1. **The Diagnosis**: What is physically wrong with the code in simple terms?
            2. **The Logic**: Walk through the logic of WHY this error occurred. Use a reasoning-based approach.
            3. **The Cure**: Provide the corrected code block and a brief comment on the fix.
            """
            
            try:
                response = model.generate_content(prompt)
                st.markdown("---")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"An error occurred during analysis: {e}")
    else:
        st.warning("Please provide both the code and the error message!")
