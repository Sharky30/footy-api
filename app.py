from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import os, json

DATA_DIR = Path(os.environ.get("DATA_DIR", "data"))
app = FastAPI(title="Footy API")

@app.get("/health")
def health():
    return {"ok": True}

def load_json(name: str):
    p = DATA_DIR / name
    if not p.exists():
        raise HTTPException(404, f"{name} not found")
    return json.loads(p.read_text(encoding="utf-8"))

@app.get("/splash/{date_str}")
def splash(date_str: str):
    return JSONResponse(load_json(f"splash_stats_{date_str}.json"))

@app.get("/predictions/{date_str}")
def predictions(date_str: str):
    return JSONResponse(load_json(f"predictions_{date_str}.json"))
