import fitz
import docx


def extract_pdf(file):
    """
    Extract text from PDF file
    """

    text = ""

    pdf = fitz.open(stream=file.read(), filetype="pdf")

    for page in pdf:
        text += page.get_text()

    return text


def extract_docx(file):
    """
    Extract text from DOCX file
    """

    document = docx.Document(file)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text


def extract_text(file):
    """
    Detect file type and extract text
    """

    if file.name.endswith(".pdf"):
        return extract_pdf(file)

    elif file.name.endswith(".docx"):
        return extract_docx(file)

    else:
        return ""