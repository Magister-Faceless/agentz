# Agentz Development Guide

## Overview

This guide provides comprehensive instructions for setting up the development environment, understanding the codebase, and contributing to the Agentz project. It covers everything from initial setup to advanced development practices.

## Table of Contents

1. [Development Environment Setup](#development-environment-setup)
2. [Project Architecture](#project-architecture)
3. [Code Style and Standards](#code-style-and-standards)
4. [Development Workflow](#development-workflow)
5. [Testing Guidelines](#testing-guidelines)
6. [Backend Development](#backend-development)
7. [Frontend Development](#frontend-development)
8. [Integration Development](#integration-development)
9. [Debugging and Troubleshooting](#debugging-and-troubleshooting)
10. [Performance Optimization](#performance-optimization)
11. [Deployment](#deployment)
12. [Contributing Guidelines](#contributing-guidelines)

## Development Environment Setup

### Prerequisites

Before starting development, ensure you have:

- **Python 3.11+** installed
- **Git** for version control
- **Virtual environment** tools (venv or conda)
- **IDE** (VS Code, PyCharm, or similar)

### Initial Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/agentz.git
   cd agentz
   ```

2. **Create virtual environment**
   ```bash
   # Using venv (recommended)
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Or using conda
   conda create -n agentz python=3.11
   conda activate agentz
   ```

3. **Install dependencies**
   ```bash
   # Core dependencies
   pip install -r requirements.txt

   # GUI dependencies
   pip install -r requirements-gui.txt

   # Development dependencies
   pip install -r requirements-dev.txt
   ```

4. **Verify installation**
   ```bash
   python -c "import deepagents; print('DeepAgents installed successfully')"
   python -c "import PyQt6; print('PyQt6 installed successfully')"
   ```

### Development Dependencies

The project uses several development tools:

- **pytest**: Testing framework
- **black**: Code formatter
- **isort**: Import sorter
- **flake8**: Linter
- **mypy**: Type checker
- **sphinx**: Documentation generator

## Project Architecture

### High-Level Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Integration    │    │   Backend       │
│   (PyQt6)       │◄──►│   Layer          │◄──►│   (DeepAgents)  │
│                 │    │                  │    │                 │
│ - GUI Widgets   │    │ - Agent Manager  │    │ - Agents        │
│ - Event Loop    │    │ - Stream Manager │    │ - Subagents     │
│ - User Input    │    │ - File Manager   │    │ - Tools         │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

### Directory Structure Deep Dive

#### Backend (`src/deepagents/`)
```
src/deepagents/
├── agent/              # Core agent functionality
│   ├── builder.py      # Agent creation functions
│   ├── graph.py        # Agent workflow graphs
│   ├── model.py        # Model configuration
│   └── state.py        # State management
├── subagents/          # Specialized subagents
│   ├── base/           # Base subagent classes
│   ├── core/           # Core subagents
│   └── research/       # Research-specific subagents
├── tools/              # Tool definitions
│   ├── tools.py        # Core tools
│   └── tools_core.py   # Additional utilities
└── utils/              # Utility functions
    ├── interrupt.py    # Interrupt handling
    └── prompts.py      # System prompts
```

#### Frontend (`src/agentz/`)
```
src/agentz/
├── gui/                # UI components
│   ├── main_window.py  # Main application window
│   ├── styles.py       # Styling and themes
│   └── widgets/        # Reusable widgets
├── backend/            # Backend integration
│   ├── agent_manager.py # Agent lifecycle
│   ├── stream_manager.py # Real-time streaming
│   └── file_manager.py  # File operations
└── services/           # Application services
    ├── workspace.py    # Workspace management
    └── session.py      # Session handling
```

### Key Integration Points

1. **Agent Manager**: Creates and manages deepagents instances
2. **Stream Manager**: Handles real-time communication between backend and frontend
3. **File Manager**: Bridges virtual and real filesystems
4. **Event System**: PyQt6 signals for UI updates

## Code Style and Standards

### Python Code Style

#### Formatting
- **Line Length**: 88 characters (Black default)
- **Indentation**: 4 spaces (no tabs)
- **Quotes**: Double quotes for strings, single quotes for single characters

#### Naming Conventions
- **Classes**: `PascalCase` (e.g., `MainWindow`, `AgentManager`)
- **Functions/Methods**: `snake_case` (e.g., `create_agent`, `process_data`)
- **Variables**: `snake_case` (e.g., `file_path`, `agent_config`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `DEFAULT_MODEL`, `MAX_RETRIES`)

#### Imports
```python
# Standard library imports first
import os
import sys
from typing import Dict, List, Optional

# Third-party imports second
from PyQt6.QtWidgets import QApplication, QMainWindow
import langgraph
from deepagents import create_deep_agent

# Local imports last
from ..agent.manager import AgentManager
from .widgets.file_explorer import FileExplorerWidget
```

### PyQt6 Specific Guidelines

#### Signal and Slot Naming
```python
# Signals
agent_started = pyqtSignal(str)  # agent_name
data_updated = pyqtSignal(dict)   # data_dict

# Slots
@pyqtSlot()
def on_agent_started(self):
    pass

@pyqtSlot(str)
def on_data_updated(self, data):
    pass
```

#### Widget Naming
```python
class ResearchChatWidget(QWidget):
    """Chat widget for research interactions."""

class AgentStreamWidget(QWidget):
    """Widget for displaying agent execution stream."""

class FileExplorerWidget(QTreeWidget):
    """File explorer tree widget."""
```

### Documentation Standards

#### Docstrings
Use Google-style docstrings:

```python
def create_deep_agent(
    tools: List[Callable],
    instructions: str,
    model: Optional[str] = None
) -> Any:
    """Create a deep agent with specified configuration.

    Args:
        tools: List of tool functions for the agent to use
        instructions: System instructions for the agent
        model: AI model to use (defaults to configured model)

    Returns:
        Configured deep agent instance

    Raises:
        ValueError: If tools list is empty or invalid
    """
    pass
```

#### Comments
- Use `# TODO:` for future improvements
- Use `# FIXME:` for known issues
- Use `# NOTE:` for important implementation details
- Use `# HACK:` for temporary workarounds

## Development Workflow

### Git Workflow

We use a simplified Git Flow approach:

1. **Feature Branches**: `feature/descriptive-name`
2. **Bug Fixes**: `fix/issue-description`
3. **Hot Fixes**: `hotfix/critical-issue`

#### Creating a Feature Branch
```bash
git checkout -b feature/new-subagent-type
# Make changes
git add .
git commit -m "Add new research subagent type"
git push origin feature/new-subagent-type
```

#### Code Review Process
1. Create a pull request with clear description
2. Request review from at least one maintainer
3. Address review comments
4. Merge after approval

### Development Cycle

1. **Plan**: Review requirements and design approach
2. **Implement**: Write code following guidelines
3. **Test**: Write and run tests
4. **Document**: Update documentation as needed
5. **Review**: Create pull request for review
6. **Merge**: Merge after approval

## Testing Guidelines

### Testing Structure

```
tests/
├── backend/           # Backend component tests
├── frontend/          # Frontend component tests
├── integration/       # Integration tests
└── fixtures/          # Test data and fixtures
```

### Writing Tests

#### Backend Tests
```python
# tests/backend/test_agent_manager.py
import pytest
from agentz.backend.agent_manager import AgentManager

def test_agent_creation():
    """Test agent creation with valid configuration."""
    manager = AgentManager()
    agent = manager.create_agent("test-agent", "Test instructions")

    assert agent is not None
    assert agent.name == "test-agent"

def test_agent_creation_invalid():
    """Test agent creation with invalid configuration."""
    manager = AgentManager()

    with pytest.raises(ValueError):
        manager.create_agent("", "Test instructions")
```

#### Frontend Tests
```python
# tests/frontend/test_main_window.py
import pytest
from PyQt6.QtWidgets import QApplication
from agentz.gui.main_window import MainWindow

@pytest.fixture
def app():
    """Create QApplication for testing."""
    return QApplication([])

def test_main_window_creation(app):
    """Test main window creation and basic properties."""
    window = MainWindow()
    assert window.windowTitle() == "Agentz"
    assert window is not None
```

#### Integration Tests
```python
# tests/integration/test_agent_streaming.py
import pytest
from agentz.backend.agent_manager import AgentManager
from agentz.gui.main_window import MainWindow

def test_agent_streaming_integration():
    """Test integration between agent manager and streaming UI."""
    # Setup
    manager = AgentManager()
    window = MainWindow()

    # Execute
    agent = manager.create_agent("test", "Test")
    result = agent.invoke({"messages": [{"role": "user", "content": "test"}]})

    # Assert
    assert result is not None
    # Verify streaming updates were sent to UI
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test categories
pytest tests/backend/        # Backend only
pytest tests/frontend/       # Frontend only
pytest tests/integration/    # Integration only

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/backend/test_agent_manager.py

# Run with verbose output
pytest -v
```

## Backend Development

### Creating a New Subagent

1. **Define the subagent configuration** in `src/deepagents/subagents/`
2. **Create the subagent class** inheriting from base classes
3. **Register the subagent** in the agent manager

```python
# src/deepagents/subagents/research/literature_analyzer.py
from ..base.sub_agent import SubAgent
from typing import Dict, Any

class LiteratureAnalyzerSubAgent:
    """Subagent specialized in analyzing research literature."""

    def __init__(self):
        self.name = "literature-analyzer"
        self.description = "Analyzes research papers and literature"
        self.prompt = """You are a literature analysis expert..."""

    def get_tools(self) -> List[Callable]:
        """Return tools specific to this subagent."""
        return [search_papers, analyze_citations, extract_key_findings]
```

### Creating a New Tool

1. **Implement the tool function** with proper type hints
2. **Add comprehensive docstring** with usage examples
3. **Register the tool** in the appropriate tools module

```python
# src/deepagents/tools/custom_tools.py
from langchain_core.tools import tool
from typing import List, Dict, Optional

@tool
def search_papers(
    query: str,
    max_results: int = 10,
    year_from: Optional[int] = None
) -> List[Dict[str, Any]]:
    """Search for academic papers based on query.

    Args:
        query: Search query string
        max_results: Maximum number of results to return
        year_from: Only include papers from this year onwards

    Returns:
        List of paper metadata dictionaries

    Raises:
        ValueError: If search query is empty
    """
    if not query.strip():
        raise ValueError("Search query cannot be empty")

    # Implementation here
    pass
```

### Working with LangGraph

```python
# Example of creating a custom graph
from langgraph import StateGraph
from deepagents.agent.state import DeepAgentState

def create_custom_research_graph():
    """Create a custom research workflow graph."""

    # Define the graph
    workflow = StateGraph(DeepAgentState)

    # Add nodes
    workflow.add_node("plan_research", plan_research_node)
    workflow.add_node("gather_data", gather_data_node)
    workflow.add_node("analyze_results", analyze_results_node)

    # Define edges
    workflow.set_entry_point("plan_research")
    workflow.add_edge("plan_research", "gather_data")
    workflow.add_edge("gather_data", "analyze_results")

    return workflow.compile()
```

## Frontend Development

### Creating a New Widget

1. **Inherit from appropriate base class** (QWidget, QFrame, etc.)
2. **Implement required interface** for integration
3. **Add proper signal-slot connections**
4. **Style with CSS** or QSS stylesheets

```python
# src/agentz/gui/widgets/research_progress.py
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QProgressBar, QLabel
from PyQt6.QtCore import pyqtSignal, pyqtSlot

class ResearchProgressWidget(QWidget):
    """Widget to display research progress."""

    progress_updated = pyqtSignal(int, str)  # progress, status

    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.connect_signals()

    def setup_ui(self):
        """Set up the user interface."""
        layout = QVBoxLayout()

        self.progress_bar = QProgressBar()
        self.status_label = QLabel("Ready to start research")

        layout.addWidget(self.progress_bar)
        layout.addWidget(self.status_label)
        self.setLayout(layout)

    def connect_signals(self):
        """Connect widget signals."""
        pass

    @pyqtSlot(int, str)
    def on_progress_updated(self, progress: int, status: str):
        """Update progress display."""
        self.progress_bar.setValue(progress)
        self.status_label.setText(status)
```

### Styling with QSS

```python
# src/agentz/gui/styles.py
MAIN_STYLESHEET = """
QMainWindow {
    background-color: #f5f5f5;
}

QWidget {
    font-family: 'Segoe UI', sans-serif;
    font-size: 10pt;
}

QPushButton {
    background-color: #007acc;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
}

QPushButton:hover {
    background-color: #106ebe;
}

QPushButton:pressed {
    background-color: #005a9e;
}
"""

def apply_dark_theme(app):
    """Apply dark theme to application."""
    app.setStyleSheet("""
    QMainWindow {
        background-color: #2b2b2b;
        color: #ffffff;
    }
    """)
```

### Event Handling

```python
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_event_handlers()

    def setup_event_handlers(self):
        """Set up event handlers for the main window."""

        # File menu actions
        self.action_new.triggered.connect(self.new_project)
        self.action_open.triggered.connect(self.open_project)
        self.action_save.triggered.connect(self.save_project)

        # Custom signals
        self.agent_manager.agent_started.connect(
            self.on_agent_started
        )

        # Keyboard shortcuts
        self.shortcut_new = QShortcut(QKeySequence.New, self)
        self.shortcut_new.activated.connect(self.new_project)

    def on_agent_started(self, agent_name: str):
        """Handle agent startup event."""
        self.statusBar().showMessage(f"Agent '{agent_name}' started")
        self.agent_stream_widget.add_message(
            f"🤖 Agent '{agent_name}' started execution"
        )
```

## Integration Development

### Backend-Frontend Communication

#### Signal-Based Communication
```python
# Backend manager
class AgentManager(QObject):
    agent_output = pyqtSignal(str, dict)  # agent_name, data

    def __init__(self):
        super().__init__()
        self.agent = None

    def start_agent(self, config: dict):
        """Start an agent and emit signals for UI updates."""
        self.agent = create_deep_agent(**config)

        # Connect streaming
        for chunk in self.agent.stream({"messages": []}):
            self.agent_output.emit("main", chunk)

# Frontend widget
class AgentOutputWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.agent_manager = AgentManager()
        self.agent_manager.agent_output.connect(self.on_output)

    @pyqtSlot(str, dict)
    def on_output(self, agent_name: str, data: dict):
        """Handle agent output."""
        if "messages" in data:
            self.update_messages(data["messages"])
        if "files" in data:
            self.update_files(data["files"])
```

#### Threading for Long-Running Operations

```python
# src/agentz/backend/thread_worker.py
from PyQt6.QtCore import QThread, pyqtSignal
import time

class AgentWorker(QThread):
    """Worker thread for running agents."""

    progress_updated = pyqtSignal(int, str)
    finished = pyqtSignal(dict)

    def __init__(self, agent_config: dict):
        super().__init__()
        self.agent_config = agent_config

    def run(self):
        """Run the agent in background thread."""
        try:
            # Simulate long-running operation
            for i in range(100):
                time.sleep(0.1)
                self.progress_updated.emit(i + 1, f"Processing step {i + 1}")

            # Agent execution here
            result = self.execute_agent()

            self.finished.emit(result)

        except Exception as e:
            self.finished.emit({"error": str(e)})

    def execute_agent(self) -> dict:
        """Execute the actual agent."""
        # Implementation here
        pass
```

### File System Integration

#### Virtual Filesystem Bridge
```python
# src/agentz/backend/file_bridge.py
from pathlib import Path
from typing import Dict, Optional

class FileSystemBridge:
    """Bridge between virtual and real filesystems."""

    def __init__(self, workspace_path: Path):
        self.workspace_path = workspace_path
        self.virtual_files: Dict[str, str] = {}

    def save_virtual_to_real(self, filename: str, content: str) -> Path:
        """Save virtual file content to real filesystem."""
        file_path = self.workspace_path / filename

        # Create directory if needed
        file_path.parent.mkdir(parents=True, exist_ok=True)

        # Write content
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return file_path

    def load_real_to_virtual(self, file_path: Path) -> Optional[str]:
        """Load real file into virtual filesystem."""
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        return None
```

## Debugging and Troubleshooting

### Common Issues

#### PyQt6 Issues
```python
# Check if PyQt6 is properly installed
python -c "from PyQt6.QtWidgets import QApplication; print('PyQt6 OK')"

# Check for display server issues (Linux)
echo $DISPLAY
# Should return something like :0

# Check for GUI thread issues
if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)  # Must create before any GUI objects
    # ... rest of code
```

#### DeepAgents Issues
```python
# Check deepagents installation
python -c "import deepagents; print(dir(deepagents))"

# Test basic agent creation
from deepagents import create_deep_agent

try:
    agent = create_deep_agent([], "Test instructions")
    print("Agent creation successful")
except Exception as e:
    print(f"Agent creation failed: {e}")
```

#### Import Issues
```python
# Check Python path
import sys
print(sys.path)

# Check if modules are importable
try:
    from src.deepagents.agent.builder import create_deep_agent
    print("Import successful")
except ImportError as e:
    print(f"Import failed: {e}")
```

### Debugging Tools

#### PyQt6 Debugging
```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Use Qt Creator for GUI debugging
# https://doc.qt.io/qtcreator/creator-debugging-qml.html

# Debug paint events
class DebugWidget(QWidget):
    def paintEvent(self, event):
        print(f"Paint event: {event.rect()}")
        super().paintEvent(event)
```

#### LangGraph Debugging
```python
# Enable LangGraph debugging
import os
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGCHAIN_API_KEY"] = "your_key"

# Add debug prints to agent execution
def debug_node(state):
    print(f"Debug: Current state keys: {list(state.keys())}")
    return state
```

## Performance Optimization

### Memory Management

```python
# Use weak references for large objects
import weakref

class LargeDataProcessor:
    def __init__(self):
        self.data_cache = weakref.WeakValueDictionary()

    def process_large_file(self, file_path: str):
        # Process without keeping references
        pass
```

### PyQt6 Performance

```python
# Use QThread for heavy operations
class HeavyWorker(QThread):
    def run(self):
        # Heavy processing here
        pass

# Optimize widget updates
class OptimizedWidget(QWidget):
    def update_display(self):
        # Batch updates to avoid multiple repaints
        self.setUpdatesEnabled(False)
        # ... multiple updates
        self.setUpdatesEnabled(True)
```

### Async Operations

```python
# Use QAsyncio for async operations
import asyncio
from PyQt6.QtCore import QThread

class AsyncWorker(QThread):
    def __init__(self, coro_func):
        super().__init__()
        self.coro_func = coro_func

    def run(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            loop.run_until_complete(self.coro_func())
        finally:
            loop.close()
```

## Deployment

### Building for Distribution

#### Windows
```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --windowed main.py

# Or create installer
pyinstaller --noconsole main.spec
```

#### macOS
```bash
# Use py2app
pip install py2app
python setup.py py2app

# Or use PyInstaller
pyinstaller --onefile --windowed main.py
```

#### Linux
```bash
# Use PyInstaller
pyinstaller --onefile --windowed main.py

# Create AppImage (optional)
# Use linuxdeployqt for better distribution
```

### Packaging Configuration

```python
# setup.py for py2app (macOS)
from setuptools import setup

setup(
    name="Agentz",
    app=["main.py"],
    data_files=[
        ("icons", ["icons/app.icns"]),
        ("config", ["config/default.json"])
    ],
    options={
        "py2app": {
            "argv_emulation": True,
            "iconfile": "icons/app.icns"
        }
    }
)
```

## Contributing Guidelines

### Before You Start

1. **Read the Documentation**: Understand the project structure and architecture
2. **Check Existing Issues**: Look for similar feature requests or bugs
3. **Set Up Environment**: Follow the development setup instructions
4. **Run Tests**: Ensure existing functionality works

### Code Contribution Process

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/agentz.git
   cd agentz
   ```

2. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Changes**
   - Follow code style guidelines
   - Add tests for new functionality
   - Update documentation as needed

4. **Test Thoroughly**
   ```bash
   pytest tests/  # Run all tests
   pytest tests/your_module/  # Run specific tests
   ```

5. **Commit with Clear Messages**
   ```bash
   git add .
   git commit -m "Add feature: description of changes"
   ```

6. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   # Create Pull Request on GitHub
   ```

### Review Process

1. **Automated Checks**: CI/CD will run tests and linting
2. **Code Review**: At least one maintainer will review
3. **Address Feedback**: Make requested changes
4. **Final Approval**: Merged after all requirements met

### Best Practices for Contributors

- **Keep PRs Small**: One feature or fix per PR
- **Write Tests**: Include tests for new functionality
- **Update Documentation**: Keep docs in sync with code
- **Use Meaningful Commits**: Clear, descriptive commit messages
- **Follow Style Guide**: Consistent code formatting

---

This development guide provides comprehensive instructions for working with the Agentz project. For additional help, please refer to the main [README.md](../README.md) or create an issue on GitHub.
