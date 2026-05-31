def test_tools_list_has_six_entries():
    from tools import TOOLS
    assert len(TOOLS) == 6


def test_each_tool_has_required_fields():
    from tools import TOOLS
    for tool in TOOLS:
        assert "name" in tool
        assert "description" in tool
        assert "input_schema" in tool
        assert "type" in tool["input_schema"]
        assert "properties" in tool["input_schema"]


def test_tool_names_match_agent_keys():
    from tools import TOOLS
    from config import AGENT_URLS
    tool_names = {t["name"] for t in TOOLS}
    agent_keys = set(AGENT_URLS.keys())
    assert tool_names == agent_keys


def test_social_media_tool_has_platform_enum():
    from tools import TOOLS
    social = next(t for t in TOOLS if t["name"] == "social_media")
    platform_prop = social["input_schema"]["properties"]["platform"]
    assert "enum" in platform_prop
    assert "xiaohongshu" in platform_prop["enum"]
