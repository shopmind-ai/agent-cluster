from unittest.mock import patch, MagicMock


def test_execute_social_media_sends_correct_payload():
    from executor import execute_tool
    with patch("executor.httpx.Client") as mock_cls:
        mock_client = MagicMock()
        mock_client.__enter__ = MagicMock(return_value=mock_client)
        mock_client.__exit__ = MagicMock(return_value=False)
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {"title": "好鞋", "content": "...", "hashtags": []}
        mock_client.post.return_value = mock_resp
        mock_cls.return_value = mock_client
        result = execute_tool("social_media", {"product_name": "跑步鞋", "platform": "xiaohongshu", "tone": "种草"})
    assert result["title"] == "好鞋"
    call_json = mock_client.post.call_args[1]["json"]
    assert call_json["product_name"] == "跑步鞋"


def test_execute_media_library_search_sends_action():
    from executor import execute_tool
    with patch("executor.httpx.Client") as mock_cls:
        mock_client = MagicMock()
        mock_client.__enter__ = MagicMock(return_value=mock_client)
        mock_client.__exit__ = MagicMock(return_value=False)
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {"results": []}
        mock_client.post.return_value = mock_resp
        mock_cls.return_value = mock_client
        execute_tool("media_library_search", {"query": "红色跑鞋", "limit": 3})
    call_json = mock_client.post.call_args[1]["json"]
    assert call_json["action"] == "search"
    assert call_json["query"] == "红色跑鞋"


def test_execute_unknown_tool_returns_error():
    from executor import execute_tool
    result = execute_tool("nonexistent_tool", {})
    assert "error" in result


def test_execute_handles_agent_service_down():
    from executor import execute_tool
    with patch("executor.httpx.Client") as mock_cls:
        mock_client = MagicMock()
        mock_client.__enter__ = MagicMock(return_value=mock_client)
        mock_client.__exit__ = MagicMock(return_value=False)
        mock_client.post.side_effect = Exception("connection refused")
        mock_cls.return_value = mock_client
        result = execute_tool("customer_service", {"message": "你好"})
    assert "error" in result
