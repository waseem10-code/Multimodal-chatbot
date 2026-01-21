🤖 Multimodal Chatbot (Gemini API)

A multimodal AI chatbot built using Streamlit and FastAPI, powered by Google’s Gemini API.
The application supports both text-based conversations and image + text understanding, with a clear separation between frontend and backend.

🔹 Features

Text-based conversational chatbot

Image and text multimodal input support

Streamlit-based user interface

FastAPI backend for API handling

Secure API key management using environment variables

🛠 Tech Stack

Python

Streamlit

FastAPI

Google Gemini API

Git & GitHub

🚀 Run Locally
Clone the repository
git clone https://github.com/waseem10-code/Multimodal-chatbot.git
cd Multimodal-chatbot

Create virtual environment
python -m venv .venv
source .venv/bin/activate
# Windows: .\.venv\Scripts\activate

Install dependencies
pip install -r requirements.txt

Set environment variable

Create a .env file and add:

GEMINI_API_KEY=your_api_key_here

Start backend
uvicorn backend.main:app --reload

Start frontend
streamlit run app.py

📁 Project Structure
Multimodal-chatbot/
├── backend/
│   └── main.py
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

📌 Purpose

This project was developed as part of an internship learning experience to demonstrate:

Full-stack AI application development

Multimodal AI integration

Clean and maintainable code structure

📄 License

For educational and internship demonstration purposes.
