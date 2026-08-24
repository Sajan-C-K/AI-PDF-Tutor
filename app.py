from flask import Flask, render_template, request, session
import PyPDF2
from dotenv import load_dotenv

from nlp_engine.answer_generator import generate_answer
from nlp_engine.explainer import real_world_example

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = "docu_mentor_secret"


@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    example = ""
    error = ""

    if request.method == "POST":
        question = request.form.get("question")

        pdf = request.files.get("pdf")

        # 📄 Handle PDF upload (only when new PDF is selected)
        if pdf and pdf.filename:
            try:
                reader = PyPDF2.PdfReader(pdf)

                # 🔐 Handle encrypted PDFs
                if reader.is_encrypted:
                    try:
                        reader.decrypt("")
                    except Exception as decrypt_error:
                        error = "This PDF is password protected."
                        print(f"PDF decryption error: {decrypt_error}")
                        return render_template("index.html", error=error)

                text = ""
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + " "

                if not text.strip():
                    error = (
                        "This PDF does not contain readable text. "
                        "It may be scanned or image-based."
                    )
                    return render_template("index.html", error=error)

                # ✅ Store PDF text in session (PERSISTENT)
                session["pdf_text"] = text
                session["pdf_loaded"] = True

            except Exception as e:
                print("PDF read error:", e)
                error = "Unable to process this PDF file."
                return render_template("index.html", error=error)

        # ❗ User asked question before uploading PDF
        if not session.get("pdf_loaded"):
            error = "Please upload a PDF first."
            return render_template("index.html", error=error)

        # 🤖 Gemini-powered answer (NO embeddings)
        answer = generate_answer(session["pdf_text"], question)
        example = real_world_example(question, answer)

    return render_template(
        "index.html",
        answer=answer,
        example=example,
        pdf_loaded=session.get("pdf_loaded", False),
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
