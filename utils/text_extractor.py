import PyPDF2

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extracts all text from an uploaded PDF file.
    Returns a single string.
    """
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text.strip()