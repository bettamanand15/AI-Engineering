from flask import Flask, render_template, request, jsonify
import os
from utils.pdf_reader import extract_text_from_pdfs
from utils.chatbot import get_answer
from utils.vector_store import create_vector_db
from utils.mindmap import generate_mindmap
from utils.flowchart import generate_flowchart
from flask import jsonify
# from utils.vector_store import create_vector_db
# from utils.vector_store import create_vector_db, load_vector_db
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

extracted_text = ""

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# GLOBAL DATABASE
# db = None

@app.route("/")
def index():
    return render_template("index.html")


# ================= UPLOAD PDFs =================
""" @app.route("/upload", methods=["POST"])
def upload():
    files = request.files.getlist("files")

    file_paths = []
    for file in files:
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)
        file_paths.append(path)

    text = extract_text_from_pdfs(file_paths)

    create_vector_db(text)

    print("✅ Data stored in memory")

    return jsonify({"message": "Processed successfully"}) """

from utils.pdf_reader import extract_text_from_pdfs, extract_text_from_images

@app.route("/upload", methods=["POST"])
def upload():
    global extracted_text

    files = request.files.getlist("files")

    pdf_paths = []
    image_paths = []

    for file in files:
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)

        if file.filename.lower().endswith(".pdf"):
            pdf_paths.append(path)
        else:
            image_paths.append(path)

    text = ""

    if pdf_paths:
        text += extract_text_from_pdfs(pdf_paths)

    if image_paths:
        text += extract_text_from_images(image_paths)

    create_vector_db(text)
    extracted_text = text  # VERY IMPORTANT
    print("✅ PDF + IMAGE text stored")

    return jsonify({"message": "Processed successfully"})

# ================= CHAT =================
@app.route("/chat", methods=["POST"])
def chat():
    query = request.json.get("query")

    try:
        """ answer = get_answer(query)
        return jsonify({"answer": answer}) """
        
        answer, context = get_answer(query)

        return jsonify({
            "answer": answer,
            "context": context
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"answer": "⚠️ Upload PDF first!"})

""" @app.route("/chat", methods=["POST"])
def chat():
    global db

    print("💬 CHAT CALLED")

    if db is None:
        print("❌ DB is None")
        return jsonify({"answer": "⚠️ Upload PDF first!"})

    query = request.json.get("query")
    print("🧠 Query:", query)

    answer = get_answer(query, db)

    print("✅ Answer generated")

    return jsonify({"answer": answer}) """


# ================= TEST MODEL =================
@app.route("/test")
def test():
    import ollama
    res = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": "Hello"}]
    )
    return res["message"]["content"]


@app.route("/mindmap", methods=["GET"])
def mindmap():
    global extracted_text

    if not extracted_text:
        return jsonify({"error": "No PDF uploaded"})

    """ result = generate_mindmap(extracted_text)
    return jsonify(result) """

    file_path = generate_mindmap(extracted_text)
    return jsonify({"image": file_path})

@app.route("/flowchart", methods=["GET"])
def flowchart():
    global extracted_text

    if not extracted_text:
        return jsonify({"error": "No PDF uploaded"})

    file_path = generate_flowchart(extracted_text)
    return jsonify({"image": file_path})

if __name__ == "__main__":
    app.run(debug=False)