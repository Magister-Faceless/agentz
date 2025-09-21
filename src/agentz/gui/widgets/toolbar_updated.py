"""
Toolbar Widget

This module provides a toolbar widget with common application actions.
"""

from PyQt6.QtWidgets import QToolBar, QAction, QComboBox, QLabel
from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtGui import QIcon, QKeySequence
from typing import List, Dict, Any


class ToolbarWidget(QToolBar):
    """Toolbar widget with common application actions."""

    # Signals
    action_triggered = pyqtSignal(str)  # Action name
    theme_changed = pyqtSignal(str)     # Theme name
    project_selected = pyqtSignal(str)  # Project name

    def __init__(self, parent=None):
        """Initialize the toolbar widget."""
        super().__init__("Main Toolbar", parent)

        self.actions = {}
        self.theme_combo = None
        self.project_combo = None

        self.setup_ui()
        self.setup_actions()
        self.setup_connections()

    def setup_ui(self):
        """Set up the toolbar UI."""
        # Set toolbar properties
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        self.setMovable(False)
        self.setFloatable(False)

        # Add spacer
        spacer = self.addWidget(QLabel(" "))
        spacer.setMinimumWidth(10)

    def setup_actions(self):
        """Set up toolbar actions."""

        # New Project action
        self.add_action(
            "new_project",
            "New Project",
            "Create a new research project",
            "Ctrl+N"
        )

        # Open Project action
        self.add_action(
            "open_project",
            "Open Project",
            "Open an existing project",
            "Ctrl+O"
        )

        # Save action
        self.add_action(
            "save",
            "Save",
            "Save current file",
            "Ctrl+S"
        )

        self.addSeparator()

        # Run Agent action
        self.add_action(
            "run_agent",
            "Run Agent",
            "Start agent execution",
            "F5"
        )

        # Stop Agent action
        self.add_action(
            "stop_agent",
            "Stop Agent",
            "Stop current agent execution",
            "Shift+F5"
        )

        self.addSeparator()

        # Theme selector
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Default Light", "Dark"])
        self.theme_combo.setMaximumWidth(120)
        self.theme_combo.setToolTip("Select application theme")
        self.addWidget(QLabel("Theme:"))
        self.addWidget(self.theme_combo)

        # Project selector
        self.project_combo = QComboBox()
        self.project_combo.setMaximumWidth(150)
        self.project_combo.setToolTip("Select active project")
        self.addWidget(QLabel("Project:"))
        self.addWidget(self.project_combo)

        self.addSeparator()

        # Settings action
        self.add_action(
            "settings",
            "Settings",
            "Open application settings",
            "Ctrl+,"
        )

        # Help action
        self.add_action(
            "help",
            "Help",
            "Show help and documentation",
            "F1"
        )

    def setup_connections(self):
        """Set up signal-slot connections."""

        # Connect action triggers
        for action_name, action in self.actions.items():
            action.triggered.connect(
                lambda checked, name=action_name: self.on_action_triggered(name)
            )

        # Connect theme combo
        if self.theme_combo:
            self.theme_combo.currentTextChanged.connect(self.on_theme_changed)

        # Connect project combo
        if self.project_combo:
            self.project_combo.currentTextChanged.connect(self.on_project_changed)

    def add_action(self, name: str, text: str, tooltip: str, shortcut: str = None):
        """Add an action to the toolbar.

        Args:
            name: Internal action name
            text: Display text
            tooltip: Tooltip text
            shortcut: Keyboard shortcut
        """
        action = QAction(text, self)
        action.setToolTip(tooltip)

        if shortcut:
            action.setShortcut(shortcut)

        self.addAction(action)
        self.actions[name] = action

        return action

    def on_action_triggered(self, action_name: str):
        """Handle action triggered events."""
        self.action_triggered.emit(action_name)

    def on_theme_changed(self, theme_name: str):
        """Handle theme selection changes."""
        self.theme_changed.emit(theme_name)

    def on_project_changed(self, project_name: str):
        """Handle project selection changes."""
        self.project_selected.emit(project_name)

    def set_theme(self, theme_name: str):
        """Set the current theme in the combo box."""
        if self.theme_combo:
            index = self.theme_combo.findText(theme_name)
            if index >= 0:
                self.theme_combo.setCurrentIndex(index)

    def set_projects(self, projects: List[str]):
        """Set available projects in the combo box."""
        if self.project_combo:
            self.project_combo.clear()
            self.project_combo.addItems(projects)

    def set_current_project(self, project_name: str):
        """Set the current project in the combo box."""
        if self.project_combo:
            index = self.project_combo.findText(project_name)
            if index >= 0:
                self.project_combo.setCurrentIndex(index)

    def enable_action(self, action_name: str, enabled: bool):
        """Enable or disable a toolbar action."""
        if action_name in self.actions:
            self.actions[action_name].setEnabled(enabled)

    def set_action_text(self, action_name: str, text: str):
        """Set the text of a toolbar action."""
        if action_name in self.actions:
            self.actions[action_name].setText(text)

    def update_project_list(self, projects: List[str]):
        """Update the list of available projects."""
        current_project = self.get_current_project()
        self.set_projects(projects)

        if current_project and current_project in projects:
            self.set_current_project(current_project)

    def get_current_project(self) -> str:
        """Get the currently selected project."""
        if self.project_combo:
            return self.project_combo.currentText()
        return ""

    def get_current_theme(self) -> str:
        """Get the currently selected theme."""
        if self.theme_combo:
            return self.theme_combo.currentText()
        return "Default Light"

    def show_progress_action(self, action_name: str, show_progress: bool):
        """Show or hide progress indicator for an action."""
        if action_name in self.actions:
            action = self.actions[action_name]

            if show_progress:
                action.setText(f"{action_name}...")
                action.setEnabled(False)
            else:
                action.setText(action_name)
                action.setEnabled(True)
