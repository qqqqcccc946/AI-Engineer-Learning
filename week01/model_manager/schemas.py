from pydantic import BaseModel, Field, ConfigDict

class ModelCreate (BaseModel):
    model_config=ConfigDict(
         strict=True,
         str_strip_whitespace=True
         )
    name:str=Field(min_length=1)

    score:int|float=Field(ge=0,le=100)
if __name__ =="__main__":
    model = ModelCreate(name="GPT", score=95)

    print(model.name)
    print(model.score)
    print(model.model_dump())    


