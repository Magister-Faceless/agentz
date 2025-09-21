"""
Backend Integration Package

This package handles the integration between the PyQt6 frontend
and the deepagents backend framework.
"""

from .agent_manager import AgentManager
from .stream_manager import StreamManager
from .file_manager import FileManager

__all__ = ["AgentManager", "StreamManager", "FileManager"]
