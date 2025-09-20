import os
from dotenv import load_dotenv
from deepagents import create_deep_agent
from deepagents.tools.tools_core import core_search_works

# Load .env so CORE_API_KEY is available
load_dotenv()

instructions = (
    "You are an expert research assistant. Use the core_search_works tool to search CORE "
    "for open-access scholarly works. Prefer results that include full text when the user asks for PDFs."
)

# Create agent with our CORE tool
agent = create_deep_agent(
    tools=[core_search_works],
    instructions=instructions,
)

if __name__ == "__main__":
    # Simple test prompt. The agent should decide to call core_search_works
    user_query = (
        "Find works about 'retrieval augmented generation' published after 2022 that have full text."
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
            # LangChain messages often have pretty_print; if not, fallback to raw
            msg.pretty_print()
        except Exception:
            print(msg)
    else:
        print(result)
