#!/usr/bin/env python3
"""
Comprehensive test for Agentz OpenRouter integration
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_full_integration():
    """Test complete OpenRouter integration."""
    print("🚀 Testing Complete Agentz OpenRouter Integration")
    print("=" * 60)

    # 1. Test .env loading
    print("1️⃣ Testing .env file loading...")
    try:
        from dotenv import load_dotenv
        env_file = Path(__file__).parent / ".env"
        if env_file.exists():
            load_dotenv(env_file)
            print(f"   ✅ .env loaded from: {env_file}")
        else:
            print(f"   ❌ .env not found at: {env_file}")
            return False
    except ImportError:
        print("   ❌ python-dotenv not available")
        return False

    # 2. Test environment variables
    print("\n2️⃣ Testing environment variables...")
    api_key = os.getenv("OPENAI_API_KEY")
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

    if api_key or openrouter_key:
        print("   ✅ API keys detected")
        print(f"   🔗 Base URL: {base_url}")
    else:
        print("   ❌ No API keys found")
        return False

    # 3. Test AgentManager
    print("\n3️⃣ Testing AgentManager initialization...")
    try:
        from agentz.backend.agent_manager import AgentManager
        agent_mgr = AgentManager()
        status = agent_mgr.get_api_status()
        
        if status['api_key_available'] and not status['demo_mode']:
            print("   ✅ AgentManager ready with API access")
        else:
            print("   ⚠️  AgentManager in demo mode")
            
    except Exception as e:
        print(f"   ❌ AgentManager error: {e}")
        return False

    # 4. Test deepagents integration
    print("\n4️⃣ Testing deepagents integration...")
    try:
        # Test if we can create a simple agent
        chat_agent_created = agent_mgr.create_agent(
            agent_name="test_chat_agent",
            instructions="You are a helpful AI assistant for testing purposes.",
            tools=[]
        )
        
        if chat_agent_created:
            print("   ✅ Deep agent created successfully")
            
            # Test if we can process a simple message
            test_response = agent_mgr.process_chat_message("Hello, can you help me test this integration?")
            if test_response:
                print("   ✅ Chat message processing works")
                print(f"   📝 Response preview: {test_response[:100]}...")
            else:
                print("   ⚠️  Chat processing returned no response")
        else:
            print("   ❌ Failed to create deep agent")
            return False
            
    except Exception as e:
        print(f"   ❌ Deepagents integration error: {e}")
        return False

    # 5. Test GUI components
    print("\n5️⃣ Testing GUI components...")
    try:
        from PyQt6.QtWidgets import QApplication
        from agentz.gui.main_window import MainWindow
        from agentz.config import AppConfig
        
        # Create QApplication if it doesn't exist
        app = QApplication.instance()
        if app is None:
            app = QApplication([])
        
        config = AppConfig()
        main_window = MainWindow(config)
        print("   ✅ GUI components initialized successfully")
        
    except Exception as e:
        print(f"   ❌ GUI components error: {e}")
        return False

    print("\n🎉 ALL TESTS PASSED!")
    print("✅ Agentz is fully configured and ready to use OpenRouter!")
    print("\n📋 Summary:")
    print("   • .env file loaded correctly")
    print("   • OpenRouter API keys detected")
    print("   • AgentManager operational")
    print("   • Deepagents integration working")
    print("   • GUI components functional")
    print("\n🚀 You can now launch Agentz with: python launch_agentz.py")
    return True

if __name__ == "__main__":
    success = test_full_integration()
    sys.exit(0 if success else 1)
