from fastapi import APIRouter, UploadFile, File
import os
import shutil

from rag.loader import extract_pdf
from rag.embeddings import generate_embeddings
from rag.vectorstore import save_vectors


router = APIRouter()


UPLOAD_DIR = "./uploads"


@router.post("/upload")
async def upload(file: UploadFile = File(...)):


    os.makedirs(
        UPLOAD_DIR,
        exist_ok=True
    )


    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )


    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )


    chunks = extract_pdf(
        file_path
    )


    vectors = generate_embeddings(
        chunks
    )


    save_vectors(
        chunks,
        vectors
    )


    return {

        "message": "PDF processed successfully",

        "filename": file.filename,

        "chunks": len(chunks)

    }