from fastapi import FastAPI, File, UploadFile, Query
from .gcs_uploader import upload_to_gcs
from .extract_text import extract_text_from_gcs_pdf

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Server is running!"}

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    """
    Endpoint to upload PDF/DOC to GCS
    """
    if not file.filename.lower().endswith((".pdf", ".doc", ".docx")):
        return {"error": "Only PDF, DOC, and DOCX files are allowed"}

    public_url = upload_to_gcs(file.file, file.filename)
    return {
        "filename": file.filename,
        "url": public_url
    }

@app.get("/extract-text/")
async def extract_text(file_name: str = Query(...)):
    """
    Extract text from a PDF in GCS by its file name
    """
    try:
        text = extract_text_from_gcs_pdf(file_name)
        return {"file_name": file_name, "extracted_text": text}
    except Exception as e:
        return {"error": str(e)}