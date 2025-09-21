"""
Editor Widget

This module provides a rich text editor widget for viewing and editing documents.
"""

from PyQt6.QtWidgets import QTextEdit, QVBoxLayout, QWidget, QFileDialog, QMessageBox
from PyQt6.QtCore import pyqtSignal, Qt, QTimer
from PyQt6.QtGui import QFont, QTextDocument
from pathlib import Path
import os


class EditorWidget(QTextEdit):
    """Rich text editor widget for document editing."""

    content_changed = pyqtSignal(str)  # Emitted when content changes
    file_saved = pyqtSignal(str)       # Emitted when file is saved

    def __init__(self, parent=None):
        """Initialize the editor widget."""
        super().__init__(parent)

        self.current_file_path = None
        self.is_modified = False
        self.auto_save_timer = None

        self.setup_ui()
        self.setup_connections()
        self.setup_auto_save()

    def setup_ui(self):
        """Set up the user interface."""
        # Set font
        font = QFont("Consolas", 10)
        self.setFont(font)

        # Set tab width
        self.setTabStopDistance(40)  # 4 spaces equivalent

        # Enable line wrapping
        self.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)

        # Set placeholder text
        self.setPlaceholderText("Open a file or start typing...")

        # Load initial content
        self.load_welcome_content()

    def setup_connections(self):
        """Set up signal-slot connections."""
        self.textChanged.connect(self.on_text_changed)

    def setup_auto_save(self):
        """Set up auto-save functionality."""
        # TODO: Get auto-save interval from config
        auto_save_interval = 30  # seconds

        self.auto_save_timer = QTimer(self)
        self.auto_save_timer.timeout.connect(self.auto_save)
        self.auto_save_timer.start(auto_save_interval * 1000)  # Convert to milliseconds

    def load_welcome_content(self):
        """Load welcome content into the editor."""
        welcome_text = """# Welcome to Agentz Editor

This is the main editor area where you can view and edit your research documents.

## Features Available:
• Syntax highlighting for multiple formats
• Markdown rendering
• Auto-save functionality
• Export options (PDF, HTML, DOCX)
• Search and replace
• Undo/redo with history

## Getting Started:
1. Create a new project using the file explorer
2. Start a conversation in the AI Assistant panel
3. Watch agent activities in the Agent Stream panel
4. Edit generated content here in the editor

## Example Content:
Here's some sample markdown content:

### Research Methodology
This section outlines the approach used for data collection and analysis.

### Key Findings
1. **Finding 1**: Important discovery about the research topic
2. **Finding 2**: Secondary discovery with implications
3. **Finding 3**: Tertiary finding requiring further investigation

### Conclusion
The research demonstrates significant findings that warrant further exploration.

---

*Word count: 284 | Reading time: 1 min 20 sec*

Happy researching! 🤖✨"""

        self.setPlainText(welcome_text)

    def open_file(self, file_path: str):
        """Open a file in the editor.

        Args:
            file_path: Path to the file to open
        """
        try:
            # Convert to Path object
            path = Path(file_path)

            # Check if file exists
            if not path.exists():
                QMessageBox.warning(
                    self, "File Not Found",
                    f"The file '{file_path}' does not exist."
                )
                return

            # Read file content
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Set content
            self.setPlainText(content)
            self.current_file_path = path
            self.is_modified = False

            # Update window title
            if self.parent():
                self.parent().setWindowTitle(f"Agentz - {path.name}")

            self.update_status(f"Opened: {path.name}")

        except Exception as e:
            QMessageBox.critical(
                self, "Error Opening File",
                f"Could not open file '{file_path}': {str(e)}"
            )

    def save_file(self):
        """Save the current file."""
        if not self.current_file_path:
            self.save_file_as()
            return

        try:
            with open(self.current_file_path, 'w', encoding='utf-8') as f:
                f.write(self.toPlainText())

            self.is_modified = False
            self.file_saved.emit(str(self.current_file_path))

            # Update window title
            if self.parent():
                self.parent().setWindowTitle(f"Agentz - {self.current_file_path.name}")

            self.update_status(f"Saved: {self.current_file_path.name}")

        except Exception as e:
            QMessageBox.critical(
                self, "Error Saving File",
                f"Could not save file: {str(e)}"
            )

    def save_file_as(self):
        """Save the current file with a new name."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save File As", str(self.current_file_path or Path.home()),
            "All Files (*)"
        )

        if file_path:
            self.current_file_path = Path(file_path)
            self.save_file()

    def export_as_pdf(self):
        """Export content as PDF."""
        # TODO: Implement PDF export using reportlab or similar
        QMessageBox.information(
            self, "Export PDF",
            "PDF export functionality will be implemented here."
        )

    def export_as_html(self):
        """Export content as HTML."""
        # TODO: Implement HTML export with styling
        QMessageBox.information(
            self, "Export HTML",
            "HTML export functionality will be implemented here."
        )

    def auto_save(self):
        """Auto-save the current content."""
        if self.is_modified and self.current_file_path:
            try:
                with open(self.current_file_path, 'w', encoding='utf-8') as f:
                    f.write(self.toPlainText())
                self.update_status("Auto-saved")
            except Exception as e:
                print(f"Auto-save failed: {e}")

    def on_text_changed(self):
        """Handle text change events."""
        self.is_modified = True

        # Update window title to show modification
        if self.current_file_path and self.parent():
            title = f"Agentz - {self.current_file_path.name}*"
            self.parent().setWindowTitle(title)

        # Emit content changed signal
        self.content_changed.emit(self.toPlainText())

    def update_status(self, message: str):
        """Update the editor status."""
        # TODO: Show status in main window status bar
        print(f"Editor: {message}")

    def get_word_count(self) -> int:
        """Get the word count of the current content."""
        text = self.toPlainText()
        return len(text.split())

    def get_reading_time(self, words_per_minute: int = 200) -> str:
        """Get estimated reading time for the content."""
        word_count = self.get_word_count()
        minutes = word_count / words_per_minute
        return f"{minutes:.1f} min"

    def search_text(self, query: str, case_sensitive: bool = False):
        """Search for text in the document."""
        # TODO: Implement search functionality
        cursor = self.textCursor()

        if not case_sensitive:
            text = self.toPlainText().lower()
            query = query.lower()
        else:
            text = self.toPlainText()

        # Find all occurrences
        count = text.count(query)

        if count > 0:
            self.update_status(f"Found {count} occurrence(s) of '{query}'")
        else:
            self.update_status(f"Text '{query}' not found")

    def replace_text(self, old_text: str, new_text: str, replace_all: bool = False):
        """Replace text in the document."""
        # TODO: Implement replace functionality
        if replace_all:
            content = self.toPlainText().replace(old_text, new_text)
            self.setPlainText(content)
            self.update_status(f"Replaced all occurrences of '{old_text}'")
        else:
            # Replace first occurrence
            cursor = self.textCursor()
            if cursor.hasSelection():
                cursor.insertText(new_text)
                self.update_status("Replaced selected text")

    def undo(self):
        """Undo the last action."""
        if self.document().isUndoAvailable():
            self.document().undo()
            self.update_status("Undid last action")

    def redo(self):
        """Redo the last undone action."""
        if self.document().isRedoAvailable():
            self.document().redo()
            self.update_status("Redid last action")

    def cut(self):
        """Cut selected text."""
        super().cut()
        self.update_status("Cut selected text")

    def copy(self):
        """Copy selected text."""
        super().copy()
        self.update_status("Copied selected text")

    def paste(self):
        """Paste text from clipboard."""
        super().paste()
        self.update_status("Pasted text")

    def get_current_file_name(self) -> str:
        """Get the name of the currently open file."""
        if self.current_file_path:
            return self.current_file_path.name
        return "Untitled"

    def is_file_modified(self) -> bool:
        """Check if the current file has unsaved changes."""
        return self.is_modified
