import os
import streamlit as st
from langchain_huggingface import HuggingFaceEndpoint

class HuggingFaceLLM:
    def __init__(self,user_controls_input):
        self.user_controls_input=user_controls_input

    def get_llm_model(self):
        try:
            hf_token=self.user_controls_input["HF_TOKEN"]
            if hf_token=='' and os.environ.get("HF_TOKEN") =='':
                st.error("Please Enter the Hugging Face TOKEN")

            # Use the specific model requested
            selected_huggingface_model = "google/gemma-4-E4B-it"
            
            llm=HuggingFaceEndpoint(repo_id=selected_huggingface_model, huggingfacehub_api_token=hf_token, temperature=0.7, max_new_tokens=512, do_sample=True)

        except Exception as e:
            raise ValueError(f"Error Occurred With Exception : {e}")
        return llm