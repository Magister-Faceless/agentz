# Agentz Frontend Mockup

## Overview

Agentz is designed as a professional desktop IDE for AI-powered research and analysis. The interface follows a three-panel layout similar to Cursor, Windsurf, and Claude Code, providing an intuitive environment for complex research workflows.

## Main Application Layout

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Agentz - Intelligent Research IDE                            [■ □ ×]      │
├─────────────────────────────────────────────────────────────────────────────┤
│ ╔═════════════════════════════════════════════════════════════════════════╗ │
│ ║ FILE EXPLORER                    │ EDITOR                            ║ │
│ ║ (Left Panel - 20% width)         │ (Center Panel - 50% width)         ║ │
│ ║                                 │                                    ║ │
│ ║ 📁 Research Projects            │ ╔══════════════════════════════════╗ ║ │
│ ║    📁 project-alpha             │ ║ Welcome to Agentz                ║ ║ │
│ ║    📄 report-draft.md           │ ║                                  ║ ║ │
│ ║    📄 analysis-results.txt      │ ║ This is the main editor area     ║ ║ │
│ ║    📄 sources.bib               │ ║ where you can view and edit      ║ ║ │
│ ║                                 │ ║ your research documents.         ║ ║ │
│ ║ 📁 Literature Review            │ ║                                  ║ ║ │
│ ║    📄 papers-summary.md         │ ║ Features:                        ║ ║ │
│ ║    📄 key-findings.txt          │ ║ • Syntax highlighting            ║ ║ │
│ ║                                 │ ║ • Markdown rendering             ║ ║ │
│ ║ 🔍 Recent Files                 │ ║ • Auto-save                      ║ ║ │
│ ║    📄 methodology.docx          │ ║ • Export options                 ║ ║ │
│ ║    📄 final-report.pdf          │ ║                                  ║ ║ │
│ ║                                 │ ╚══════════════════════════════════╝ ║ │
│ ║ ════════════════════════════════╧═══════════════════════════════════════╧═ ║ │
│ ║ AGENT STREAM & STATUS (Bottom Panel - Full Width - 20% height)          ║ │
│ ║ ══════════════════════════════════════════════════════════════════════════ ║ │
│ ║ 🤖 Agent Activity:                                                      ║ │
│ ║ [10:30:15] 🤖 Research Agent started                                    ║ │
│ ║ [10:30:16] 📝 Planning Agent: Creating research strategy...             ║ │
│ ║ [10:30:17] 🔍 Literature Agent: Searching academic databases...         ║ │
│ ║ [10:30:18] 📊 Analysis Agent: Processing 15 research papers...          ║ │
│ ║ [10:30:19] ✍️ Writing Agent: Generating summary report...              ║ │
│ ║                                                                         ║ │
│ ║ 📊 Progress: ████████░░░░░░░░ 65% | ETA: 2m 15s                        ║ │
│ ║ 🔧 Tools: search_papers ✓ | analyze_citations ✓ | extract_findings ✓   ║ │
│ ╚═════════════════════════════════════════════════════════════════════════╝ │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Detailed Panel Descriptions

### 1. File Explorer Panel (Left - 20% width)

```
╔══════════════════════════════════════╗
║ 📁 AGENTZ PROJECTS                  ║
║    📁 research-project-1            ║
║    📁 literature-review-study       ║
║    📁 market-analysis-q3           ║
║                                     ║
║ 📄 RECENT FILES                     ║
║    📄 final-report.md               ║
║    📄 analysis-summary.txt          ║
║    📄 methodology.docx              ║
║                                     ║
║ 🔍 SEARCH                           ║
║    [search_input_field]             ║
║                                     ║
║ 📋 CONTEXT MENU (Right-click):      ║
║    • New File/Folder                ║
║    • Rename                         ║
║    • Delete                         ║
║    • Export                         ║
║    • Share                          ║
╚══════════════════════════════════════╝
```

**Functionality:**
- Project workspace navigation
- File and folder management
- Quick access to recent files
- Search within project
- Context menus for file operations
- Drag and drop support

### 2. Editor Panel (Center - 50% width)

