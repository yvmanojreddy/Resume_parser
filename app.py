from flask import Flask, request, render_template
from pdfminer.high_level import extract_text as extract_pdf
from docx import Document
import os

app = Flask(__name__, template_folder="templates", static_folder="templates/static")
UPLOAD_FOLDER = "templates/static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text(filepath):
    if filepath.endswith(".pdf"):
        return extract_pdf(filepath)
    elif filepath.endswith(".docx"):
        doc = Document(filepath)
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    return "Unsupported file format."

@app.route("/", methods=["GET", "POST"])
def index():
    text = None
    error = None
    if request.method == "POST":
        file = request.files.get("resume")
        if not file or file.filename == "":
            error = "No file selected."
        elif not (file.filename.endswith(".pdf") or file.filename.endswith(".docx")):
            error = "Only PDF and DOCX files are supported."
        else:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)
            text = extract_text(path)
    return render_template("index.html", text=text, error=error)

if __name__ == "__main__":
    app.run(debug=True)
