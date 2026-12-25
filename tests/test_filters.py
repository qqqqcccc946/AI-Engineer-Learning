import pytest
from week01.model_manager.filters import ScoreFilter
@pytest.mark.parametrize("score,min_score,expected", 
        [(95,90,True),
     (90,90,True),
     (85,90,False),
     (88.5,88,True)
       ])

def test_scores(score:int|float,min_score:int|float,expected:bool):
    model = {"name": "GPT", "score": score}
    score_filter=ScoreFilter(min_score)
    result=score_filter.matches(model)
    assert result==expected
def test_filter_instances_are_independent():
    model = {"name": "GPT", "score": 95}
    filter1 = ScoreFilter(90)
    filter2 = ScoreFilter(98)
    assert filter1.matches(model) is True
    assert filter2.matches(model) is False