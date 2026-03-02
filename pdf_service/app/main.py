from fastapi import FastAPI
from .routers import pdf

app = FastAPI(title="PDF Service")

app.include_router(pdf.router)
