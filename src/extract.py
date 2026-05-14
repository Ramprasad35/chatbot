import fitz
from docx import Document 
from pathlib import Path
from pptx import Presentation

def extract_pdf_text(file_path):
    text=""
    pdf = fitz.open(file_path)
    for page in pdf:
        text = text + page.get_text()

    return text

def extract_docs_text(file_path):
    doc = Document(file_path)
    text = "\n".join(para.text for para in doc.paragraphs)
    return text 

def extract_pptx_text(file_path):
    prs = Presentation(file_path)
    text = ""
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape,"text"):
                text += shape.text + "\n"
    return text 

def extract_text(file_path):
    ext =   Path(file_path).suffix.lower()
    if ext == ".pdf":
        return extract_pdf_text(file_path)
    elif ext == ".docs":
        return extract_docs_text(file_path)
    elif ext == ".pptx":
        return extract_pptx_text(file_path)
    else:
        raise ValueError("Unsupported file type")