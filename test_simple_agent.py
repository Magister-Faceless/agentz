#!/usr/bin/env python3
"""
Simple test to debug deepagents integration
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_simple_agent():
    """Test creating a simple agent."""
    print("🔧 Testing Simple Agent Creation...")
    print("=" * 50)

    # Load .env
    try:
        from dotenv import load_dotenv
        env_file = Path(__file__).parent / ".env"
        load_dotenv(env_file)
        print(f"✅ Loaded .env from: {env_file}")
    except Exception as e:
        print(f"❌ .env loading error: {e}")
        return

    # Test basic imports
    try:
        from deepagents.agent.graph import create_deep_agent
        from langchain_openai import ChatOpenAI
        print("✅ Imports successful")
    except Exception as e:
        print(f"❌ Import error: {e}")
        return

    # Test model creation
    try:
        api_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
        
        if not api_key:
            print("❌ No API key found")
            return
            
        model = ChatOpenAI(
            model="alibaba/tongyi-deepresearch-30b-a3b",
            api_key=api_key,
            base_url=base_url,
            temperature=0.7,
            max_tokens=1000  # Smaller for testing
        )
        print("✅ Model created successfully")
    except Exception as e:
        print(f"❌ Model creation error: {e}")
        return

    # Test agent creation
    try:
        agent = create_deep_agent(
            tools=[],  # No tools for simplicity
            instructions="You are a helpful AI assistant for testing.",
            model=model
        )
        print("✅ Agent created successfully")
        print(f"📋 Agent type: {type(agent)}")
    except Exception as e:
        print(f"❌ Agent creation error: {e}")
        import traceback
        traceback.print_exc()
        return

    # Test simple invocation
    try:
        result = agent.invoke({
            "messages": [{"role": "user", "content": "Hello, this is a test. Please respond with 'Test successful'."}]
        })
        print("✅ Agent invocation successful")
        
        if "messages" in result:
            for msg in result["messages"]:
                # Handle both dict and LangChain message objects
                if hasattr(msg, 'content'):
                    # LangChain message object
                    if hasattr(msg, 'type') and msg.type == "ai":
                        print(f"📝 Response: {msg.content[:100]}...")
                        break
                elif isinstance(msg, dict) and msg.get("role") == "assistant":
                    # Dict format
                    print(f"📝 Response: {msg.get('content', '')[:100]}...")
                    break
        else:
            print(f"📋 Result keys: {list(result.keys()) if isinstance(result, dict) else type(result)}")
            
    except Exception as e:
        print(f"❌ Agent invocation error: {e}")
        import traceback
        traceback.print_exc()
        return

    print("\n🎉 ALL TESTS PASSED!")

if __name__ == "__main__":
    test_simple_agent()
