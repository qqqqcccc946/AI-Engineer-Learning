import pytest
from pydantic import ValidationError
from week01.model_manager.schemas import ModelCreate
@pytest.mark.parametrize("name, score, expected_name", [
    ("GPT", 95, "GPT"),           
    ("Claude", 88.5, "Claude"),   
    ("GPT", 0, "GPT"),            
    ("GPT", 100, "GPT"),          
    (" GPT ", 95, "GPT"),        
])
def test_model_create_valid (name,score,expected_name):
    model=ModelCreate(name=name,score=score)
    assert model.name== expected_name
    assert model.score==score
@pytest.mark.parametrize("name,score",[
    ("",95),
    (" ",95),
    ("GPT",-1),
    ("GPT",101),
    ("GPT",True),
    ("GPT","95")
])
def test_model_create_invalid(name,score):
   with pytest.raises(ValidationError):
       ModelCreate(name=name,score=score)



