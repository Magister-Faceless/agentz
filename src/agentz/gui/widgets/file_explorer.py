"""
File Explorer Widget

This module provides a file explorer widget for navigating project directories.
"""

from PyQt6.QtWidgets import QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget
from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtGui import QFont
from pathlib import Path


class FileExplorerWidget(QTreeWidget):
    """File explorer widget for project navigation."""

    file_opened = pyqtSignal(str)  # Emitted when a file is double-clicked
    project_opened = pyqtSignal(str)  # Emitted when a project is opened

    def __init__(self, parent=None):
        """Initialize the file explorer widget."""
        super().__init__(parent)

        self.current_project_path = None
        self.setup_ui()
        self.setup_connections()

    def setup_ui(self):
        """Set up the user interface."""
        # Set header
        self.setHeaderLabel("Project Explorer")
        self.setRootIsDecorated(True)

        # Set font
        font = QFont("Consolas", 9)
        self.setFont(font)

        # Set minimum width
        self.setMinimumWidth(200)

        # Load initial content
        self.load_initial_content()

    def setup_connections(self):
        """Set up signal-slot connections."""
        self.itemDoubleClicked.connect(self.on_item_double_clicked)

    def load_initial_content(self):
        """Load initial placeholder content."""
        self.clear()

        # Create project item
        project_item = QTreeWidgetItem(["📁 Agentz Projects"])
        project_item.setExpanded(True)

        # Add sample projects
        sample_projects = [
            "📁 research-project-1",
            "📁 literature-review-study",
            "📁 market-analysis-q3"
        ]

        for project in sample_projects:
            project_item.addChild(QTreeWidgetItem([project]))

        # Create recent files item
        recent_item = QTreeWidgetItem(["📄 Recent Files"])
        recent_item.setExpanded(True)

        recent_files = [
            "📄 final-report.md",
            "📄 analysis-summary.txt",
            "📄 methodology.docx"
        ]

        for file in recent_files:
            recent_item.addChild(QTreeWidgetItem([file]))

        # Add top level items using the correct method
        self.insertTopLevelItem(0, project_item)
        self.insertTopLevelItem(1, recent_item)

    def load_project(self, project_path: Path):
        """Load a project directory into the explorer.

        Args:
            project_path: Path to the project directory
        """
        self.current_project_path = project_path

        # Clear existing items
        self.clear()

        # Create root item
        root_item = QTreeWidgetItem([f"📁 {project_path.name}"])
        root_item.setExpanded(True)
        self.insertTopLevelItem(0, root_item)

        # TODO: Recursively load directory structure
        # For now, add placeholder items
        placeholder_files = [
            "📄 research-plan.md",
            "📄 data-analysis.ipynb",
            "📄 final-report.docx",
            "📄 sources.bib"
        ]

        for file in placeholder_files:
            root_item.addChild(QTreeWidgetItem([file]))

        # Update status
        self.update_status(f"Loaded project: {project_path.name}")

    def on_item_double_clicked(self, item, column):
        """Handle item double-click events."""
        item_text = item.text(column)

        if item_text.startswith("📄"):
            # Extract filename (remove emoji)
            filename = item_text[2:]  # Remove "📄 " prefix
            self.file_opened.emit(filename)

        elif item_text.startswith("📁") and item_text != "📁 Agentz Projects":
            # Extract project name (remove emoji)
            project_name = item_text[2:]  # Remove "📁 " prefix
            self.project_opened.emit(project_name)

    def update_status(self, message: str):
        """Update the explorer status."""
        # TODO: Show status in a status bar or tooltip
        print(f"File Explorer: {message}")

    def refresh(self):
        """Refresh the file explorer content."""
        if self.current_project_path:
            self.load_project(self.current_project_path)
        else:
            self.load_initial_content()
