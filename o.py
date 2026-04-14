from flask import Flask, render_template, request
from PyPDF2 import PdfReader

app = Flask(__name__)


def count_pages(file_source):
    """Return the total number of pages in a PDF file source."""
    reader = PdfReader(file_source)
    return len(reader.pages)


@app.route("/", methods=["GET", "POST"])
def index():
    page_count = None
    error = None

    if request.method == "POST":
        pdf_file = request.files.get("pdf_file")

        if not pdf_file or pdf_file.filename == "":
            error = "Please choose a PDF file."
        elif not pdf_file.filename.lower().endswith(".pdf"):
            error = "Only .pdf files are supported."
        else:
            try:
                page_count = count_pages(pdf_file.stream)
            except Exception as exc:
                error = f"Could not read PDF: {exc}"

    return render_template("index.html", page_count=page_count, error=error)


def run_cli():
    file_path = input("Enter PDF file path: ").strip()
    try:
        total = count_pages(file_path)
        print(f"Total pages: {total}")
    except Exception as exc:
        print("Error:", exc)


if __name__ == "__main__":
    app.run(debug=True)