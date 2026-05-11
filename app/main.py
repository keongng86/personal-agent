from fastapi import FastAPI
from pydantic import BaseModel
from app.graph import app_graph

app = FastAPI()

class Input(BaseModel):
    message: str

@app.post("/run")
def run_graph(input: Input):
    result = app_graph.invoke({"input": input.message})
    return {"result": result.get("output")}