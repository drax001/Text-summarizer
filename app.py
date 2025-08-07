import os
import fitz  # PyMuPDF for PDFs
from docx import Document  # python-docx for DOCX files
from flask import Flask, request, render_template, redirect, url_for, session
from transformers import T5Tokenizer, T5ForConditionalGeneration
from dotenv import load_dotenv

# Load Hugging Face token from .env file
load_dotenv()
hf_token = os.getenv("HF_TOKEN")

# Define Hugging Face model repo name
hf_repo_name = "Draxgabe/text-summarization-model"  # Change to your actual model repo

# Load the fine-tuned model with authentication
tokenizer = T5Tokenizer.from_pretrained(hf_repo_name, use_auth_token=hf_token)
model = T5ForConditionalGeneration.from_pretrained(hf_repo_name, use_auth_token=hf_token)

# Initialize Flask app
app = Flask(__name__)
app.secret_key = "your_secret_key"
# Ensure the "uploads" directory exists
UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Function to extract text from a PDF while ignoring images
def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = [page.get_text("text") for page in doc]
    return " ".join(text)

# Function to extract text from a DOCX while ignoring images
def extract_text_from_docx(docx_path):
    doc = Document(docx_path)
    text = [para.text for para in doc.paragraphs]
    return " ".join(text)

@app.route("/", methods=["GET", "POST"])
def summarize():
    if request.method == "POST":
        text = ""

        # Check if user uploaded a file
        if "file" in request.files and request.files["file"].filename != "":
            file = request.files["file"]
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            
            # Save file
            file.save(file_path)

            if file.filename.endswith(".pdf"):
                text = extract_text_from_pdf(file_path)
            elif file.filename.endswith(".docx"):
                text = extract_text_from_docx(file_path)
            else:
                return "Unsupported file format", 400

        # Check if user entered text manually
        elif "text" in request.form and request.form["text"].strip() != "":
            text = request.form["text"]

        # If no input is provided, return an error
        if not text:
            return "Error: No input provided!", 400

        # Generate summary
        inputs = tokenizer("summarize: " + text, return_tensors="pt", max_length=512, truncation=True)
        summary_ids = model.generate(inputs.input_ids, max_length=150, min_length=40, length_penalty=2.0)
        summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)

        # Store summary in session
        session["summary"] = summary

        # Redirect to results page
        return redirect(url_for("result"))

    return render_template("index.html")

@app.route("/result")
def result():
    summary = session.get("summary", "No summary available.")
    return render_template("result.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
