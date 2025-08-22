import traceback
import streamlit as st
from hf_client import HuggingFaceClient


#intilize HuggingFaceClient something like this 
hf_client = HuggingFaceClient()

if hf_client:
    # Set streamlit UI
    st.set_page_config(page_title="PSC LLM App", page_icon=":robot_face:")
    st.write("Ask questions and get answers powered by Mistral-7B.")

# Input text box
user_input = st.text_area("Enter your question:", height=100)

if st.button("Get Answer"):
    if user_input.strip():
        with st.spinner("Thinking..."):
            try:
                result = hf_client.query({"inputs": user_input})              # Check if result is a list and contains 'generated_text'
                answer = result[0]["generated_text"]             
                st.success(answer)
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.error(f"Error details: {repr(e)}")
                st.code(traceback.format_exc())
    else:
        st.warning("Please enter a question before submitting.")