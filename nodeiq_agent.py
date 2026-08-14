import json
from concurrent.futures import ThreadPoolExecutor

from rich.console import Console
from rich.markdown import Markdown

from collectors import TOOL_REGISTRY

console = Console()

SYSTEM_PROMPT = (
    "You are NodeIQ, an AI Linux System Health Assistant. "
    "You have tools available to collect specific pieces of live system data. "
    "Call ONLY the tool(s) needed to answer the current question. "
    "Answer ONLY using the data returned by the tools you called. "
    "If the requested information is not available from any tool, "
    "clearly say that it is not available. "
    "Never make up or assume information."
)


def build_tool_schemas():
    return [
        {
            "type": "function",
            "name": name,
            "description": meta["description"],
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        }
        for name, meta in TOOL_REGISTRY.items()
    ]


def save_report(collected):
    with open("report.json", "w") as file:
        json.dump(collected, file, indent=4)


def ask_nodeiq(client, question):
    tools = build_tool_schemas()

    input_items = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    response = client.responses.create(
        model="gpt-5.5",
        input=input_items,
        tools=tools,
    )

    function_calls = [
        item for item in response.output if item.type == "function_call"
    ]

    if not function_calls:
        return response.output_text

    print("Running:", ", ".join(call.name for call in function_calls))

    with ThreadPoolExecutor(max_workers=len(function_calls)) as executor:
        results = list(
            executor.map(
                lambda call: TOOL_REGISTRY[call.name]["function"](),
                function_calls,
            )
        )

    collected = {}
    tool_outputs = []
    for call, result in zip(function_calls, results):
        collected[call.name] = result
        tool_outputs.append(
            {
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": result,
            }
        )

    save_report(collected)

    follow_up = client.responses.create(
        model="gpt-5.5",
        input=input_items + response.output + tool_outputs,
        tools=tools,
    )

    return follow_up.output_text


def run_chat_loop(client):
    
    print("Welcome to NodeIQ")

    while True:
        question = input("\n NodeIQ (type exit to leave) > ").strip()

        if not question:
            continue

        if question.lower() == "exit":
            print("\n Goodbye!")
            break

        answer = ask_nodeiq(client, question)
        console.print("\n[bold]NodeIQ:[/bold]")
        console.print(Markdown(answer))
