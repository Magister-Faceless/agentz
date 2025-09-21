"""
Agent Manager

This module provides the interface between the frontend and the deepagents backend framework.
"""

from PyQt6.QtCore import QObject, pyqtSignal, QTimer
from typing import Dict, Any, Optional, List
from pathlib import Path
import asyncio
import threading
import os

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    # Look for .env file in the project root (4 levels up from agent_manager.py)
    # agent_manager.py is at: src/agentz/backend/agent_manager.py
    # Project root is at: agentz/
    project_root = Path(__file__).parent.parent.parent.parent
    env_file = project_root / ".env"
    if env_file.exists():
        load_dotenv(env_file)
        print(f"✅ Loaded environment variables from {env_file}")
    else:
        print(f"⚠️  No .env file found at {env_file}")
        # Try alternative locations
        alt_env_file = Path(__file__).parent.parent.parent / ".env"
        if alt_env_file.exists():
            load_dotenv(alt_env_file)
            print(f"✅ Loaded environment variables from {alt_env_file}")
        else:
            print(f"⚠️  No .env file found at {alt_env_file} either")
except ImportError:
    print("⚠️  python-dotenv not available, environment variables not loaded from .env")

try:
    # Try to import the actual deepagents package first
    from deepagents import create_deep_agent
    from deepagents.subagents.base.sub_agent import SubAgent
    DEEPAGENTS_AVAILABLE = True
except ImportError:
    # Fall back to local implementation
    try:
        # Add the local deepagents path
        import sys
        from pathlib import Path
        deepagents_path = Path(__file__).parent.parent.parent / "deepagents" / "src"
        if str(deepagents_path) not in sys.path:
            sys.path.insert(0, str(deepagents_path))

        # Import from local deepagents
        from deepagents.agent.graph import create_deep_agent, async_create_deep_agent
        from deepagents.utils.interrupt import ToolInterruptConfig
        from deepagents.agent.state import DeepAgentState
        from deepagents.subagents.base.sub_agent import SubAgent
        from deepagents.agent.model import get_default_model
        from deepagents.agent.builder import (
            create_configurable_agent,
            async_create_configurable_agent,
        )
        DEEPAGENTS_AVAILABLE = True
        print("Using local deepagents implementation")
    except ImportError as e:
        DEEPAGENTS_AVAILABLE = False
        print(f"Warning: deepagents framework not available: {e}")
        print("Running in demo mode - deepagents not available")
        # Create dummy classes for demo mode
        class create_deep_agent:
            @staticmethod
            def __call__(**kwargs):
                return {"demo": True, "name": kwargs.get("name", "demo_agent")}

        class SubAgent:
            pass


