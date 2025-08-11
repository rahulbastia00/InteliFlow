import os
import tempfile
import pdfplumber
from google.cloud import storage
from dotenv import load_dotenv

# Load env vars
load_dotenv()
PROJECT_ID = os.getenv("PROJECT_ID")
BUCKET_NAME = os.getenv("BUCKET_NAME")
GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

# Set credentials path for Google
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_APPLICATION_CREDENTIALS

def extract_text_from_gcs_pdf(file_name):
    """
    Downloads PDF from GCS and extracts text
    """
    # Step 1: Download PDF from GCS to a temp file
    client = storage.Client(project=PROJECT_ID)
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob(file_name)

    if not blob.exists():
        raise FileNotFoundError(f"File {file_name} not found in GCS bucket {BUCKET_NAME}")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
        blob.download_to_filename(temp_pdf.name)
        temp_path = temp_pdf.name

    # Step 2: Extract text using pdfplumber
    text = ""
    with pdfplumber.open(temp_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"

    # Step 3: Delete temp file (optional)
    os.remove(temp_path)

    return text.strip()
