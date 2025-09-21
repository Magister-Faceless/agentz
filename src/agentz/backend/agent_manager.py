"""
Agent Manager

This module provides the interface between the frontend and the deepagents backend framework.
"""

from PyQt6.QtCore import QObject, pyqtSignal, QTimer
from typing import Dict, Any, Optional, List
from pathlib import Path
import asyncio
import threading

try:
    from deepagents import create_deep_agent
    from deepagents.subagents.base.sub_agent import SubAgent
    DEEPAGENTS_AVAILABLE = True
except ImportError:
    DEEPAGENTS_AVAILABLE = False
    print("Warning: deepagents framework not available. Running in demo mode.")


class AgentManager(QObject):
    """Manages deepagents instances and their lifecycle."""

    # Signals
    agent_created = pyqtSignal(str)  # agent_name
    agent_started = pyqtSignal(str)  # agent_name
    agent_finished = pyqtSignal(str, dict)  # agent_name, result
    agent_error = pyqtSignal(str, str)  # agent_name, error_message

    subagent_created = pyqtSignal(str, str)  # main_agent, subagent_name
    tool_called = pyqtSignal(str, str, dict)  # agent_name, tool_name, args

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
                # Real deepagents integration
                agent = create_deep_agent(
                    tools=tools or [],
                    instructions=instructions,
                    subagents=subagents or []
                )
                self.agents[agent_name] = agent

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
            return {
                "name": agent.get("name", agent_name),
                "instructions": agent.get("instructions", ""),
                "tools_count": len(agent.get("tools", [])),
                "subagents_count": len(agent.get("subagents", [])),
                "is_demo": agent.get("demo", False)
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

# Add missing signal for progress updates
from PyQt6.QtCore import pyqtSignal
AgentManager.agent_progress = pyqtSignal(str, int, str)  # agent_name, progress, message
