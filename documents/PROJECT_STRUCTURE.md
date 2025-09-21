# Agentz Project Structure

## Overview

Agentz is a desktop IDE application that combines the deepagents framework (backend) with a PyQt6 frontend. This document outlines the complete project structure, maintaining the modular approach of the deepagents framework while integrating the frontend components.

## Current Project Structure

Based on the existing deepagents framework located at `C:\Users\netfl\OneDrive\Desktop\deepagents\src\deepagents`, the project follows a modular architecture that separates concerns into different components.

## Complete Agentz Project Structure

```
agentz/
├── 📁 src/                          # Source code directory
│   ├── 📁 deepagents/               # Backend framework (existing)
│   │   ├── 📁 __pycache__/          # Python cache files
│   │   ├── 📄 __init__.py           # Package initialization
│   │   ├── 📄 langgraph.json        # LangGraph configuration
│   │   ├── 📁 agent/                # Core agent components
│   │   │   ├── 📄 __init__.py
│   │   │   ├── 📄 builder.py        # Agent builder functions
│   │   │   ├── 📄 graph.py          # Agent graph definitions
│   │   │   ├── 📄 model.py          # Model configuration
│   │   │   └── 📄 state.py          # Agent state management
│   │   ├── 📁 subagents/            # Sub-agent components
│   │   │   ├── 📄 __init__.py
│   │   │   ├── 📁 base/             # Base subagent classes
│   │   │   │   └── 📄 sub_agent.py  # Subagent implementation
│   │   │   ├── 📁 core/             # Core subagents
│   │   │   └── 📁 research/         # Research-specific subagents
│   │   ├── 📁 tools/                # Tool definitions
│   │   │   ├── 📄 __init__.py
│   │   │   ├── 📄 tools.py          # Core tools implementation
│   │   │   └── 📄 tools_core.py    # Additional tool utilities
│   │   └── 📁 utils/                # Utility functions
│   │       ├── 📄 __init__.py
│   │       ├── 📄 interrupt.py      # Interrupt handling
│   │       └── 📄 prompts.py        # System prompts
│   │
│   └── 📁 agentz/                   # Frontend application
│       ├── 📄 __init__.py           # Frontend package init
│       ├── 📄 main.py               # Application entry point
│       ├── 📄 config.py             # Application configuration
│       ├── 📁 gui/                  # GUI components
│       │   ├── 📄 __init__.py
│       │   ├── 📄 main_window.py    # Main application window
│       │   ├── 📄 styles.py         # Styling and themes
│       │   └── 📁 widgets/          # Reusable UI components
│       │       ├── 📄 __init__.py
│       │       ├── 📄 file_explorer.py    # File/folder tree widget
│       │       ├── 📄 editor.py           # Code/file editor widget
│       │       ├── 📄 chat_widget.py      # Chat interface widget
│       │       ├── 📄 agent_stream.py     # Agent execution stream
│       │       ├── 📄 status_bar.py       # Status bar widget
│       │       └── 📄 toolbar.py          # Application toolbar
│       ├── 📁 backend/              # Backend integration
│       │   ├── 📄 __init__.py
│       │   ├── 📄 agent_manager.py  # Agent lifecycle management
│       │   ├── 📄 stream_manager.py # Streaming interface
│       │   ├── 📄 file_manager.py   # File system operations
│       │   └── 📄 mcp_manager.py    # MCP server management
│       ├── 📁 services/             # Application services
│       │   ├── 📄 __init__.py
│       │   ├── 📄 workspace.py      # Workspace management
│       │   ├── 📄 session.py        # Session handling
│       │   └── 📄 settings.py       # Application settings
│       └── 📁 resources/            # Static resources
│           ├── 📁 icons/            # Application icons
│           ├── 📁 themes/           # UI themes
│           └── 📁 templates/        # File templates
│
├── 📁 examples/                     # Example implementations
│   ├── 📁 research/                 # Research agent examples
│   └── 📁 core/                     # Core functionality examples
│
├── 📁 documents/                    # Project documentation
│   ├── 📄 PROJECT_STRUCTURE.md      # This document
│   ├── 📄 SRS.md                    # Software Requirements Spec
│   ├── 📄 README.md                 # Main project README
│   └── 📄 DEVELOPMENT_GUIDE.md      # Development guidelines
│
├── 📁 tests/                        # Test suites
│   ├── 📁 backend/                  # Backend tests
│   ├── 📁 frontend/                 # Frontend tests
│   └── 📁 integration/              # Integration tests
│
├── 📄 pyproject.toml                # Python project configuration
├── 📄 requirements.txt              # Python dependencies
├── 📄 requirements-gui.txt          # GUI-specific dependencies
├── 📄 README.md                     # Project overview
└── 📄 LICENSE                       # License information
```

## Project Structure Rationale

### Backend (deepagents) - Unchanged
The existing deepagents framework remains untouched to maintain compatibility and modularity. This allows for:
- Independent development and testing of backend components
- Reusability across different frontend implementations
- Clear separation of concerns

### Frontend (agentz) - New Addition
The new frontend structure follows the same modular approach:
- **gui/**: Pure UI components using PyQt6
- **backend/**: Integration layer between UI and deepagents
- **services/**: Application-level services and utilities

### Key Design Principles

1. **Modularity**: Each component has a single responsibility
2. **Separation of Concerns**: Backend logic separate from UI logic
3. **Extensibility**: Easy to add new components and features
4. **Maintainability**: Clear structure makes code easy to understand and modify

## Frontend-Backend Integration Points

### 1. Agent Manager (`backend/agent_manager.py`)
- Creates and manages deepagents instances
- Handles agent configuration and lifecycle
- Provides interface for UI to interact with agents

### 2. Stream Manager (`backend/stream_manager.py`)
- Manages streaming of agent execution to UI
- Handles real-time updates of agent thoughts, tool calls, and subagent interactions
- Provides callback mechanisms for UI updates

### 3. File Manager (`backend/file_manager.py`)
- Bridges virtual filesystem (deepagents) with real filesystem
- Handles file operations, workspace management
- Provides safe file access for agents

## Development Workflow

1. **Backend Development**: Work within `src/deepagents/` for agent/subagent/tool development
2. **Frontend Development**: Work within `src/agentz/` for UI components
3. **Integration**: Use the backend integration layer to connect UI with deepagents
4. **Testing**: Separate test suites for backend and frontend components

## File Naming Conventions

- **Python files**: `snake_case.py`
- **Classes**: `PascalCase`
- **Functions/Methods**: `snake_case`
- **Constants**: `UPPER_SNAKE_CASE`
- **Private members**: `_prefix`

This structure ensures that Agentz can grow and evolve while maintaining clean architecture and clear separation between the powerful deepagents backend and the user-friendly PyQt6 frontend.
