import requests
import streamlit as st

def get_openai_response(input_text):
    response = requests.post("http://localhost:8000/essay/invoke",
                             json={'input':{'topic':input_text}})
    response.raise_for_status()
    data = response.json()
    # LangServe returns the output directly as a string
    return data.get('output', data)

def get_ollama_response(input_text):
    response = requests.post("http://localhost:8000/poem/invoke",
                             json={'input':{'topic':input_text}})
    response.raise_for_status()
    data = response.json()
    # LangServe returns the output directly as a string
    return data.get('output', data)


st.title('Langchain API with OpenAI')
input_text = st.text_input("write an essay")
input_text1 = st.text_input("write an poem")

if input_text:
    st.write(get_openai_response(input_text))

if input_text1:
    st.write(get_ollama_response(input_text1))