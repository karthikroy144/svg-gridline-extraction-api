from fastapi import FastAPI, UploadFile, File, HTTPException
from .parser import extract_gridlines

app = FastAPI(title="SVG Gridline Extraction API")

@app.post("/gridlines")
async def get_gridlines(file: UploadFile = File(...)):
    if not file.filename.endswith(".svg"):
        raise HTTPException(status_code=400, detail="Only SVG files are allowed")

    svg_bytes = await file.read()

    try:
        return extract_gridlines(svg_bytes)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
