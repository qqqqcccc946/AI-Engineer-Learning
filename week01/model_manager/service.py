from .storage import load_models
from typing import TypedDict

class ModelRecord(TypedDict):
    name:str
    score:int|float
def add_model(models:list[ModelRecord], name:str, score:int|float) -> None:
   if not isinstance(name,str) or not name.strip():
        raise ValueError("模型名称必须是非空字符串")
   if isinstance(score, bool) or not isinstance(score,(int,float)):
        raise ValueError("评分必须是整数或浮点数")
   if not 0<=score<=100 :
        raise ValueError("评分必须在0到100之间")
   models.append({"name": name, "score": score})



def get_all_models() -> list[ModelRecord]:
    models=load_models()
    return models

