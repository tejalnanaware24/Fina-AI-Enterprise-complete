from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class UploadRequest(BaseModel):
    filename: str
    data: dict

@router.post("/upload")
async def upload_excel(payload: UploadRequest):
    # Placeholder: save or process data. For MVP we just echo back.
    return {"status":"received","filename": payload.filename, "rows": len(payload.data.get('rows', []))}
