import pytest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    with patch("utils.startup.check_and_init"), \
         patch("utils.startup.save_job"):
        import importlib
        import main as m
        importlib.reload(m)
        yield TestClient(m.app)


def test_invoke_returns_complete_response(client):
    with patch("main.orchestrate", return_value={
        "result": "已生成文案：好鞋推荐！",
        "agents_called": ["social_media"],
        "steps": [{"tool": "social_media", "input": {}, "output": {"title": "好鞋"}}],
        "usage": {"input_tokens": 500, "output_tokens": 150},
    }):
        resp = client.post("/invoke", json={"task": "生成跑步鞋小红书文案", "context": {}})
    assert resp.status_code == 200
    body = resp.json()
    assert "job_id" in body
    assert body["result"] == "已生成文案：好鞋推荐！"
    assert "social_media" in body["agents_called"]
    assert body["usage"]["input_tokens"] == 500


def test_invoke_assigns_unique_job_id(client):
    with patch("main.orchestrate", return_value={
        "result": "完成", "agents_called": [], "steps": [],
        "usage": {"input_tokens": 100, "output_tokens": 20},
    }):
        r1 = client.post("/invoke", json={"task": "任务"})
        r2 = client.post("/invoke", json={"task": "任务"})
    assert r1.json()["job_id"] != r2.json()["job_id"]


def test_invoke_with_context(client):
    with patch("main.orchestrate", return_value={
        "result": "数据已清洗", "agents_called": ["data_cleaning"],
        "steps": [], "usage": {"input_tokens": 300, "output_tokens": 80},
    }) as mock_orch:
        resp = client.post("/invoke", json={"task": "清洗这批数据", "context": {"data": [{"name": "商品A"}]}})
    assert resp.status_code == 200
    assert mock_orch.call_args[0][1] == {"data": [{"name": "商品A"}]}


def test_health_endpoint(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["service"] == "agent-cluster"
