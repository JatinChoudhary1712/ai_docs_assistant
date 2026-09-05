from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel


# -------------------------
# Request Models
# -------------------------

class CreateDocument(BaseModel):
    name: str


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

    print("Filename:", file.filename)
    print("Content type:", file.content_type)

    return {
        "filename": file.filename,
        "content_type": file.content_type
    }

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
