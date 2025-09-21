#!/usr/bin/env python3
"""
Test OpenRouter API configuration
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_api_config():
    """Test API configuration loading."""
    print("🔧 Testing OpenRouter API Configuration...")
    print("=" * 50)

    # Test .env loading
    try:
        from dotenv import load_dotenv
        env_file = Path(__file__).parent / ".env"
        if env_file.exists():
            load_dotenv(env_file)
            print(f"✅ Loaded .env from: {env_file}")
        else:
            print(f"⚠️  No .env file found at: {env_file}")
    except ImportError:
        print("⚠️  python-dotenv not available")

    # Check environment variables
    api_key = os.getenv("OPENAI_API_KEY")
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

    print("\n📋 Current Configuration:")
    print(f"   OPENAI_API_KEY: {'✅ Set' if api_key else '❌ Not set'}")
    print(f"   OPENROUTER_API_KEY: {'✅ Set' if openrouter_key else '❌ Not set'}")
    print(f"   OPENAI_BASE_URL: {base_url}")

    if api_key or openrouter_key:
        print("\n✅ API keys loaded successfully!")
        print(f"🔗 Base URL: {base_url}")
        print("🤖 Model: alibaba/tongyi-deepresearch-30b-a3b")

        # Test AgentManager initialization
        try:
            from agentz.backend.agent_manager import AgentManager
            print("\n🧪 Testing AgentManager...")
            agent_mgr = AgentManager()
            status = agent_mgr.get_api_status()

            print("📊 AgentManager Status:")
            print(f"   API Available: {'✅ Yes' if status['api_key_available'] else '❌ No'}")
            print(f"   Demo Mode: {'✅ Yes' if status['demo_mode'] else '❌ No'}")
            print(f"   DeepAgents Available: {'✅ Yes' if status['deepagents_available'] else '❌ No'}")

            if status['api_key_available'] and not status['demo_mode']:
                print("\n🎉 SUCCESS: Ready to use OpenRouter API!")
            else:
                print("\n⚠️  WARNING: Running in demo mode")
        except Exception as e:
            print(f"❌ Error testing AgentManager: {e}")
    else:
        print("\n❌ No API keys found!")
        print("Please ensure your .env file contains:")
        print("   OPENAI_API_KEY=sk-or-v1-your-key-here")
        print("   OPENROUTER_API_KEY=sk-or-v1-your-key-here")
        print("   OPENAI_BASE_URL=https://openrouter.ai/api/v1")

if __name__ == "__main__":
    test_api_config()