```
╔══════════════════════════════════════════════════════════════════╗
║ 📄 document-title.md                          [Save] [Export ▼]     ║
║ ═══════════════════════════════════════════════════════════════════ ║
║ # Research Report: AI in Healthcare                              ║
║                                                                  ║
║ ## Executive Summary                                              ║
║                                                                  ║
║ This comprehensive analysis examines the current state of AI    ║
║ applications in healthcare, focusing on diagnostic accuracy,    ║
║ treatment personalization, and operational efficiency.           ║
║                                                                  ║
║ ## Methodology                                                    ║
║                                                                  ║
║ ### Data Collection                                              ║
║ • Systematic literature review of 150+ research papers          ║
║ • Analysis of 50 case studies from healthcare providers        ║
║ • Interviews with 25 AI implementation experts                  ║
║                                                                  ║
║ ### Analysis Framework                                           ║
║                                                                  ║
║ ## Key Findings                                                  ║
║                                                                  ║
║ ### Diagnostic Applications                                       ║
║                                                                  ║
║ ## Recommendations                                               ║
║                                                                  ║
║ ## Conclusion                                                     ║
║                                                                  ║
║ ---                                                              ║
║                                                                  ║
║ *Word count: 2,847 | Reading time: 11 min*                      ║
╚══════════════════════════════════════════════════════════════════╝
```

**Features:**
- Rich text editing with markdown support
- Syntax highlighting for multiple formats
- Auto-save functionality
- Export options (PDF, HTML, DOCX, Markdown)
- Word count and reading time
- Search and replace
- Undo/redo with history

### 3. Chat Interface Panel (Right - 30% width)

```
╔══════════════════════════════════════════════════════════════════╗
║ 💬 AI ASSISTANT                                      [New Chat]    ║
║ ═══════════════════════════════════════════════════════════════════ ║
║                                                                  ║
║ 🤖 How can I help you with your research today?                  ║
║                                                                  ║
║ ───────────────────────────────────────────────────────────────── ║
║                                                                  ║
║ 👤 I need to conduct a comprehensive analysis of renewable        ║
║    energy trends in Europe for 2024. Can you help me create      ║
║    a structured research plan?                                    ║
║                                                                  ║
║ 🤖 I'd be happy to help you with renewable energy research!       ║
║    Based on your request, I'll create a comprehensive research    ║
║    plan. This will involve multiple steps:                       ║
║                                                                  ║
║    1. 📝 **Planning Phase**                                      ║
║       • Define research objectives and scope                     ║
║       • Identify key data sources and methodologies              ║
║                                                                  ║
║    2. 🔍 **Data Collection Phase**                                ║
║       • Search academic databases and industry reports          ║
║       • Gather government and regulatory data                   ║
║                                                                  ║
║    3. 📊 **Analysis Phase**                                       ║
║       • Process and synthesize collected information             ║
║       • Identify trends and patterns                            ║
║                                                                  ║
║    4. ✍️ **Reporting Phase**                                      ║
║       • Generate comprehensive analysis report                  ║
║       • Create visualizations and recommendations               ║
║                                                                  ║
║ Would you like me to start executing this research plan?          ║
║                                                                  ║
║ [Yes, Start Research] [Customize Plan] [Cancel]                  ║
║                                                                  ║
║ ───────────────────────────────────────────────────────────────── ║
║                                                                  ║
║ 💡 **Quick Actions**                                             ║
║    • 📊 Analyze Data                                             ║
║    • 📝 Write Report                                             ║
║    • 🔍 Literature Review                                        ║
║    • 📋 Create Todo List                                         ║
║    • 💾 Export Results                                           ║
╚══════════════════════════════════════════════════════════════════╝
```

**Functionality:**
- Conversational AI interface
- Context-aware responses
- Quick action buttons
- Chat history management
- Message formatting support
- Integration with agent execution