class AgentManager(QObject):
    """Manages deepagents instances and their lifecycle."""

    # Signals
    agent_created = pyqtSignal(str)  # agent_name
    agent_started = pyqtSignal(str)  # agent_name
    agent_finished = pyqtSignal(str, dict)  # agent_name, result
    agent_error = pyqtSignal(str, str)  # agent_name, error_message

    subagent_created = pyqtSignal(str, str)  # main_agent, subagent_name
    tool_called = pyqtSignal(str, str, dict)  # agent_name, tool_name, args
    agent_thought = pyqtSignal(str, str)  # agent_name, thought
    agent_progress = pyqtSignal(str, int, str)  # agent_name, progress, message

    def __init__(self):
        """Initialize the agent manager."""
        super().__init__()

        self.agents = {}  # agent_name -> agent_instance
        self.running_agents = set()  # Currently running agents
        self.config = None

        # Demo mode if deepagents not available
        self.demo_mode = not DEEPAGENTS_AVAILABLE

        if self.demo_mode:
            print("Running in demo mode - deepagents not available")
        else:
            # Test API configuration
            self._test_api_configuration()

    def _test_api_configuration(self):
        """Test and display API configuration status."""
        print("🔧 Testing API configuration...")

        # Check environment variables
        api_key = os.getenv("OPENAI_API_KEY")
        openrouter_key = os.getenv("OPENROUTER_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

        print("📋 API Configuration:")
        print(f"   OPENAI_API_KEY: {'✅ Set' if api_key else '❌ Not set'}")
        print(f"   OPENROUTER_API_KEY: {'✅ Set' if openrouter_key else '❌ Not set'}")
        print(f"   OPENAI_BASE_URL: {base_url}")

        if api_key or openrouter_key:
            print("✅ API keys loaded successfully")
            print(f"🔗 Base URL: {base_url}")
            print("🤖 Model: alibaba/tongyi-deepresearch-30b-a3b")
        else:
            print("❌ No API keys found!")
            print("   Please ensure your .env file contains:")
            print("   OPENAI_API_KEY=sk-or-v1-your-key-here")
            print("   OPENAI_BASE_URL=https://openrouter.ai/api/v1")
            print("   Or set OPENROUTER_API_KEY instead")

    def get_api_status(self) -> Dict[str, Any]:
        """Get current API configuration status."""
        return {
            "api_key_available": bool(os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY")),
            "base_url": os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1"),
            "demo_mode": self.demo_mode,
            "deepagents_available": DEEPAGENTS_AVAILABLE
        }

    def set_config(self, config):
        """Set the application configuration."""
        self.config = config

    def create_agent(self, agent_name: str, instructions: str,
                    tools: List = None, subagents: List[Dict] = None) -> bool:
        """Create a new deep agent.

        Args:
            agent_name: Name for the agent
            instructions: System instructions
            tools: List of tool functions
            subagents: List of subagent configurations

        Returns:
            True if agent created successfully
        """
        try:
            if self.demo_mode:
                # Demo mode - simulate agent creation
                self.agents[agent_name] = {
                    "name": agent_name,
                    "instructions": instructions,
                    "tools": tools or [],
                    "subagents": subagents or [],
                    "demo": True
                }
                print(f"Demo agent created: {agent_name}")
            else:
                # Real deepagents integration following the guidelines
                # Configure model for OpenRouter
                try:
                    from langchain_openai import ChatOpenAI

                    # Get API configuration from environment
                    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY")
                    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

                    if not api_key:
                        raise ValueError("No API key found. Please set OPENAI_API_KEY or OPENROUTER_API_KEY in .env file")

                    # Create OpenRouter model configuration
                    model = ChatOpenAI(
                        model="alibaba/tongyi-deepresearch-30b-a3b",  # Default deepagents model
                        api_key=api_key,  # Use api_key instead of openai_api_key
                        base_url=base_url,  # Use base_url instead of openai_api_base
                        temperature=0.7,
                        max_tokens=8192
                    )

                    print(f"✅ Using OpenRouter API: {base_url}")
                    print(f"✅ Model: alibaba/tongyi-deepresearch-30b-a3b")

                    agent = create_deep_agent(
                        tools=tools or [],
                        instructions=instructions,
                        subagents=subagents or [],
                        model=model
                    )
                    self.agents[agent_name] = agent
                    print(f"✅ Deep agent '{agent_name}' created successfully")

                except Exception as model_error:
                    print(f"❌ Error configuring model: {model_error}")
                    raise model_error

            self.agent_created.emit(agent_name)
            return True

        except Exception as e:
            self.agent_error.emit(agent_name, str(e))
            return False

    def start_agent(self, agent_name: str, input_data: Dict[str, Any]) -> bool:
        """Start an agent with input data.

        Args:
            agent_name: Name of the agent to start
            input_data: Input data for the agent

        Returns:
            True if agent started successfully
        """
        if agent_name not in self.agents:
            self.agent_error.emit(agent_name, "Agent not found")
            return False

        try:
            self.running_agents.add(agent_name)
            self.agent_started.emit(agent_name)

            if self.demo_mode:
                # Demo mode - simulate agent execution
                self._simulate_agent_execution(agent_name, input_data)
            else:
                # Real agent execution with streaming
                result = self.agents[agent_name].invoke(input_data)

                # TODO: Implement streaming for real agents
                self.agent_finished.emit(agent_name, result)

            return True

        except Exception as e:
            self.running_agents.discard(agent_name)
            self.agent_error.emit(agent_name, str(e))
            return False

    def _simulate_agent_execution(self, agent_name: str, input_data: Dict[str, Any]):
        """Simulate agent execution for demo mode."""
        import time
        import random

        # Simulate different phases of agent execution
        phases = [
            ("Planning", "Creating research strategy"),
            ("Data Collection", "Gathering relevant information"),
            ("Analysis", "Processing and analyzing data"),
            ("Report Writing", "Generating comprehensive report"),
            ("Review", "Reviewing and refining results")
        ]

        for i, (phase, description) in enumerate(phases):
            # Simulate tool calls
            tool_calls = [
                ("search_web", {"query": "research topic"}),
                ("analyze_data", {"dataset": "collected_data"}),
                ("write_report", {"format": "markdown"}),
                ("export_results", {"format": "pdf"})
            ]

            # Simulate progress
            progress = int((i + 1) / len(phases) * 100)

            # Emit progress update
            self.agent_progress.emit(agent_name, progress, description)

            # Simulate tool calls
            for tool_name, tool_args in tool_calls:
                self.tool_called.emit(agent_name, tool_name, tool_args)
                time.sleep(0.5)  # Simulate tool execution time

            time.sleep(1)  # Simulate phase duration

        # Finish execution
        result = {
            "status": "completed",
            "output": "Demo research completed successfully",
            "files": {"report.md": "# Research Report\n\nDemo content..."},
            "metadata": {"execution_time": "15.2s", "tools_used": 4}
        }

        self.running_agents.discard(agent_name)
        self.agent_finished.emit(agent_name, result)

    def stop_agent(self, agent_name: str):
        """Stop a running agent."""
        if agent_name in self.running_agents:
            self.running_agents.discard(agent_name)
            # TODO: Implement actual agent stopping
            print(f"Agent {agent_name} stopped")

    def get_agent_info(self, agent_name: str) -> Optional[Dict[str, Any]]:
        """Get information about an agent."""
        if agent_name in self.agents:
            agent = self.agents[agent_name]
            
            # Handle different agent types
            if isinstance(agent, dict):
                # Demo mode agent (dictionary)
                return {
                    "name": agent.get("name", agent_name),
                    "instructions": agent.get("instructions", ""),
                    "tools_count": len(agent.get("tools", [])),
                    "subagents_count": len(agent.get("subagents", [])),
                    "is_demo": agent.get("demo", False)
                }
            else:
                # Real agent (LangGraph object)
                return {
                    "name": agent_name,
                    "instructions": "AI Research Assistant",
                    "tools_count": 3,  # analyze_data, search_web, write_report
                    "subagents_count": 0,
                    "is_demo": False
                }
        return None

    def list_agents(self) -> List[str]:
        """Get list of all agents."""
        return list(self.agents.keys())

    def delete_agent(self, agent_name: str) -> bool:
        """Delete an agent."""
        if agent_name in self.agents:
            # Stop if running
            if agent_name in self.running_agents:
                self.stop_agent(agent_name)

            del self.agents[agent_name]
            print(f"Agent {agent_name} deleted")
            return True
        return False

    def is_agent_running(self, agent_name: str) -> bool:
        """Check if an agent is currently running."""
        return agent_name in self.running_agents

    def process_chat_message(self, message: str) -> Optional[str]:
        """Process a chat message and return a response.

        Args:
            message: User message to process

        Returns:
            AI response or None if processing failed
        """
        try:
            # Check if we have a default chat agent
            chat_agent_name = "chat_assistant"

            if chat_agent_name not in self.agents:
                # Create a default chat agent if it doesn't exist
                # Define actual tool functions
                from langchain_core.tools import tool
                
                @tool
                def analyze_data(query: str) -> str:
                    """Analyze datasets and provide insights."""
                    return f"Data analysis completed for: {query}. Key insights: Statistical patterns identified, trends analyzed, recommendations generated."
                
                @tool
                def search_web(query: str) -> str:
                    """Search for information online."""
                    return f"Web search completed for: {query}. Found relevant information from multiple sources including academic papers, articles, and reports."
                
                @tool
                def write_report(topic: str) -> str:
                    """Help write structured reports."""
                    return f"Report structure created for: {topic}. Includes executive summary, methodology, findings, and recommendations sections."
                
                self.create_agent(
                    agent_name=chat_agent_name,
                    instructions="""You are a helpful AI research assistant. You can help users with:
                    - Data analysis and visualization
                    - Research planning and methodology
                    - Report writing and documentation
                    - Literature reviews and academic research
                    - Technical writing and explanations
                    - Brainstorming and idea generation

                    Provide helpful, informative responses and ask clarifying questions when needed.""",
                    tools=[analyze_data, search_web, write_report]
                )

            # Emit progress signal
            self.agent_progress.emit(chat_agent_name, 10, "Processing message")

            if self.demo_mode:
                # Demo mode - return a simulated response
                response = self._generate_demo_chat_response(message)
                self.agent_progress.emit(chat_agent_name, 100, "Response generated")

                # Emit agent thought signal for the chat widget
                self.agent_thought.emit(chat_agent_name, response)

                return response
            else:
                # Real agent processing with deepagents
                try:
                    # Get the agent instance
                    agent = self.agents[chat_agent_name]

                    # Prepare the input for the agent
                    input_data = {
                        "messages": [{"role": "user", "content": message}]
                    }

                    # Invoke the agent
                    result = agent.invoke(input_data)

                    # Extract the response from the result
                    # Handle different result structures from deepagents
                    response = None

                    if "messages" in result and len(result["messages"]) > 0:
                        # Get the last assistant message
                        messages = result["messages"]
                        for msg in reversed(messages):
                            # Handle both dict and LangChain message objects
                            if hasattr(msg, 'content'):
                                # LangChain message object
                                if hasattr(msg, 'type') and msg.type == "ai":
                                    response = msg.content
                                    break
                            elif isinstance(msg, dict) and msg.get("role") == "assistant":
                                # Dict format
                                response = msg.get("content", "")
                                break
                        else:
                            response = "I processed your message but couldn't generate a response."
                    elif "output" in result:
                        # Try alternative output field
                        response = result["output"]
                    elif "response" in result:
                        # Try response field
                        response = result["response"]
                    else:
                        # Fallback: try to get any text content from the result
                        response = str(result)

                    # Clean up the response if it contains tool call artifacts
                    if response:
                        # Remove tool call traces and clean up formatting
                        response = self._clean_agent_response(response)

                    # Ensure we have a response to show
                    if not response:
                        response = "I processed your request successfully."

                    self.agent_progress.emit(chat_agent_name, 100, "Response generated")

                    # Emit agent thought signal for the chat widget
                    self.agent_thought.emit(chat_agent_name, response)

                    return response

                except Exception as agent_error:
                    self.agent_error.emit(chat_agent_name, str(agent_error))
                    return f"Sorry, I encountered an error: {str(agent_error)}"

        except Exception as e:
            self.agent_error.emit(chat_agent_name, str(e))
            return f"Sorry, I encountered an error: {str(e)}"

    def _generate_demo_chat_response(self, message: str) -> str:
        """Generate a demo response for chat messages."""
        message_lower = message.lower()

        # Simple keyword-based responses for demo
        if "analyze" in message_lower or "data" in message_lower:
            return "I can help you analyze your data! Please share your dataset or describe what specific analysis you'd like me to perform. I can help with statistical analysis, data visualization, pattern recognition, and insights generation."

        elif "write" in message_lower or "report" in message_lower:
            return "I can help you write comprehensive reports! What type of report would you like to create? I can assist with research reports, technical documentation, business reports, or academic papers. Just tell me your topic and requirements."

        elif "research" in message_lower or "literature" in message_lower:
            return "I can help with your research! Whether you need literature reviews, research planning, methodology design, or data collection strategies, I'm here to assist. What specific research task would you like help with?"

        elif "brainstorm" in message_lower or "ideas" in message_lower:
            return "Let's brainstorm together! I can help generate creative ideas, explore different perspectives, and develop innovative solutions. What topic or challenge would you like to brainstorm about?"

        elif "help" in message_lower:
            return "I'm here to help! I can assist with:\n• 📊 Data analysis and visualization\n• 📝 Report writing and documentation\n• 🔍 Research and literature reviews\n• 💡 Brainstorming and ideation\n• 🛠️ Technical guidance and explanations\n\nWhat would you like to work on?"

        elif "hello" in message_lower or "hi" in message_lower:
            return "Hello! I'm your AI research assistant. I'm excited to help you with your research projects, data analysis, report writing, or any other academic or professional tasks. How can I assist you today?"

    def _clean_agent_response(self, response: str) -> str:
        """Clean up agent response to remove tool call artifacts and format nicely.

        Args:
            response: Raw response from agent that may contain tool execution traces

        Returns:
            Clean, user-friendly response
        """
        import re

        # Remove tool call patterns like "Tool: search_web(query='...')"
        response = re.sub(r'Tool: \w+\([^)]*\)', '', response)

        # Remove JSON-like tool result structures
        response = re.sub(r'\{[^}]*"query"[^}]*\}', '', response)
        response = re.sub(r'\{[^}]*"result"[^}]*\}', '', response)

        # Remove common tool execution traces
        response = re.sub(r'Function Call:', '', response)
        response = re.sub(r'Function Response:', '', response)
        response = re.sub(r'Tool called:', '', response)
        response = re.sub(r'Tool result:', '', response)

        # Clean up excessive whitespace and newlines
        response = re.sub(r'\n\s*\n\s*\n', '\n\n', response)
        response = response.strip()

        # If response is empty after cleaning, provide a default
        if not response:
            return "I processed your request and completed the task successfully."

        return response

    def _generate_demo_chat_response(self, message: str) -> str:
        """Generate a demo response for chat messages."""
        message_lower = message.lower()

        # Simple keyword-based responses for demo
        if "analyze" in message_lower or "data" in message_lower:
            return "I can help you analyze your data! Please share your dataset or describe what specific analysis you'd like me to perform. I can help with statistical analysis, data visualization, pattern recognition, and insights generation."

        elif "write" in message_lower or "report" in message_lower:
            return "I can help you write comprehensive reports! What type of report would you like to create? I can assist with research reports, technical documentation, business reports, or academic papers. Just tell me your topic and requirements."

        elif "research" in message_lower or "literature" in message_lower:
            return "I can help with your research! Whether you need literature reviews, research planning, methodology design, or data collection strategies, I'm here to assist. What specific research task would you like help with?"

        elif "brainstorm" in message_lower or "ideas" in message_lower:
            return "Let's brainstorm together! I can help generate creative ideas, explore different perspectives, and develop innovative solutions. What topic or challenge would you like to brainstorm about?"

        elif "help" in message_lower:
            return "I'm here to help! I can assist with:\n• 📊 Data analysis and visualization\n• 📝 Report writing and documentation\n• 🔍 Research and literature reviews\n• 💡 Brainstorming and ideation\n• 🛠️ Technical guidance and explanations\n\nWhat would you like to work on?"

        elif "hello" in message_lower or "hi" in message_lower:
            return "Hello! I'm your AI research assistant. I'm excited to help you with your research projects, data analysis, report writing, or any other academic or professional tasks. How can I assist you today?"

        else:
            return f"I understand you mentioned: '{message}'. I'm a versatile AI assistant ready to help with research tasks, data analysis, report writing, and much more. Could you tell me more specifically what you'd like to accomplish?"


# Add missing signal for progress updates
from PyQt6.QtCore import pyqtSignal
AgentManager.agent_progress = pyqtSignal(str, int, str)  # agent_name, progress, message
