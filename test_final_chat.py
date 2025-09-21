#!/usr/bin/env python3
"""
Final comprehensive test for Agentz chat functionality
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_complete_chat_flow():
    """Test complete chat flow with multiple messages."""
    print("🚀 Testing Complete Agentz Chat Flow")
    print("=" * 60)

    # Load .env
    try:
        from dotenv import load_dotenv
        env_file = Path(__file__).parent / ".env"
        load_dotenv(env_file)
        print("✅ Environment loaded")
    except Exception as e:
        print(f"❌ .env loading error: {e}")
        return False

    # Test AgentManager
    try:
        from agentz.backend.agent_manager import AgentManager
        agent_mgr = AgentManager()
        print("✅ AgentManager initialized")
        
        # Test different types of messages
        test_messages = [
            "Hello, can you help me with data analysis?",
            "I need to write a research report about AI trends.",
            "Can you search for information about machine learning?",
            "What tools do you have available?",
            "Thank you for your help!"
        ]
        
        print("\n📝 Testing chat conversations:")
        print("-" * 40)
        
        for i, message in enumerate(test_messages, 1):
            print(f"\n{i}. User: {message}")
            
            try:
                response = agent_mgr.process_chat_message(message)
                if response:
                    print(f"   🤖 AI: {response[:150]}{'...' if len(response) > 150 else ''}")
                else:
                    print("   ❌ No response received")
                    return False
            except Exception as e:
                print(f"   ❌ Error: {e}")
                return False
        
        print("\n✅ All chat messages processed successfully!")
        
        # Test agent status
        status = agent_mgr.get_api_status()
        print(f"\n📊 Final Status:")
        print(f"   API Available: {'✅ Yes' if status['api_key_available'] else '❌ No'}")
        print(f"   Demo Mode: {'❌ No' if not status['demo_mode'] else '✅ Yes'}")
        print(f"   DeepAgents: {'✅ Available' if status['deepagents_available'] else '❌ Not Available'}")
        
        # Test agent info
        agents = agent_mgr.list_agents()
        print(f"\n🤖 Active Agents: {len(agents)}")
        for agent_name in agents:
            info = agent_mgr.get_agent_info(agent_name)
            if info:
                print(f"   • {agent_name}: {info['tools_count']} tools, Demo: {info['is_demo']}")
        
        return True
        
    except Exception as e:
        print(f"❌ AgentManager error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function."""
    success = test_complete_chat_flow()
    
    if success:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ Agentz chat functionality is working perfectly!")
        print("\n🚀 Ready to use:")
        print("   1. Launch: python launch_agentz.py")
        print("   2. Type messages in the AI Assistant panel")
        print("   3. Click Send or press Enter")
        print("   4. Get real AI responses from OpenRouter!")
    else:
        print("\n❌ TESTS FAILED!")
        print("Please check the error messages above.")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
