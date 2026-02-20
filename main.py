from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/pdf")
def get_pdf():
    return FileResponse(
        path="CA2_GOLD_Raja_simha_2025.pdf",
        media_type="application/pdf",
        headers={
            "Content-Disposition": 'inline; filename="CA2_GOLD_Raja_simha_2025.pdf"'
        }
    )