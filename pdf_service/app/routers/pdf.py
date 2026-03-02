from fastapi import APIRouter, Depends, Response
from ..core.jwt import get_current_user
from ..services.pdf_generator import generate_user_pdf
from ..services.sqs import send_pdf_to_sqs

router = APIRouter(prefix="/pdf", tags=["pdf"])


@router.get("/download")
async def download_pdf(user: dict = Depends(get_current_user)):
    pdf_bytes = generate_user_pdf(user)
    return Response(content=pdf_bytes, media_type="application/pdf")


@router.post("/send-sqs")
async def send_pdf(user: dict = Depends(get_current_user)):
    pdf_bytes = generate_user_pdf(user)
    filename = f"user_{user.get('sub')}.pdf"
    send_pdf_to_sqs(pdf_bytes, filename)
    return {"status": "sent", "filename": filename}
