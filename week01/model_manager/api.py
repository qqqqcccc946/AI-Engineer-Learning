from fastapi import FastAPI
from .service import get_all_models

app = FastAPI()

@app.get("/api/models")

def list_models():
  models=get_all_models()
  return models