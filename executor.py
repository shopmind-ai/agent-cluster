import httpx
from config import AGENT_URLS


def _build_payload(tool_name: str, tool_input: dict) -> dict:
    if tool_name == "data_cleaning":
        return {"data": tool_input.get("data", []), "data_type": tool_input.get("data_type", "products")}
    elif tool_name == "customer_service":
        return {"message": tool_input.get("message", ""), "customer_id": tool_input.get("customer_id", "1")}
    elif tool_name == "media_library_search":
        return {"action": "search", "query": tool_input.get("query", ""), "limit": tool_input.get("limit", 3)}
    elif tool_name == "social_media":
        return {"product_name": tool_input.get("product_name", ""), "platform": tool_input.get("platform", "xiaohongshu"),
                "tone": tool_input.get("tone", "种草"), "key_features": tool_input.get("key_features", [])}
    elif tool_name == "live_clip":
        return {"video_url": tool_input.get("video_url", ""), "max_clips": tool_input.get("max_clips", 3),
                "clip_duration": tool_input.get("clip_duration", 30)}
    elif tool_name == "sales_training":
        return {"action": "start", "product_name": tool_input.get("product_name", ""),
                "scenario": tool_input.get("scenario", "product_intro"),
                "customer_type": tool_input.get("customer_type", "hesitant")}
    return tool_input


def execute_tool(tool_name: str, tool_input: dict) -> dict:
    url = AGENT_URLS.get(tool_name)
    if not url:
        return {"error": f"Unknown tool: {tool_name}"}
    payload = _build_payload(tool_name, tool_input)
    try:
        with httpx.Client(timeout=60.0) as client:
            resp = client.post(f"{url}/invoke", json=payload)
            if resp.status_code == 200:
                return resp.json()
            return {"error": f"Agent returned HTTP {resp.status_code}"}
    except Exception as e:
        return {"error": str(e)}
