"""
Agentz Frontend Package

This package contains the PyQt6-based desktop application for Agentz.
It provides a professional IDE-like interface for AI-powered research and analysis.

The frontend integrates with the deepagents backend framework to provide
real-time streaming of agent activities and a rich user experience.
"""

__version__ = "0.1.0"
__author__ = "Agentz Development Team"

from .main import main

__all__ = ["main"]
