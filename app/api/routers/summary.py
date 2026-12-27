from fastapi import APIRouter
from app.schemas.request import SummaryRequest
from app.schemas.summary import SummaryResponse
from app.tools.summary import generate_summary


router = APIRouter(prefix="/summary",tags=["Summary"])

@router.post("/generate",response_model=SummaryResponse)
def create_summary(request:SummaryRequest):
    response = generate_summary.invoke({
        "notes":request.notes

    }
    )
    return response