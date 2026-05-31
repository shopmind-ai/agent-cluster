import json
from langchain_core.messages import HumanMessage, ToolMessage
from config import get_llm
from tools import TOOLS
from executor import execute_tool
from utils.usage import zero, add

_MAX_ITERATIONS = 10


def orchestrate(task: str, context: dict) -> dict:
    llm = get_llm().bind_tools(TOOLS)

    content = task
    if context:
        content += f"\n\n附加上下文：{json.dumps(context, ensure_ascii=False)}"

    messages = [HumanMessage(content=content)]
    agents_called: list[str] = []
    steps: list[dict] = []
    usage = zero()
    final_text = "任务已执行，但达到最大迭代次数限制。"

    for _ in range(_MAX_ITERATIONS):
        response = llm.invoke(messages)
        usage = add(usage, response)
        messages.append(response)

        if not response.tool_calls:
            final_text = response.content if isinstance(response.content, str) else str(response.content)
            break

        tool_messages = []
        for tc in response.tool_calls:
            tool_name = tc["name"]
            tool_input = tc["args"]
            agents_called.append(tool_name)
            output = execute_tool(tool_name, tool_input)
            steps.append({"tool": tool_name, "input": tool_input, "output": output})
            tool_messages.append(ToolMessage(
                content=json.dumps(output, ensure_ascii=False),
                tool_call_id=tc["id"],
            ))

        messages.extend(tool_messages)

    return {
        "result":        final_text,
        "agents_called": list(dict.fromkeys(agents_called)),
        "steps":         steps,
        "usage":         usage,
    }
