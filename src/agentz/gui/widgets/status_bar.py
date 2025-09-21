"""
Status Bar Widget

This module provides a status bar widget for displaying application status.
"""

from PyQt6.QtWidgets import QStatusBar, QLabel, QProgressBar, QHBoxLayout
from PyQt6.QtCore import pyqtSignal, Qt, QTimer
from typing import Optional


class StatusBarWidget(QStatusBar):
    """Status bar widget for displaying application status."""

    def __init__(self, parent=None):
        """Initialize the status bar widget."""
        super().__init__(parent)

        self.progress_bar = None
        self.status_label = None
        self.time_label = None

        self.setup_ui()

    def setup_ui(self):
        """Set up the status bar UI."""
        # Status message label (left side)
        self.status_label = QLabel("Ready")
        self.status_label.setMinimumWidth(200)
        self.addWidget(self.status_label)

        # Spacer
        self.addPermanentWidget(QLabel("  "))  # Spacer

        # Progress bar (center)
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)  # Hidden by default
        self.progress_bar.setMaximumWidth(200)
        self.addPermanentWidget(self.progress_bar)

        # Spacer
        self.addPermanentWidget(QLabel("  "))

        # Time label (right side)
        self.time_label = QLabel()
        self.time_label.setMinimumWidth(100)
        self.addPermanentWidget(self.time_label)

        # Start time update timer
        self.time_timer = QTimer(self)
        self.time_timer.timeout.connect(self.update_time)
        self.time_timer.start(1000)  # Update every second

        # Initial time update
        self.update_time()

    def show_message(self, message: str, timeout: int = 0):
        """Show a status message.

        Args:
            message: Message to display
            timeout: Timeout in milliseconds (0 for permanent)
        """
        self.status_label.setText(message)

        if timeout > 0:
            QTimer.singleShot(timeout, lambda: self.clear_message())

    def clear_message(self):
        """Clear the current status message."""
        self.status_label.setText("Ready")

    def show_progress(self, value: int, maximum: int = 100, message: str = ""):
        """Show progress bar.

        Args:
            value: Current progress value
            maximum: Maximum progress value
            message: Optional progress message
        """
        if not self.progress_bar:
            return

        self.progress_bar.setVisible(True)
        self.progress_bar.setMaximum(maximum)
        self.progress_bar.setValue(value)

        if message:
            self.status_label.setText(message)

    def hide_progress(self):
        """Hide the progress bar."""
        if self.progress_bar:
            self.progress_bar.setVisible(False)

        self.status_label.setText("Ready")

    def update_time(self):
        """Update the time display."""
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        self.time_label.setText(current_time)

    def set_project_info(self, project_name: str, file_count: int = 0):
        """Set project information in status bar."""
        if file_count > 0:
            info_text = f"Project: {project_name} | Files: {file_count}"
        else:
            info_text = f"Project: {project_name}"

        # Show as permanent message
        self.status_label.setText(info_text)

    def set_mode_info(self, mode: str):
        """Set mode information (e.g., 'Research Mode', 'Analysis Mode')."""
        self.show_message(f"Mode: {mode}", 3000)

    def show_file_info(self, file_path: str, line_count: int = 0, word_count: int = 0):
        """Show file information."""
        info_parts = []
        if line_count > 0:
            info_parts.append(f"Lines: {line_count}")
        if word_count > 0:
            info_parts.append(f"Words: {word_count}")

        if info_parts:
            info_text = f"File: {file_path} | {' | '.join(info_parts)}"
        else:
            info_text = f"File: {file_path}"

        self.show_message(info_text, 5000)
