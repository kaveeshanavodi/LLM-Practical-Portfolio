#Small shared Ollama tool-calling loop for Lab 06, Parts A-D.

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_ollama import ChatOllama


def ask_agent(question, tools, instructions, history=None):
    llm = ChatOllama(model="llama3.2:3b", temperature=0, num_predict=180)
    agent = llm.bind_tools(tools)
    tool_map = {item.name: item for item in tools}

    messages = [SystemMessage(content=instructions)]
    if history:
        messages.extend(history)
    messages.append(HumanMessage(content=question))

    for _ in range(5):
        response = agent.invoke(messages)
        messages.append(response)
        if not response.tool_calls:
            return str(response.content)

        for call in response.tool_calls:
            name = call["name"]
            if name not in tool_map:
                result = "Unknown tool: " + name
            else:
                try:
                    result = tool_map[name].invoke(call["args"])
                except Exception as error:
                    result = "Tool error: " + str(error)
            print("Tool:", name, "| Result:", result)
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))

    return "The agent reached the tool-call limit. Please try a shorter request."


def chat_loop(title, tools, instructions, history_functions=None):
    
    print("\n" + title)
    print("Type 'exit' to stop.\n")

    while True:
        question = input("You: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue

        previous_messages = None
        verified_reply = None
        if history_functions:
            load_history, save_message = history_functions[:2]
            previous_messages = load_history()
            save_message("user", question)

            if len(history_functions) >= 3:
                verified_reply = history_functions[2](question)

        if verified_reply is not None:
            tool_name, tool_result, answer = verified_reply
            print("Tool:", tool_name, "| Result:", tool_result)
        else:
            try:
                answer = ask_agent(question, tools, instructions, previous_messages)
            except Exception as error:
                answer = "Agent error: " + str(error)

        print("Agent:", answer)
        if history_functions:
            save_message("assistant", answer)
