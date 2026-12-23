from fastapi import APIRouter,UploadFile,File,HTTPException
from app.services.pdf_service import extract_pdf_bytes

router = APIRouter(prefix="/pdf",tags=["PDF"])

@router.post("/upload")
async def upload_pdf(file:UploadFile=File(...)):
    if not  file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
            )
    try:
        contents = await file.read()
        text = extract_pdf_bytes(contents)


    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "filename": file.filename,
        "text": text,
        "character_count": len(text)
    }