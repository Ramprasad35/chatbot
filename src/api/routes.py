from fastapi import APIRouter , UploadFile,File
from pydantic import BaseModel
from src.service.pipeline import process_document
from src.vectordb.store import prepare_points
import shutil
from src.vectordb.retrieve import search_similar_chunks
from sentence_transformers import SentenceTransformer

router = APIRouter()

model = SentenceTransformer("sentence-Transformers/all-MiniLM-L6-v2")

DOCUMENT_STORE = {
    "chunks":[],
    "embeddings":[]
}

class QueryRequest(BaseModel):
    query:str


@router.post("/upload")
async def upload_file(file:UploadFile):

    file_path = f"temp_{file.filename}"

    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

    chunks,embeddings = process_document(file_path)

    DOCUMENT_STORE["chunks"]=chunks
    DOCUMENT_STORE["embeddings"]=embeddings

    points = prepare_points(chunks,embeddings,file.filename)

    return {
        "filename":file.filename,
        "chunks_created":len(chunks),
        "embeddings_created":len(embeddings),
        "points_prepared":len(points)
    }

@router.post("/ask")
def ask_question(request: QueryRequest):
    
    if not DOCUMENT_STORE["chunks"]:
        return {
            "error":"No document uploaded"
        }
    
    results = search_similar_chunks(
        request.query,
        model,
        DOCUMENT_STORE["chunks"],
        DOCUMENT_STORE["embeddings"]
    )

    return {
        "query": request.query,
        "results": results
    }

