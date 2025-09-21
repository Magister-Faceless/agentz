#!/usr/bin/env python3
"""
Quick test to verify API key loading
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_env_loading():
    """Test environment variable loading."""
    print("🔧 Testing .env file loading...")
    print("=" * 50)

    # Test direct .env loading
    try:
        from dotenv import load_dotenv
        env_file = Path(__file__).parent / ".env"
        print(f"Looking for .env at: {env_file}")
        
        if env_file.exists():
            load_dotenv(env_file)
            print(f"✅ Found and loaded .env file")
        else:
            print(f"❌ .env file not found")
            return
    except ImportError:
        print("❌ python-dotenv not available")
        return

    # Check environment variables
    api_key = os.getenv("OPENAI_API_KEY")
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

    print("\n📋 Environment Variables:")
    print(f"   OPENAI_API_KEY: {'✅ Set' if api_key else '❌ Not set'}")
    print(f"   OPENROUTER_API_KEY: {'✅ Set' if openrouter_key else '❌ Not set'}")
    print(f"   OPENAI_BASE_URL: {base_url}")

    if api_key:
        print(f"   API Key (first 20 chars): {api_key[:20]}...")
    if openrouter_key:
        print(f"   OpenRouter Key (first 20 chars): {openrouter_key[:20]}...")

    # Test AgentManager
    try:
        from agentz.backend.agent_manager import AgentManager
        print("\n🧪 Testing AgentManager...")
        agent_mgr = AgentManager()
        status = agent_mgr.get_api_status()
        
        print("📊 AgentManager Status:")
        print(f"   API Available: {'✅ Yes' if status['api_key_available'] else '❌ No'}")
        print(f"   Demo Mode: {'✅ Yes' if status['demo_mode'] else '❌ No'}")
        print(f"   DeepAgents Available: {'✅ Yes' if status['deepagents_available'] else '❌ No'}")
        
        if status['api_key_available']:
            print("\n🎉 SUCCESS: API keys loaded and detected!")
        else:
            print("\n❌ FAILED: API keys not detected by AgentManager")
            
    except Exception as e:
        print(f"❌ Error testing AgentManager: {e}")

if __name__ == "__main__":
    test_env_loading()
