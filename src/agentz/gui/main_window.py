"""
Agentz Main Window

This module contains the main application window for Agentz,
featuring a professional IDE-like interface with dockable panels.
"""

import sys
from pathlib import Path
from typing import Dict, Any, Optional

from PyQt6.QtWidgets import (
    QMainWindow, QApplication, QDockWidget, QVBoxLayout,
    QHBoxLayout, QWidget, QSplitter, QTextEdit, QTreeWidget,
    QListWidget, QStatusBar, QMenuBar, QMenu, QMessageBox
)
from PyQt6.QtCore import Qt, QSize, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QIcon, QKeySequence, QAction
from PyQt6.QtWidgets import QTreeWidgetItem

from ..config import AppConfig, get_config
from .widgets import (
    FileExplorerWidget, EditorWidget, ChatWidget,
    AgentStreamWidget, StatusBarWidget, ToolbarWidget
)


class MainWindow(QMainWindow):
    """Main application window for Agentz."""

    # Signals
    window_ready = pyqtSignal()
    project_opened = pyqtSignal(str)  # project_path
    project_closed = pyqtSignal()

    def __init__(self, config: AppConfig):
        """Initialize the main window.

        Args:
            config: Application configuration
        """
        super().__init__()

        self.config = config
        self.logger = None

        # Initialize UI components
        self.file_explorer = None
        self.editor = None
        self.chat_widget = None
        self.agent_stream = None
        self.status_bar = None
        self.toolbar = None

        # Project state
        self.current_project_path: Optional[Path] = None
        self.is_ready = False

        # Setup UI
        self.setup_ui()
        self.setup_menus()
        self.setup_dock_widgets()
        self.setup_layout()
        self.setup_connections()

        # Apply initial configuration
        self.apply_config()

        # Mark as ready
        self.is_ready = True
        self.window_ready.emit()

    def setup_ui(self):
        """Set up the basic UI components."""
        # Set window properties
        self.setWindowTitle(self.config.ui.window_title)
        self.setMinimumSize(self.config.ui.min_width, self.config.ui.min_height)

        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Create main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

    def setup_menus(self):
        """Set up the menu bar and menus."""

        # File menu
        file_menu = self.menuBar().addMenu("&File")

        # New project action
        new_project_action = QAction("&New Project", self)
        new_project_action.setShortcut(QKeySequence.StandardKey.New)
        new_project_action.triggered.connect(self.new_project)
        file_menu.addAction(new_project_action)

        # Open project action
        open_project_action = QAction("&Open Project", self)
        open_project_action.setShortcut(QKeySequence.StandardKey.Open)
        open_project_action.triggered.connect(self.open_project)
        file_menu.addAction(open_project_action)

        file_menu.addSeparator()

        # Save action
        save_action = QAction("&Save", self)
        save_action.setShortcut(QKeySequence.StandardKey.Save)
        save_action.triggered.connect(self.save_current_file)
        file_menu.addAction(save_action)

        # Save as action
        save_as_action = QAction("Save &As", self)
        save_as_action.setShortcut(QKeySequence("Ctrl+Shift+S"))
        save_as_action.triggered.connect(self.save_current_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        # Export action
        export_menu = file_menu.addMenu("&Export")
        export_pdf_action = QAction("Export as &PDF", self)
        export_pdf_action.triggered.connect(self.export_as_pdf)
        export_menu.addAction(export_pdf_action)

        export_html_action = QAction("Export as &HTML", self)
        export_html_action.triggered.connect(self.export_as_html)
        export_menu.addAction(export_html_action)

        file_menu.addSeparator()

        # Exit action
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Edit menu
        edit_menu = self.menuBar().addMenu("&Edit")

        # Undo action
        undo_action = QAction("&Undo", self)
        undo_action.setShortcut(QKeySequence.StandardKey.Undo)
        undo_action.triggered.connect(self.undo)
        edit_menu.addAction(undo_action)

        # Redo action
        redo_action = QAction("&Redo", self)
        redo_action.setShortcut(QKeySequence.StandardKey.Redo)
        redo_action.triggered.connect(self.redo)
        edit_menu.addAction(redo_action)

        edit_menu.addSeparator()

        # Cut, Copy, Paste actions
        cut_action = QAction("Cu&t", self)
        cut_action.setShortcut(QKeySequence.StandardKey.Cut)
        cut_action.triggered.connect(self.cut)
        edit_menu.addAction(cut_action)

        copy_action = QAction("&Copy", self)
        copy_action.setShortcut(QKeySequence.StandardKey.Copy)
        copy_action.triggered.connect(self.copy)
        edit_menu.addAction(copy_action)

        paste_action = QAction("&Paste", self)
        paste_action.setShortcut(QKeySequence.StandardKey.Paste)
        paste_action.triggered.connect(self.paste)
        edit_menu.addAction(paste_action)

        # View menu
        view_menu = self.menuBar().addMenu("&View")

        # Theme submenu
        theme_menu = view_menu.addMenu("&Theme")
        default_theme_action = QAction("&Default Light", self)
        default_theme_action.triggered.connect(lambda: self.set_theme("default"))
        theme_menu.addAction(default_theme_action)

        dark_theme_action = QAction("&Dark", self)
        dark_theme_action.triggered.connect(lambda: self.set_theme("dark"))
        theme_menu.addAction(dark_theme_action)

        # Tools menu
        tools_menu = self.menuBar().addMenu("&Tools")

        # Agent management
        agent_menu = tools_menu.addMenu("&Agents")
        new_agent_action = QAction("&New Agent", self)
        new_agent_action.triggered.connect(self.new_agent)
        agent_menu.addAction(new_agent_action)

        # Settings action
        settings_action = QAction("&Settings", self)
        settings_action.setShortcut(QKeySequence("Ctrl+,"))
        settings_action.triggered.connect(self.show_settings)
        tools_menu.addAction(settings_action)

        # Help menu
        help_menu = self.menuBar().addMenu("&Help")

        # About action
        about_action = QAction("&About Agentz", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

        # Documentation action
        docs_action = QAction("&Documentation", self)
        docs_action.setShortcut(QKeySequence("F1"))
        docs_action.triggered.connect(self.show_documentation)
        help_menu.addAction(docs_action)

    def setup_dock_widgets(self):
        """Set up the dockable widgets for the main panels."""

        # File Explorer (Left Panel)
        self.file_explorer = FileExplorerWidget(self)
        self.file_explorer.setMinimumWidth(200)
        self.file_explorer.setMaximumWidth(400)

        file_dock = QDockWidget("Project Explorer", self)
        file_dock.setWidget(self.file_explorer)
        file_dock.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea |
            Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, file_dock)

        # Chat Widget (Right Panel)
        self.chat_widget = ChatWidget(self)
        self.chat_widget.setMinimumWidth(250)
        self.chat_widget.setMaximumWidth(500)

        chat_dock = QDockWidget("AI Assistant", self)
        chat_dock.setWidget(self.chat_widget)
        chat_dock.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea |
            Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, chat_dock)

        # Agent Stream (Bottom Panel)
        self.agent_stream = AgentStreamWidget(self)
        self.agent_stream.setMinimumHeight(150)
        self.agent_stream.setMaximumHeight(300)

        stream_dock = QDockWidget("Agent Activity", self)
        stream_dock.setWidget(self.agent_stream)
        stream_dock.setAllowedAreas(
            Qt.DockWidgetArea.TopDockWidgetArea |
            Qt.DockWidgetArea.BottomDockWidgetArea
        )
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, stream_dock)

        # Set up splitter for center area
        self.setup_center_area()

    def setup_center_area(self):
        """Set up the center area with editor and other central widgets."""

        # Create central container
        central_container = QWidget()
        central_layout = QVBoxLayout(central_container)

        # Create editor widget
        self.editor = EditorWidget(self)
        central_layout.addWidget(self.editor)

        # Set as central widget
        self.setCentralWidget(central_container)

    def setup_layout(self):
        """Set up the overall layout and proportions."""

        # Set dock widget proportions
        self.resizeDocks(
            [self.file_explorer.parent()],
            [int(self.width() * self.config.ui.file_explorer_width_ratio)],
            Qt.Orientation.Horizontal
        )

        self.resizeDocks(
            [self.chat_widget.parent()],
            [int(self.width() * self.config.ui.chat_width_ratio)],
            Qt.Orientation.Horizontal
        )

        self.resizeDocks(
            [self.agent_stream.parent()],
            [int(self.height() * self.config.ui.stream_height_ratio)],
            Qt.Orientation.Vertical
        )

    def setup_connections(self):
        """Set up signal-slot connections."""

        # File explorer connections
        if self.file_explorer:
            self.file_explorer.file_opened.connect(self.open_file)
            self.file_explorer.project_opened.connect(self.on_project_opened)

        # Chat widget connections
        if self.chat_widget:
            self.chat_widget.message_sent.connect(self.on_chat_message_sent)
            self.chat_widget.agent_action_requested.connect(self.on_agent_action_requested)

        # Agent stream connections
        if self.agent_stream:
            self.agent_stream.stream_cleared.connect(self.on_stream_cleared)

    def apply_config(self):
        """Apply configuration settings to the UI."""

        # Set window size
        if not self.isMaximized():
            self.resize(
                self.config.ui.window_width,
                self.config.ui.window_height
            )

        # Apply theme
        from .styles import apply_styles
        apply_styles(QApplication.instance(), self.config.ui.theme)

        # Set font
        font = QFont(self.config.ui.font_family, self.config.ui.font_size)
        QApplication.instance().setFont(font)

    # Event handlers
    def new_project(self):
        """Handle new project creation."""
        from PyQt6.QtWidgets import QFileDialog

        project_path = QFileDialog.getExistingDirectory(
            self, "Create New Project", str(self.config.workspace_dir)
        )

        if project_path:
            self.open_project_path(Path(project_path))

    def open_project(self):
        """Handle project opening."""
        from PyQt6.QtWidgets import QFileDialog

        project_path = QFileDialog.getExistingDirectory(
            self, "Open Project", str(self.config.workspace_dir)
        )

        if project_path:
            self.open_project_path(Path(project_path))

    def open_project_path(self, project_path: Path):
        """Open a project at the specified path."""
        if self.file_explorer:
            self.file_explorer.load_project(project_path)
            self.current_project_path = project_path
            self.project_opened.emit(str(project_path))

    def save_current_file(self):
        """Save the currently open file."""
        if self.editor:
            self.editor.save_file()

    def save_current_file_as(self):
        """Save the currently open file with a new name."""
        if self.editor:
            self.editor.save_file_as()

    def export_as_pdf(self):
        """Export current content as PDF."""
        if self.editor:
            self.editor.export_as_pdf()

    def export_as_html(self):
        """Export current content as HTML."""
        if self.editor:
            self.editor.export_as_html()

    def undo(self):
        """Undo the last action."""
        if self.editor:
            self.editor.undo()

    def redo(self):
        """Redo the last undone action."""
        if self.editor:
            self.editor.redo()

    def cut(self):
        """Cut selected text."""
        if self.editor:
            self.editor.cut()

    def copy(self):
        """Copy selected text."""
        if self.editor:
            self.editor.copy()

    def paste(self):
        """Paste text from clipboard."""
        if self.editor:
            self.editor.paste()

    def open_file(self, file_path: str):
        """Open a file in the editor."""
        if self.editor:
            self.editor.open_file(file_path)

    def on_project_opened(self, project_path: str):
        """Handle project opened event."""
        self.current_project_path = Path(project_path)
        self.statusBar().showMessage(f"Project opened: {project_path}", 3000)

    def on_chat_message_sent(self, message: str):
        """Handle chat message sent event."""
        self.statusBar().showMessage("Processing message...", 2000)

        # TODO: Implement actual chat processing
        # This will be connected to the backend agent manager

    def on_agent_action_requested(self, action: str, data: Dict[str, Any]):
        """Handle agent action requested event."""
        self.statusBar().showMessage(f"Agent action: {action}", 2000)

        # TODO: Implement agent action processing
        # This will be connected to the backend agent manager

    def on_stream_cleared(self):
        """Handle stream cleared event."""
        self.statusBar().showMessage("Agent stream cleared", 2000)

    def set_theme(self, theme_name: str):
        """Set the application theme."""
        from .styles import apply_styles
        apply_styles(QApplication.instance(), theme_name)

        # Update config
        self.config.ui.theme = theme_name
        self.config.save_to_file(self.config.config_dir / "user_config.json")

        # Update status
        self.statusBar().showMessage(f"Theme changed to {theme_name}", 2000)

    def new_agent(self):
        """Create a new agent."""
        # TODO: Implement agent creation dialog
        QMessageBox.information(
            self, "New Agent",
            "Agent creation dialog will be implemented here."
        )

    def show_settings(self):
        """Show application settings dialog."""
        # TODO: Implement settings dialog
        QMessageBox.information(
            self, "Settings",
            "Settings dialog will be implemented here."
        )

    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self, "About Agentz",
            "Agentz v0.1.0\n\n"
            "An intelligent research and analysis IDE\n"
            "powered by multi-agent AI systems.\n\n"
            "Built with PyQt6 and the deepagents framework."
        )

    def show_documentation(self):
        """Show documentation."""
        # TODO: Open documentation in browser or internal viewer
        QMessageBox.information(
            self, "Documentation",
            "Documentation will open here."
        )

    def closeEvent(self, event):
        """Handle application close event."""
        # TODO: Check for unsaved changes
        # TODO: Save session state
        # TODO: Clean shutdown of agents

        reply = QMessageBox.question(
            self, "Exit Agentz",
            "Are you sure you want to exit?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

    def resizeEvent(self, event):
        """Handle window resize events."""
        super().resizeEvent(event)

        # Update dock widget proportions if needed
        if self.is_ready:
            QTimer.singleShot(100, self.setup_layout)

    def showEvent(self, event):
        """Handle window show events."""
        super().showEvent(event)

        if self.is_ready:
            # Final layout adjustment after window is shown
            QTimer.singleShot(200, self.setup_layout)


# Placeholder widget classes for initial implementation
class FileExplorerWidget(QTreeWidget):
    """Placeholder for file explorer widget."""

    file_opened = pyqtSignal(str)
    project_opened = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderLabel("Project Explorer")
        self.setup_placeholder()

    def setup_placeholder(self):
        """Set up placeholder content."""
        self.clear()

        # Add some placeholder items
        project_item = QTreeWidgetItem(["📁 Agentz Projects"])
        project_item.addChild(QTreeWidgetItem(["📁 research-project-1"]))
        project_item.addChild(QTreeWidgetItem(["📁 literature-review"]))
        self.insertTopLevelItem(0, project_item)

        recent_item = QTreeWidgetItem(["📄 Recent Files"])
        recent_item.addChild(QTreeWidgetItem(["📄 report-draft.md"]))
        recent_item.addChild(QTreeWidgetItem(["📄 analysis-results.txt"]))
        self.insertTopLevelItem(1, recent_item)

    def load_project(self, project_path):
        """Load a project directory."""
        # TODO: Implement actual project loading
        pass


class EditorWidget(QTextEdit):
    """Placeholder for editor widget."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_file = None
        self.setup_placeholder()

    def setup_placeholder(self):
        """Set up placeholder content."""
        self.setPlainText("""# Welcome to Agentz

This is the main editor area where you can view and edit your research documents.

## Features Available:
• Syntax highlighting for multiple formats
• Markdown rendering
• Auto-save functionality
• Export options (PDF, HTML, DOCX)

## Getting Started:
1. Create a new project using File > New Project
2. Start a conversation in the AI Assistant panel
3. Watch agent activities in the Agent Stream panel
4. Edit generated content here in the editor

Happy researching! 🤖✨""")

    def open_file(self, file_path):
        """Open a file in the editor."""
        # TODO: Implement file opening
        self.current_file = file_path

    def save_file(self):
        """Save the current file."""
        # TODO: Implement file saving
        pass

    def save_file_as(self):
        """Save the current file with a new name."""
        # TODO: Implement save as dialog
        pass

    def export_as_pdf(self):
        """Export content as PDF."""
        # TODO: Implement PDF export
        pass

    def export_as_html(self):
        """Export content as HTML."""
        # TODO: Implement HTML export
        pass


class ChatWidget(QListWidget):
    """Placeholder for chat widget."""

    message_sent = pyqtSignal(str)
    agent_action_requested = pyqtSignal(str, dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_placeholder()

    def setup_placeholder(self):
        """Set up placeholder content."""
        self.addItem("🤖 AI Assistant")
        self.addItem("How can I help you with your research today?")
        self.addItem("")
        self.addItem("💡 Quick Actions:")
        self.addItem("• 📊 Analyze Data")
        self.addItem("• 📝 Write Report")
        self.addItem("• 🔍 Literature Review")


class AgentStreamWidget(QTextEdit):
    """Placeholder for agent stream widget."""

    stream_cleared = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_placeholder()

    def setup_placeholder(self):
        """Set up placeholder content."""
        self.setPlainText("""📊 AGENT ACTIVITY STREAM

🕒 [Application Started] Agentz v0.1.0 ready
🕒 [System] All components initialized successfully
🕒 [UI] Main window created with 4 panels
🕒 [Backend] Ready to connect to deepagents framework

Ready for your research projects! 🤖✨""")

        self.setReadOnly(True)
