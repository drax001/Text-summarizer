## 📝 Text Summarization App
This is an AI-powered Text Summarization Web App built using Flask and a fine-tuned T5 Transformer model from Hugging Face. Users can paste raw text or upload PDF/DOCX files, and the app will extract and summarize the content intelligently — ignoring images.

## ✨ Features
🔍 Text Summarization using fine-tuned T5 model

📄 File Upload support:

.pdf (ignores images)

.docx (ignores images)

⌨️ Manual Input for text-based summarization

🔐 Hugging Face Authentication via .env token

⚡ Fast Results powered by Hugging Face Transformers

💾 Session-based Summary Storage for smooth navigation

🌐 Clean Web Interface with result display

## 🛠 Tech Stack
Backend: Python, Flask

AI Model: T5 (Draxgabe/text-summarization-model) via Hugging Face

Frontend: HTML + Jinja2

File Processing: PyMuPDF (PDF), python-docx (DOCX)

Secrets Management: Python-dotenv (.env file for Hugging Face token)