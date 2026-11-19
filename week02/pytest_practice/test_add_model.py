import copy
import importlib.util
from pathlib import Path

import pytest


@pytest.fixture
def add_model():
    path = Path(__file__).resolve().parents[2] / "week01/model_manager_v3.py"
    spec = importlib.util.spec_from_file_location("manager_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.add_model


@pytest.mark.parametrize("score", [95, 88.5, 0, 100, 0.0, 100.0])
def test_valid_score(add_model, score):
    models = [{"name": "existing", "score": 50}]
    before = copy.deepcopy(models)
    add_model(models, "new", score)
    assert models == before + [{"name": "new", "score": score}]
    assert type(models[-1]["score"]) is type(score)


INVALID = [
    pytest.param("", 95, id="empty-name"),
    pytest.param("   ", 95, id="spaces-name"),
    pytest.param(123, 95, id="integer-name"),
    pytest.param(None, 95, id="none-name"),
    pytest.param("new", "95", id="string-score"),
    pytest.param("new", True, id="true-score"),
    pytest.param("new", False, id="false-score"),
    pytest.param("new", -1, id="negative-score"),
    pytest.param("new", 101, id="over-100-score"),
]


@pytest.mark.parametrize("name,score", INVALID)
def test_invalid_raises_value_error(add_model, name, score):
    models = [{"name": "existing", "score": 50}]
    with pytest.raises(ValueError):
        add_model(models, name, score)


@pytest.mark.parametrize("name,score", INVALID)
def test_invalid_preserves_list(add_model, name, score):
    models = [{"name": "existing", "score": 50}]
    before = copy.deepcopy(models)
    original_entry = models[0]
    try:
        add_model(models, name, score)
    except ValueError:
        pass
    assert models == before
    assert models[0] is original_entry
