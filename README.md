# Indian Legal AI Assistant

An AI-powered assistant that answers **Indian legal questions** by referring to the **Indian Penal Code (IPC)**, **Indian Constitution**, and relevant **case laws**.  

Built with **LangChain, LangServe, FastAPI, and Streamlit**, this project demonstrates how to deploy an end-to-end AI application with a live web interface.

---

 Features

- Structured answers citing **sections, acts, and landmark judgments**.  
- Fast API endpoint: `/lawyer/invoke` for programmatic access.  
- Interactive **Streamlit UI** for live queries.  
- LangServe playground for testing prompts and outputs.  
- Professional yet understandable responses suitable for lawyers, students, and laypersons.

---

 Tech Stack

- **Python 3.11+**  
- **LangChain** – AI chain orchestration (Prompt → LLM → Output parser)  
- **LangServe** – expose AI chain via FastAPI  
- **FastAPI & Uvicorn** – backend API server  
- **Streamlit** – interactive web interface  
- **Ollama LLaMA2** – large language model powering the assistant  
- **dotenv** – manage API keys securely  

---

## 📂 Project Structure
