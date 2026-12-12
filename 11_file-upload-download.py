
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import shutil

app = FastAPI()

# Folder to store uploaded files
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
def home():
    return {"message": "File Upload and Download API"}


# FILE UPLOAD
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # Get original filename safely
    filename = Path(file.filename).name

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    file_path = UPLOAD_DIR / filename

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "File uploaded successfully",
        "filename": filename,
        "content_type": file.content_type
    }


# FILE DOWNLOAD
@app.get("/download/{filename}")
def download_file(filename: str):

    filename = Path(filename).name
    file_path = UPLOAD_DIR / filename

    # Check whether file exists
    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    return FileResponse(
        path=file_path,
        filename=filename,
        media_type="application/octet-stream"
    )


# GET ALL UPLOADED FILES
@app.get("/files")
def get_files():

    files = [file.name for file in UPLOAD_DIR.iterdir() if file.is_file()]

    return {
        "uploaded_files": files
    }
