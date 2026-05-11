from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from app.graph import app_graph

app = FastAPI()

class Input(BaseModel):
    message: str

@app.post("/run")
async def run_graph(payload: dict):
    message = payload["message"]
    result = app_graph.invoke({"input": message})
    return {"result": result["output"]}

@app.post("/run-image")
async def run_image(file: UploadFile = File(...)):
    image_bytes = await file.read()
    result = app_graph.invoke({"image_bytes": image_bytes})
    return {"ocr_text": result.get("ocr_text")}