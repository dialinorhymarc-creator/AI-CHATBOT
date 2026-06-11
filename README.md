# Real-Time AI Chat Application

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0.3-black?style=flat-square&logo=flask)
![SocketIO](https://img.shields.io/badge/Socket.IO-4.7-white?style=flat-square&logo=socket.io)
![Groq](https://img.shields.io/badge/Groq-LLaMA3.1-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

A full-stack real-time chat application powered by AI, built with Python, Flask, WebSockets, and the Groq API (LLaMA 3.1). Multiple users can chat together in real time while an AI assistant responds to every message instantly.

---

## Live Demo

https://your-app-name.onrender.com

---

## Features

- Real-time messaging using WebSockets (Socket.IO)
- AI responses powered by Groq API with LLaMA 3.1 (8B model)
- Multi-user support — open multiple tabs to simulate group chat
- Conversation memory — AI remembers the last 20 messages for context
- Animated typing indicator while AI is thinking
- Clean dark UI with connection status indicator
- Secure API key management with python-dotenv

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Real-Time | Flask-SocketIO, Socket.IO |
| AI Model | Groq API (LLaMA 3.1 8B Instant) |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Config | python-dotenv |
| Deployment | Render |

---

## Project Structure


ai-chat-app/
├── app.py               # Flask + SocketIO backend
├── requirements.txt     # Python dependencies
├── render.yaml          # Render deployment config
├── Procfile             # Process start command
├── .env                 # API key (not pushed to GitHub)
├── .gitignore           # Ignores venv and .env
└── templates/
└── index.html       # Frontend chat UI