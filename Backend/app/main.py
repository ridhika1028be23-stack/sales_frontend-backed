from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from .utils import parse_file
from .ai import generate_summary
from .email_service import send_email

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze-sales")
async def analyze_sales(
    file: UploadFile = File(...),
    email: str = Form(...)
):

    try:

        data_text = parse_file(file)

        summary = generate_summary(data_text)

        send_email(email, summary)

        return {
            "status": "success",
            "message": "AI summary sent to email"
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }