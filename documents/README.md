# Agentz 🧠🤖

**An Intelligent Research & Analysis IDE Powered by Multi-Agent AI**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.0+-green.svg)](https://pypi.org/project/PyQt6/)
[![DeepAgents](https://img.shields.io/badge/DeepAgents-Framework-orange.svg)](https://github.com/yourusername/agentz)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Agentz** is a sophisticated desktop IDE that combines the power of multi-agent AI systems with an intuitive user interface, designed specifically for researchers, analysts, and knowledge workers who need to conduct complex, long-running research and analysis tasks.

## 🚀 Overview

Agentz revolutionizes the way professionals conduct research and analysis by leveraging **multiple AI agents** that can:
- Plan and execute complex research projects
- Conduct thorough literature reviews
- Analyze data and generate insights
- Write comprehensive reports
- Manage and organize research workflows

Built on the powerful **deepagents framework**, Agentz provides a seamless experience where users can initiate complex research tasks and monitor AI agents working in real-time through an intuitive desktop interface.

## ✨ Key Features

### 🤖 **Multi-Agent Architecture**
- **Deep Agent**: Main orchestrator that coordinates complex tasks
- **Specialized Subagents**: Research, analysis, writing, and custom agents
- **Tool Integration**: Built-in and custom tools via MCP (Model Context Protocol)
- **Context Isolation**: Each subagent operates in its own context for focused execution

### 🎯 **Research & Analysis Capabilities**
- **Automated Literature Review**: Comprehensive analysis of research papers and documents
- **Data Synthesis**: Intelligent combination of multiple data sources
- **Report Generation**: Professional-quality research reports and documentation
- **Competitive Analysis**: Market and competitive intelligence gathering
- **Academic Research**: Thesis, dissertation, and academic paper support

### 💻 **Professional IDE Interface**
- **File Explorer**: Navigate and manage project files and research materials
- **Content Editor**: Rich text editing with syntax highlighting and markdown support
- **Chat Interface**: Conversational AI interaction with context awareness
- **Real-time Streaming**: Live monitoring of agent thoughts, actions, and progress
- **Task Management**: Todo lists and project planning tools

### 🔧 **Advanced Features**
- **Virtual Filesystem**: Safe isolation of agent file operations
- **MCP Integration**: Connect to external tools and services
- **Export Options**: Multiple formats (PDF, HTML, DOCX, Markdown)
- **Workspace Management**: Organize multiple research projects
- **Session Persistence**: Resume work where you left off

## 🏗️ Architecture

Agentz is built with a clean separation between backend and frontend:

### Backend (DeepAgents Framework)
- **Agent Orchestration**: Multi-agent coordination and task planning
- **Tool System**: Extensible tool architecture for various operations
- **State Management**: LangGraph-based state persistence
- **Streaming Interface**: Real-time communication with frontend

### Frontend (PyQt6)
- **Modern IDE Interface**: Professional desktop application
- **Real-time Updates**: Live streaming of agent activities
- **File Management**: Integration with both virtual and real filesystems
- **Cross-platform**: Windows, macOS, and Linux support

## 📋 Use Cases

### Business Research
- Market intelligence gathering and analysis
- Competitive landscape assessment
- Industry trend analysis
- Business opportunity identification

### Academic Research
- Literature review automation
- Research proposal development
- Academic paper writing assistance
- Thesis and dissertation support

### Scientific Analysis
- Data analysis and interpretation
- Experimental design assistance
- Scientific writing and documentation
- Research collaboration

### Knowledge Management
- Information synthesis from multiple sources
- Document analysis and summarization
- Knowledge base creation
- Expert system development

## 🛠️ Installation

### Prerequisites

- **Python 3.11+**
- **Operating System**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Memory**: 8GB RAM minimum (16GB recommended)
- **Storage**: 2GB available disk space

### Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/agentz.git
cd agentz

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-gui.txt

# Run the application
python -m agentz
```

### Manual Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/agentz.git
   cd agentz
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install backend dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install frontend dependencies**
   ```bash
   pip install -r requirements-gui.txt
   ```

5. **Run the application**
   ```bash
   python -m agentz
   ```

## 🎮 Quick Start

### 1. Create a New Research Project

1. Launch Agentz
2. Click **"New Project"** in the file explorer
3. Enter your research topic or question
4. Select the type of research (business, academic, scientific)
5. Click **"Create Project"**

### 2. Initiate Research

1. In the chat interface, describe your research needs:
   ```
   I need to conduct a comprehensive analysis of renewable energy market trends in Europe for 2024.
   ```
2. The system will automatically:
   - Create a structured research plan
   - Deploy appropriate subagents
   - Begin gathering and analyzing data
   - Generate progress updates

### 3. Monitor Progress

- Watch real-time streaming in the **Agent Stream** panel
- View agent thoughts, tool calls, and subagent interactions
- Track progress on the todo list
- Review intermediate results in the editor

### 4. Review Results

- Access generated reports in the file explorer
- Edit and refine content in the editor
- Export final results in your preferred format
- Save the project for future reference

## 📁 Project Structure

```
agentz/
├── 📁 src/                          # Source code
│   ├── 📁 deepagents/               # Backend framework
│   │   ├── 📁 agent/                # Core agents
│   │   ├── 📁 subagents/            # Specialized subagents
│   │   ├── 📁 tools/                # Tools and utilities
│   │   └── 📁 utils/                # Utilities
│   └── 📁 agentz/                   # Frontend application
│       ├── 📁 gui/                  # UI components
│       ├── 📁 backend/              # Backend integration
│       └── 📁 services/             # Application services
├── 📁 examples/                     # Usage examples
├── 📁 documents/                    # Documentation
├── 📁 tests/                        # Test suites
└── 📄 README.md                     # This file
```

For detailed project structure, see [PROJECT_STRUCTURE.md](documents/PROJECT_STRUCTURE.md).

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# AI Model Configuration
OPENAI_API_KEY=your_api_key_here
OPENROUTER_API_KEY=your_openrouter_key_here

# Application Settings
DEFAULT_MODEL=gpt-4
MAX_TOKENS=8192
TEMPERATURE=0.7

# File System Settings
MAX_FILE_SIZE=10MB
ALLOWED_EXTENSIONS=.txt,.md,.pdf,.docx
```

### Model Configuration

Agentz supports various AI models through OpenRouter:

- **Fast Research**: `anthropic/claude-3-haiku-20240307`
- **Balanced**: `openai/gpt-4`
- **Deep Analysis**: `anthropic/claude-3-sonnet-20240229`
- **Specialized**: Custom models via configuration

## 🧪 Development

### Prerequisites

- Python 3.11+
- Git
- Virtual environment tools

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/yourusername/agentz.git
cd agentz

# Setup virtual environment
python -m venv venv
source venv/bin/activate

# Install development dependencies
pip install -e .
pip install -r requirements-dev.txt

# Install PyQt6 for GUI development
pip install PyQt6
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test categories
pytest tests/backend/      # Backend tests
pytest tests/frontend/     # Frontend tests
pytest tests/integration/  # Integration tests
```

### Code Style

- **Formatting**: Black, isort
- **Linting**: flake8, mypy
- **Type Checking**: mypy with strict mode

For detailed development guidelines, see [DEVELOPMENT_GUIDE.md](documents/DEVELOPMENT_GUIDE.md).

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](documents/CONTRIBUTING.md) for details.

### How to Contribute

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Areas

- **New Subagents**: Research, analysis, writing agents
- **Tool Integration**: Custom tools and MCP servers
- **UI Components**: New widgets and interface improvements
- **Export Formats**: Additional document formats
- **Platform Support**: macOS and Linux improvements

## 📚 Documentation

- **[Project Structure](documents/PROJECT_STRUCTURE.md)**: Detailed project architecture
- **[SRS](documents/SRS.md)**: Software Requirements Specification
- **[Development Guide](documents/DEVELOPMENT_GUIDE.md)**: Contributor guidelines
- **[API Documentation](docs/api/)**: Generated API documentation

## 🚨 Known Issues

- **Large File Handling**: Files >50MB may cause performance issues
- **Network Dependency**: Requires internet connection for AI services
- **Beta Features**: Some advanced features are still in development

## 🗺️ Roadmap

### Phase 1 (Current)
- [x] Basic multi-agent architecture
- [x] PyQt6 frontend framework
- [x] File management system
- [ ] Real-time streaming interface

### Phase 2 (Next)
- [ ] Advanced subagent types
- [ ] MCP server integration
- [ ] Export functionality
- [ ] Workspace management

### Phase 3 (Future)
- [ ] Plugin system
- [ ] Collaboration features
- [ ] Advanced analytics
- [ ] Mobile companion app

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **DeepAgents Framework**: Core multi-agent architecture
- **LangGraph**: Graph-based agent orchestration
- **PyQt6**: Professional desktop UI framework
- **OpenRouter**: AI model access and management
- **Research Community**: Inspiration and use case validation

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/agentz/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/agentz/discussions)
- **Documentation**: [Project Wiki](https://github.com/yourusername/agentz/wiki)

## 🔗 Links

- **Repository**: https://github.com/yourusername/agentz
- **Documentation**: https://agentz.readthedocs.io/
- **Demo Video**: [Coming Soon]
- **Community**: [Discord Server](https://discord.gg/agentz)

---

**Agentz** - Empowering researchers and analysts with intelligent automation.

*Made with ❤️ for the research community*
