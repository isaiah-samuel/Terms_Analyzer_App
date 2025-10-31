from fastapi import UploadFile
import io
import pdfplumber

async def extract_text_from_file(file: UploadFile) -> str:
    content = await file.read()  # bytes

    # handle plain text
    if file.filename.lower().endswith('.txt'):
        return content.decode('utf-8', errors='ignore')

    # handle pdf — open from bytes buffer
    if file.filename.lower().endswith('.pdf'):
        with pdfplumber.open(io.BytesIO(content)) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        return text

    # fallback: try decode
    try:
        return content.decode('utf-8', errors='ignore')
    except Exception:
        return ""
