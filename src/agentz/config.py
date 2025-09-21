"""
Agentz Application Configuration

This module handles all configuration for the Agentz application,
including UI settings, backend connections, and user preferences.
"""

import os
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass

@dataclass
class UIConfig:
    """UI configuration settings."""

    # Window settings
    window_title: str = "Agentz - Intelligent Research IDE"
    window_width: int = 1400
    window_height: int = 900
    min_width: int = 1000
    min_height: int = 700

    # Panel proportions
    file_explorer_width_ratio: float = 0.20  # 20% of width
    editor_width_ratio: float = 0.50         # 50% of width
    chat_width_ratio: float = 0.30          # 30% of width
    stream_height_ratio: float = 0.20       # 20% of height

    # Styling
    theme: str = "default"  # default, dark, light
    font_family: str = "Segoe UI"
    font_size: int = 10

    # Behavior
    auto_save_interval: int = 30  # seconds
    max_recent_files: int = 10
    enable_animations: bool = True

@dataclass
class BackendConfig:
    """Backend integration configuration."""

    # DeepAgents settings
    default_model: str = "openai/gpt-4"
    max_tokens: int = 8192
    temperature: float = 0.7

    # Streaming settings
    stream_update_interval: float = 0.1  # seconds
    max_stream_buffer: int = 1000

    # Agent settings
    max_concurrent_agents: int = 3
    agent_timeout: int = 300  # seconds

    # File system settings
    workspace_root: Optional[Path] = None
    max_file_size: int = 50 * 1024 * 1024  # 50MB
    allowed_extensions: list = None

@dataclass
class AppConfig:
    """Main application configuration."""

    # Paths
    config_dir: Path
    workspace_dir: Path
    cache_dir: Path
    logs_dir: Path

    # Components
    ui: UIConfig
    backend: BackendConfig

    def __init__(self):
        """Initialize configuration with default values."""
        # Set up paths
        home_dir = Path.home()
        app_dir = home_dir / ".agentz"

        self.config_dir = app_dir / "config"
        self.workspace_dir = app_dir / "workspaces"
        self.cache_dir = app_dir / "cache"
        self.logs_dir = app_dir / "logs"

        # Create directories
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.workspace_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)

        # Initialize component configs
        self.ui = UIConfig()
        self.backend = BackendConfig()

        # Set default allowed extensions if not specified
        if self.backend.allowed_extensions is None:
            self.backend.allowed_extensions = [
                '.txt', '.md', '.py', '.js', '.html', '.css', '.json',
                '.xml', '.csv', '.xlsx', '.docx', '.pdf', '.tex'
            ]

    def load_from_file(self, config_file: Path) -> None:
        """Load configuration from file."""
        if not config_file.exists():
            return

        import json
        try:
            with open(config_file, 'r') as f:
                data = json.load(f)

            # Update UI config
            if 'ui' in data:
                ui_data = data['ui']
                for key, value in ui_data.items():
                    if hasattr(self.ui, key):
                        setattr(self.ui, key, value)

            # Update backend config
            if 'backend' in data:
                backend_data = data['backend']
                for key, value in backend_data.items():
                    if hasattr(self.backend, key):
                        setattr(self.backend, key, value)

        except Exception as e:
            print(f"Error loading config: {e}")

    def save_to_file(self, config_file: Path) -> None:
        """Save configuration to file."""
        config_file.parent.mkdir(parents=True, exist_ok=True)

        data = {
            'ui': {
                'window_title': self.ui.window_title,
                'theme': self.ui.theme,
                'font_family': self.ui.font_family,
                'font_size': self.ui.font_size,
                'auto_save_interval': self.ui.auto_save_interval,
                'max_recent_files': self.ui.max_recent_files,
                'enable_animations': self.ui.enable_animations
            },
            'backend': {
                'default_model': self.backend.default_model,
                'max_tokens': self.backend.max_tokens,
                'temperature': self.backend.temperature,
                'stream_update_interval': self.backend.stream_update_interval,
                'max_concurrent_agents': self.backend.max_concurrent_agents,
                'agent_timeout': self.backend.agent_timeout
            }
        }

        with open(config_file, 'w') as f:
            json.dump(data, f, indent=2)

    def get_workspace_path(self, workspace_name: str) -> Path:
        """Get path for a specific workspace."""
        return self.workspace_dir / workspace_name

    def get_log_file(self, name: str) -> Path:
        """Get path for a log file."""
        return self.logs_dir / f"{name}.log"

# Global configuration instance
config = AppConfig()

# Load user configuration if available
user_config_file = config.config_dir / "user_config.json"
config.load_from_file(user_config_file)

def get_config() -> AppConfig:
    """Get the global configuration instance."""
    return config

def reload_config():
    """Reload configuration from files."""
    global config
    config = AppConfig()
    config.load_from_file(config.config_dir / "user_config.json")
    return config
