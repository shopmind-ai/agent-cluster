import json
from unittest.mock import patch, MagicMock
from langchain_core.messages import AIMessage, ToolMessage


def _make_ai_with_tool_call(tool_name: str, tool_args: dict, call_id: str = "call_001") -> AIMessage:
    return AIMessage(
        content="",
        tool_calls=[{"name": tool_name, "args": tool_args, "id": call_id}]
    )


def _make_ai_final(text: str) -> AIMessage:
    return AIMessage(content=text)


def test_orchestrate_single_tool_call():
    from orchestrator import orchestrate
    mock_llm = MagicMock()
    mock_llm.bind_tools.return_value = mock_llm
    mock_llm.invoke.side_effect = [
        _make_ai_with_tool_call("social_media", {"product_name": "跑步鞋"}, "c1"),
        _make_ai_final("已为您生成文案：好鞋推荐！"),
    ]
    with patch("orchestrator.get_llm", return_value=mock_llm), \
         patch("orchestrator.execute_tool") as mock_exec:
        mock_exec.return_value = {"title": "好鞋", "content": "推荐！", "hashtags": []}
        result = orchestrate("生成跑步鞋文案", {})
    assert "social_media" in result["agents_called"]
    assert result["result"] == "已为您生成文案：好鞋推荐！"
    assert len(result["steps"]) == 1
    assert result["steps"][0]["tool"] == "social_media"


def test_orchestrate_multi_tool_pipeline():
    from orchestrator import orchestrate
    mock_llm = MagicMock()
    mock_llm.bind_tools.return_value = mock_llm
    mock_llm.invoke.side_effect = [
        _make_ai_with_tool_call("data_cleaning", {"data": [], "data_type": "products"}, "c1"),
        _make_ai_with_tool_call("social_media", {"product_name": "跑步鞋"}, "c2"),
        _make_ai_final("数据已清洗，文案已生成。"),
    ]
    with patch("orchestrator.get_llm", return_value=mock_llm), \
         patch("orchestrator.execute_tool") as mock_exec:
        mock_exec.return_value = {"result": "ok"}
        result = orchestrate("先清洗数据再生成文案", {"data": []})
    assert "data_cleaning" in result["agents_called"]
    assert "social_media" in result["agents_called"]
    assert len(result["steps"]) == 2


def test_orchestrate_no_tool_needed():
    from orchestrator import orchestrate
    mock_llm = MagicMock()
    mock_llm.bind_tools.return_value = mock_llm
    mock_llm.invoke.return_value = _make_ai_final("这是一个简单问候，不需要调用任何工具。")
    with patch("orchestrator.get_llm", return_value=mock_llm), \
         patch("orchestrator.execute_tool") as mock_exec:
        result = orchestrate("你好", {})
    mock_exec.assert_not_called()
    assert result["agents_called"] == []
    assert "不需要" in result["result"]


def test_orchestrate_accumulates_usage():
    from orchestrator import orchestrate
    mock_resp1 = _make_ai_with_tool_call("social_media", {"product_name": "商品"}, "c1")
    mock_resp1.usage_metadata = {"input_tokens": 300, "output_tokens": 50}
    mock_resp2 = _make_ai_final("完成")
    mock_resp2.usage_metadata = {"input_tokens": 400, "output_tokens": 100}

    mock_llm = MagicMock()
    mock_llm.bind_tools.return_value = mock_llm
    mock_llm.invoke.side_effect = [mock_resp1, mock_resp2]
    with patch("orchestrator.get_llm", return_value=mock_llm), \
         patch("orchestrator.execute_tool", return_value={}):
        result = orchestrate("生成文案", {})
    assert result["usage"]["input_tokens"] == 700
    assert result["usage"]["output_tokens"] == 150
