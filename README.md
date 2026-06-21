# CSE Department FAQ Chatbot
![Screenshot of a web chat interface for a Computer Systems Engineering FAQ assistant showing a welcome message, user questions, and department information in a styled browser window](static/chatbot.ui.jpeg)

An AI-powered FAQ chatbot built for the Computer Systems Engineering (CSE) department at DUET. The chatbot answers common questions about the department, admissions, curriculum, faculty, and the department's student society, using a large language model with conversation memory and a simple web interface.


## Overview

This project demonstrates a real-world chatbot architecture: a Flask backend connects a web-based chat interface to Groq's LLM API, with conversation history maintained across turns and department-specific facts provided through a system prompt to ground responses in accurate information rather than relying on the model's general knowledge alone.

## Features

- Conversational AI chatbot powered by the Groq API (Llama 3.3 70B)
- Maintains conversation history, so it understands follow-up questions in context
- Answers grounded in real department facts (admissions, curriculum, faculty, society info) instead of guessing
- Simple, clean web-based chat interface built with Flask, HTML, CSS, and JavaScript
- API key stored securely using environment variables, never hardcoded or exposed in the codebase

## Technologies Used

- Python 3
- Flask (web framework)
- Groq API (LLM inference)
- python-dotenv (environment variable management)
- HTML, CSS, JavaScript (frontend chat interface)

## How It Works

1. The Flask backend serves a simple chat webpage to the user's browser.
2. When the user sends a message, JavaScript sends it to a `/chat` endpoint on the backend.
3. The backend appends the message to a running conversation history list and sends the full conversation, along with a system prompt containing real department facts, to the Groq API.
4. The model's response is added back into the conversation history and returned to the browser, where it's displayed in the chat window.
5. This conversation history is what allows the bot to handle follow-up questions correctly, the same context is resent with every request.

## How to Run

1. Clone this repository and navigate into the project folder.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project root with your own Groq API key:
   ```
   GROQ_API_KEY=your_key_here
   ```
4. Run the app:
   ```
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

## Project Structure

| File | Description |
|---|---|
| `app.py` | Flask application: routes, conversation logic, and Groq API integration |
| `requirements.txt` | Python dependencies |
| `.env` | Stores the API key locally (not included in this repo for security) |

## Possible Future Improvements

- Deploy to a public hosting service so the chatbot is accessible outside localhost
- Add a database to store and analyze frequently asked questions
- Support multiple departments with a configurable knowledge base
- Add user authentication for the admin to update FAQ facts without editing code
