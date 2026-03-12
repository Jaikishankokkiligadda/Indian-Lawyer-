# Indian_Lawyer.py

from fastapi import FastAPI
from langserve import add_routes
import uvicorn
import os
from dotenv import load_dotenv
import streamlit as st

# LangChain imports
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM


# ----------------------
# Load Environment
# ----------------------

load_dotenv()

api_key = os.getenv("LANGCHAIN_API_KEY")

if api_key is None:
    raise ValueError("LANGCHAIN_API_KEY is not set! Please set it in your .env file.")
else:
    os.environ["LANGCHAIN_API_KEY"] = api_key

print("API key loaded successfully!")


# ----------------------
# FastAPI App
# ----------------------

app = FastAPI(
    title="INDIAN_LAWYER",
    version="1.0",
    description="A Law Agent"
)


# ----------------------
# Prompt Template
# ----------------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert Indian law assistant. "
            "For every question, refer to the Indian Penal Code (IPC), "
            "Indian Constitution, and relevant case laws. "
            "Provide clear and structured answers. "
            "Cite sections, acts, and landmark judgments when possible. "
            "If the question is outside Indian law, politely say so."
        ),
        ("user", "Question: {question}")
    ]
)


# ----------------------
# LLM
# ----------------------

llm = OllamaLLM(model="llama2")

output_parser = StrOutputParser()


# ----------------------
# Chain
# ----------------------

chain = prompt | llm | output_parser


# ----------------------
# LangServe Route
# ----------------------

add_routes(
    app,
    chain,
    path="/lawyer"
)


# ----------------------
# Streamlit UI
# ----------------------

st.title("Indian Law Assistant")

input_text = st.text_input("Enter your legal question")

if input_text:
    result = chain.invoke({"question": input_text})
    st.write(result)


# ----------------------
# Run Server
# ----------------------

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
    