### 4. Agent Stream Panel (Bottom - Full Width)

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║ 📊 AGENT ACTIVITY STREAM                                      [Clear] [Pause]   ║
║ ════════════════════════════════════════════════════════════════════════════════ ║
║ 🕒 [14:30:15] 🤖 Main Agent: Initializing research workflow...                 ║
║ 🕒 [14:30:16] 📝 Planning Agent: Creating research strategy for renewable energy║
║ 🕒 [14:30:17]   → Subagent "Research Planner" spawned                          ║
║ 🕒 [14:30:18]   ✓ Research objectives defined: 8 key areas identified          ║
║ 🕒 [14:30:19] 🔍 Literature Agent: Searching academic databases...              ║
║ 🕒 [14:30:20]   → Subagent "Literature Analyzer" spawned                       ║
║ 🕒 [14:30:21]   📊 Found 247 relevant papers in academic databases             ║
║ 🕒 [14:30:22]   📈 Analyzing citation patterns and research trends             ║
║ 🕒 [14:30:23] 📊 Analysis Agent: Processing research data...                   ║
║ 🕒 [14:30:24]   → Subagent "Data Analyzer" spawned                             ║
║ 🕒 [14:30:25]   ✓ Trend analysis complete: 15 key insights generated          ║
║ 🕒 [14:30:26] ✍️ Writing Agent: Generating comprehensive report...             ║
║ 🕒 [14:30:27]   → Subagent "Report Writer" spawned                             ║
║ 🕒 [14:30:28]   📄 Report structure created: Executive Summary, Methodology...  ║
║ 🕒 [14:30:29]   ✍️ Writing section 1/5: Executive Summary                     ║
║ 🕒 [14:30:30]   ✍️ Writing section 2/5: Market Analysis                       ║
║                                                                                 ║
║ 📊 **Progress Overview**                                                        ║
║ ┌─────────────────────────────────────────────────────────────────────────────┐ ║
║ │ Research Planning:      ██████████ 100%  (2m 15s)                          │ ║
║ │ Data Collection:        ████████░░ 80%   (3m 45s)                          │ ║
║ │ Analysis:               █████░░░░ 50%   (5m 30s)                          │ ║
║ │ Report Writing:         ███░░░░░░ 30%   (8m 15s)                          │ ║
║ │ Overall Progress:       ███████░░░ 65%   (ETA: 12m 30s)                     │ ║
║ └─────────────────────────────────────────────────────────────────────────────┘ ║
║                                                                                 ║
║ 🔧 **Active Tools**: search_papers ✓ | analyze_trends ✓ | write_report ✓       ║
║ 💾 **Files Created**: research-plan.md, data-analysis.xlsx, final-report.docx    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

**Functionality:**
- Real-time agent activity monitoring
- Progress visualization with progress bars
- Tool call tracking
- File creation notifications
- Error and warning alerts
- Pause/resume controls

## User Workflow Example

### Starting a Research Project

1. **Project Creation**
   ```
   User clicks "New Project" in File Explorer
   → Project dialog opens
   → User enters: "Renewable Energy Market Analysis 2024"
   → Selects research template
   ```

2. **Research Initiation**
   ```
   User types in Chat Panel:
   "Analyze renewable energy trends in Europe for 2024"

   Agent responds:
   "I'll create a comprehensive research plan for you."
   ```

3. **Agent Execution**
   ```
   File Explorer: Shows new files being created
   Editor: Displays draft content as it's written
   Chat Panel: Shows conversation with agents
   Agent Stream: Shows real-time progress and activities
   ```

4. **Result Review**
   ```
   User reviews generated report in Editor
   Exports final version in preferred format
   Saves project for future reference
   ```

## Key UI/UX Features

### Visual Design
- **Professional IDE appearance** with dark/light theme support
- **Consistent iconography** throughout the interface
- **Color-coded elements** for different agent types and statuses
- **Responsive layout** that adapts to different window sizes

### Interaction Patterns
- **Drag and drop** support for file operations
- **Context menus** for quick actions
- **Keyboard shortcuts** for power users
- **Search functionality** across all panels

### Accessibility
- **Keyboard navigation** support
- **Screen reader compatibility**
- **High contrast mode** support
- **Font size adjustment** options

## Technical Implementation Notes

### PyQt6 Components Mapping
- **MainWindow**: QMainWindow with dockable panels
- **File Explorer**: QTreeWidget with custom item delegates
- **Editor**: QTextEdit with syntax highlighting
- **Chat Panel**: QListWidget with custom message widgets
- **Agent Stream**: QTextEdit with auto-scrolling and formatting

### Real-time Updates
- **Signal-slot mechanism** for component communication
- **QThread** for background agent execution
- **QTimer** for periodic UI updates
- **WebSocket-like** streaming for real-time data

### State Management
- **Project workspace** state persistence
- **Agent execution** state tracking
- **User preferences** storage
- **Session recovery** on application restart

This mockup provides a comprehensive vision of the Agentz frontend, showing how all components work together to create a powerful research and analysis environment.
