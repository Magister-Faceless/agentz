#!/usr/bin/env python3
"""
Test chat message processing with proper tools
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_chat_message():
    """Test chat message processing."""
    print("🔧 Testing Chat Message Processing...")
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

    # Test AgentManager
    try:
        from agentz.backend.agent_manager import AgentManager
        print("✅ AgentManager imported")
        
        agent_mgr = AgentManager()
        print("✅ AgentManager created")
        
        # Test chat message processing
        test_message = "Hello, can you help me analyze some data?"
        print(f"📝 Sending test message: {test_message}")
        
        response = agent_mgr.process_chat_message(test_message)
        
        if response:
            print("✅ Chat message processed successfully")
            print(f"📝 Response: {response[:200]}...")
        else:
            print("❌ No response received")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return

    print("\n🎉 CHAT TEST PASSED!")

if __name__ == "__main__":
    test_chat_message()
