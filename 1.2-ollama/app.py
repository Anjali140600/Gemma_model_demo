import os 
from dotenv import load_dotenv
from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = os.getenv("LANGCHAIN_TRACING_V2","true")
os.environ["LANGCHAIN_PROJECT"]= os.getenv("LANGCHAIN_PROJECT")

##prompt template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant.please respond to question quickly"),
        ("user","Question: {question}")
    ]
)
##streamlit frameworlk
st.title("Langchain  Demo with gemma model")
input_txt=st.text_input("what question you have in mind?")
##ollama llama2 model
llm=Ollama(model="gemma:2b")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser
if input_txt:
    st.write(chain.invoke({"question":input_txt}))
