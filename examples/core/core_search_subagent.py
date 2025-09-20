import os
from dotenv import load_dotenv
from deepagents import create_deep_agent
from deepagents.tools.tools_core import core_search_works


def build_agent():
    """
    Build a main agent that delegates CORE searches to a dedicated subagent.

    - The main agent does NOT directly have the CORE tool.
    - The subagent "core_researcher" has the CORE tool and a focused prompt.
    - Delegation happens through the built-in task tool.
    """
    main_instructions = (
        "You are a helpful assistant. For literature search or CORE-related queries, "
        "delegate to the 'core_researcher' subagent using the task tool. "
        "Keep responses concise and return a brief summary of findings."
    )

    # Define a subagent that is specialized for CORE API search
    core_subagent = {
        "name": "core_researcher",
        "description": "Specialist for searching academic papers via CORE API and summarizing results.",
        "prompt": (
            "You are a specialized research assistant with access to the CORE API via the tool 'core_search_works'.\n"
            "- Always use 'core_search_works' to search the CORE index given a user query.\n"
            "- Favor queries that filter for recent years and availability of full text when asked.\n"
            "- Return a concise list (top 5-10) with: title, year, authors (short), DOI or URL if available.\n"
            "- If no results are found, say so briefly.\n"
        ),
        # Restrict the subagent's tools to only the CORE search tool by name
        "tools": ["core_search_works"],
        # Optional: provide a per-subagent model config as a dict (provider-specific). Omitted to use default.
        # "model": {"model": "gpt-4o-mini", "temperature": 0.1},
    }

    # Pass the CORE tool to the system so it can be wired into the subagent.
    # Prevent the main agent from using it directly by setting main_agent_tools=[]
    agent = create_deep_agent(
        tools=[core_search_works],
        instructions=main_instructions,
        subagents=[core_subagent],
        main_agent_tools=[],  # ensures only the subagent can use core_search_works
        # builtin_tools left as default so task tool and file/todo tools are present
    )

    return agent


def main():
    load_dotenv()

    agent = build_agent()

    user_query = (
        "Find recent (>=2023) works about retrieval augmented generation (RAG) in legal document analysis "
        "that have full text available."
    )

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": user_query}
        ]
    })

    # Print the final assistant message or full result
    if isinstance(result, dict) and "messages" in result and result["messages"]:
        msg = result["messages"][-1]
        try:
            msg.pretty_print()
        except Exception:
            print(msg)
    else:
        print(result)


if __name__ == "__main__":
    main()
