from fastapi.testclient import TestClient
import week01.model_manager.api as api
import json

def test_list_models(monkeypatch):
    expected = [
        {"name": "GPT", "score": 95},
        {"name": "DeepSeek", "score": 88.5}
    ]

    def fake_get_all_models():
        return expected

    monkeypatch.setattr(
        api,
        "get_all_models",
        fake_get_all_models
    )

    client = TestClient(api.app)

    response = client.get("/api/models")

    assert response.status_code == 200
    assert response.json() == expected

def test_list_models_empty(monkeypatch):
    expected=[]

    def fake_get_all_models():
        return expected
    monkeypatch.setattr(
        api,
        "get_all_models",
        fake_get_all_models
    )

    client = TestClient(api.app)

    response = client.get("/api/models")

    assert response.status_code == 200
    assert response.json() == expected
    
def test_list_models_from_json(tmp_path, monkeypatch):
    expected = [
    {"name": "GPT", "score": 95},
    {"name": "DeepSeek", "score": 88.5}
    ]
    file_path=tmp_path/"models.json"

    file_path.write_text(json.dumps(expected,ensure_ascii=False),
       encoding="utf-8"
       )
    monkeypatch.chdir(tmp_path)
    client=TestClient(api.app)
    response=client.get("/api/models")
    assert response.status_code == 200
    assert response.json() == expected