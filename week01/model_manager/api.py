from fastapi import FastAPI, HTTPException
from .service import get_all_models
import json

app = FastAPI()

@app.get("/api/models")

def list_models():
  try:
    models=get_all_models()
    return models
  
  except json.JSONDecodeError:
    raise HTTPException(
      status_code= 500,
      detail="模型数据文件格式错误"
     )



