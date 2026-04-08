import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

class GoogleLLM:
    def __init__(self,user_controls_input):
        self.user_controls_input=user_controls_input

    def get_llm_model(self):
        try:
            google_api_key=self.user_controls_input["GOOGLE_API_KEY"]
            selected_google_model=self.user_controls_input["selected_google_model"]
            if google_api_key=='' and os.environ.get("GOOGLE_API_KEY") =='':
                st.error("Please Enter the Google API KEY")

            llm=ChatGoogleGenerativeAI(api_key=google_api_key,model=selected_google_model, model_kwargs={"generation_config": {"response_mime_type": "text/plain"}})

        except Exception as e:
            raise ValueError(f"Error Occurred With Exception : {e}")
        return llm