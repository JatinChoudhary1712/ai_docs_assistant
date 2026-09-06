from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from pathlib import Path
from uuid import uuid4

from app.services.document_service import extract_text

# -------------------------
# Request Models
# -------------------------


class DocumentUpdate(BaseModel):
    name: str
    status: str


class DocumentPatch(BaseModel):
    name: str | None = None
    status: str | None = None


# -------------------------
# FastAPI App
# -------------------------

app = FastAPI()


STORAGE_DIR = Path("storage/documents")
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

# -------------------------
# In-memory Database
# -------------------------

documents = {}

documents["doc_123"] = {
    "id": "doc_123",
    "name": "machine_learning.pdf",
    "status": "uploaded"
}


# -------------------------
# Root
# -------------------------

@app.get("/")
def root():
    return {
        "message": "AI Docs Assistant API"
    }


# -------------------------
# GET all documents
# -------------------------

@app.get("/documents")
def get_documents():
    return list(documents.values())


# -------------------------
# GET document by ID
# -------------------------

@app.get("/documents/{document_id}")
def get_document(document_id: str):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document Not Found"
        )

    return documents[document_id]


# -------------------------
# CREATE document
# -------------------------


# -------------------------
# Upload pdf document
# -------------------------

@app.post("/documents/upload", status_code=201)
async def create_document(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    document_id = f"doc_{uuid4().hex[:8]}"
    file_path = STORAGE_DIR / f"{document_id}.pdf"

    with open(file_path, "wb") as buffer:
        while chunk := await file.read(1024 * 1024):
            buffer.write(chunk)

    # Extract text from saved PDF
    text = extract_text(str(file_path))

    new_document = {
        "id": document_id,
        "filename": file.filename,
        "content_type": file.content_type,
        "path": str(file_path),
        "text": text
    }

    documents[document_id] = new_document

    return new_document
# -------------------------
# PUT - Replace document
# -------------------------


@app.put("/documents/{document_id}")
def update_document(
    document_id: str,
    document: DocumentUpdate
):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document Not Found"
        )

    documents[document_id] = {
        "id": document_id,
        "name": document.name,
        "status": document.status
    }

    return documents[document_id]


# -------------------------
# PATCH - Partially update
# -------------------------

@app.patch("/documents/{document_id}")
def patch_document(
    document_id: str,
    document: DocumentPatch
):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document Not Found"
        )

    if document.name is not None:
        documents[document_id]["name"] = document.name

    if document.status is not None:
        documents[document_id]["status"] = document.status

    return documents[document_id]


# -------------------------
# DELETE document
# -------------------------

@app.delete("/documents/{document_id}")
def delete_document(document_id: str):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document Not Found"
        )

    deleted_document = documents[document_id]

    del documents[document_id]

    return {
        "message": "Document deleted successfully",
        "document": deleted_document
    }
