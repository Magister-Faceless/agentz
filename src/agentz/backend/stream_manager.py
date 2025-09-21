"""
Stream Manager

This module handles real-time streaming of agent activities to the frontend.
"""

from PyQt6.QtCore import QObject, pyqtSignal, QTimer, QThread
from typing import Dict, Any, Optional, Callable
import time
import json


class StreamManager(QObject):
    """Manages real-time streaming of agent activities to the UI."""

    # Signals for different types of stream data
    agent_thought = pyqtSignal(str, str)  # agent_name, thought
    tool_call = pyqtSignal(str, str, dict)  # agent_name, tool_name, args
    subagent_call = pyqtSignal(str, str, str)  # main_agent, subagent_name, description
    progress_update = pyqtSignal(str, int, str)  # agent_name, progress, message
    result_update = pyqtSignal(str, dict)  # agent_name, result

    def __init__(self):
        """Initialize the stream manager."""
        super().__init__()

        self.streaming_agents = set()  # Agents currently streaming
        self.stream_buffers = {}  # agent_name -> buffer of messages
        self.update_timer = QTimer(self)
        self.update_timer.timeout.connect(self._process_buffers)

        # Start update timer (updates every 100ms)
        self.update_timer.start(100)

    def start_streaming(self, agent_name: str):
        """Start streaming for an agent."""
        self.streaming_agents.add(agent_name)
        self.stream_buffers[agent_name] = []

        # Emit initial streaming start message
        self.agent_thought.emit(agent_name, f"Started streaming for agent: {agent_name}")

    def stop_streaming(self, agent_name: str):
        """Stop streaming for an agent."""
        if agent_name in self.streaming_agents:
            self.streaming_agents.discard(agent_name)

            # Emit final streaming message
            self.agent_thought.emit(agent_name, f"Stopped streaming for agent: {agent_name}")

            # Clean up buffer
            if agent_name in self.stream_buffers:
                del self.stream_buffers[agent_name]

    def add_agent_thought(self, agent_name: str, thought: str):
        """Add an agent thought to the stream."""
        if agent_name in self.streaming_agents:
            self.stream_buffers[agent_name].append({
                "type": "thought",
                "content": thought,
                "timestamp": time.time()
            })

    def add_tool_call(self, agent_name: str, tool_name: str, args: Dict[str, Any]):
        """Add a tool call to the stream."""
        if agent_name in self.streaming_agents:
            self.stream_buffers[agent_name].append({
                "type": "tool_call",
                "tool_name": tool_name,
                "args": args,
                "timestamp": time.time()
            })

    def add_subagent_call(self, main_agent: str, subagent_name: str, description: str):
        """Add a subagent call to the stream."""
        if main_agent in self.streaming_agents:
            self.stream_buffers[main_agent].append({
                "type": "subagent_call",
                "subagent_name": subagent_name,
                "description": description,
                "timestamp": time.time()
            })

    def add_progress_update(self, agent_name: str, progress: int, message: str):
        """Add a progress update to the stream."""
        if agent_name in self.streaming_agents:
            self.stream_buffers[agent_name].append({
                "type": "progress",
                "progress": progress,
                "message": message,
                "timestamp": time.time()
            })

    def add_result_update(self, agent_name: str, result: Dict[str, Any]):
        """Add a result update to the stream."""
        if agent_name in self.streaming_agents:
            self.stream_buffers[agent_name].append({
                "type": "result",
                "result": result,
                "timestamp": time.time()
            })

    def _process_buffers(self):
        """Process stream buffers and emit signals."""
        for agent_name in list(self.streaming_agents):
            if agent_name in self.stream_buffers:
                buffer = self.stream_buffers[agent_name]

                # Process all items in buffer
                while buffer:
                    item = buffer.pop(0)

                    # Emit appropriate signal based on item type
                    if item["type"] == "thought":
                        self.agent_thought.emit(agent_name, item["content"])
                    elif item["type"] == "tool_call":
                        self.tool_call.emit(agent_name, item["tool_name"], item["args"])
                    elif item["type"] == "subagent_call":
                        self.subagent_call.emit(
                            agent_name,
                            item["subagent_name"],
                            item["description"]
                        )
                    elif item["type"] == "progress":
                        self.progress_update.emit(
                            agent_name,
                            item["progress"],
                            item["message"]
                        )
                    elif item["type"] == "result":
                        self.result_update.emit(agent_name, item["result"])

    def get_streaming_agents(self) -> list:
        """Get list of agents currently streaming."""
        return list(self.streaming_agents)

    def is_streaming(self, agent_name: str) -> bool:
        """Check if an agent is currently streaming."""
        return agent_name in self.streaming_agents

    def clear_buffer(self, agent_name: str):
        """Clear the stream buffer for an agent."""
        if agent_name in self.stream_buffers:
            self.stream_buffers[agent_name].clear()

    def export_stream(self, agent_name: str, file_path: str):
        """Export the stream data for an agent to a file."""
        if agent_name not in self.stream_buffers:
            return False

        try:
            with open(file_path, 'w') as f:
                f.write(f"Agent Stream Export: {agent_name}\n")
                f.write("=" * 50 + "\n\n")

                for item in self.stream_buffers[agent_name]:
                    timestamp = time.strftime(
                        "%H:%M:%S",
                        time.localtime(item["timestamp"])
                    )
                    f.write(f"[{timestamp}] {item['type'].upper()}: ")
                    f.write(f"{item.get('content', item.get('message', str(item)))}\n")

                f.write(f"\nExport completed at {time.strftime('%Y-%m-%d %H:%M:%S')}\n")

            return True

        except Exception as e:
            print(f"Error exporting stream: {e}")
            return False

    def get_statistics(self, agent_name: str) -> Dict[str, Any]:
        """Get statistics for an agent's stream."""
        if agent_name not in self.stream_buffers:
            return {}

        buffer = self.stream_buffers[agent_name]
        stats = {
            "total_entries": len(buffer),
            "thoughts": 0,
            "tool_calls": 0,
            "subagent_calls": 0,
            "progress_updates": 0,
            "results": 0
        }

        for item in buffer:
            item_type = item.get("type", "unknown")
            if item_type in stats:
                stats[item_type] += 1

        return stats

    def simulate_activity(self, agent_name: str, activity_type: str = "mixed"):
        """Simulate agent activity for testing."""
        if agent_name not in self.streaming_agents:
            self.start_streaming(agent_name)

        import random

        activities = {
            "planning": [
                "Creating research strategy",
                "Analyzing requirements",
                "Planning data collection approach",
                "Designing analysis methodology"
            ],
            "research": [
                "Searching academic databases",
                "Reviewing research papers",
                "Collecting relevant data",
                "Organizing research materials"
            ],
            "analysis": [
                "Processing collected data",
                "Running statistical analysis",
                "Identifying key patterns",
                "Generating insights"
            ],
            "writing": [
                "Drafting research report",
                "Formatting findings",
                "Creating visualizations",
                "Reviewing and editing"
            ]
        }

        if activity_type == "mixed":
            # Random activity type
            activity_types = list(activities.keys())
            activity_type = random.choice(activity_types)

        if activity_type in activities:
            message = random.choice(activities[activity_type])
            self.add_agent_thought(agent_name, message)

            # Sometimes add tool calls
            if random.random() < 0.3:
                tool_name = random.choice(["search_web", "analyze_data", "write_report"])
                self.add_tool_call(agent_name, tool_name, {"test": True})

    def start_demo_streaming(self, agent_name: str):
        """Start a demo streaming session."""
        self.start_streaming(agent_name)

        # Simulate continuous activity
        def demo_activity():
            if self.is_streaming(agent_name):
                self.simulate_activity(agent_name)
                QTimer.singleShot(2000, demo_activity)  # Continue every 2 seconds

        demo_activity()
