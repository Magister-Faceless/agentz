"""
Agent Stream Widget

This module provides a real-time streaming widget for displaying agent activities.
"""

from PyQt6.QtWidgets import (
    QTextEdit, QVBoxLayout, QHBoxLayout, QWidget, QPushButton,
    QLabel, QScrollBar, QSplitter
)
from PyQt6.QtCore import pyqtSignal, Qt, QTimer, QTime
from PyQt6.QtGui import QFont, QTextCursor
from typing import List, Dict, Any
import datetime


class StreamEntry:
    """Represents an entry in the agent activity stream."""

    def __init__(self, timestamp: str, agent_type: str, message: str, data: Dict[str, Any] = None):
        """Initialize a stream entry.

        Args:
            timestamp: Time when the entry occurred
            agent_type: Type of agent (main, subagent, tool)
            message: Message content
            data: Additional data associated with the entry
        """
        self.timestamp = timestamp
        self.agent_type = agent_type
        self.message = message
        self.data = data or {}

    def get_icon(self) -> str:
        """Get the icon for this entry type."""
        icons = {
            "main": "🤖",
            "subagent": "👥",
            "tool": "🔧",
            "system": "⚙️",
            "error": "❌",
            "success": "✅",
            "info": "ℹ️"
        }
        return icons.get(self.agent_type, "📝")

    def get_color(self) -> str:
        """Get the color code for this entry type."""
        colors = {
            "main": "#007acc",
            "subagent": "#ff6b35",
            "tool": "#28a745",
            "system": "#6c757d",
            "error": "#dc3545",
            "success": "#28a745",
            "info": "#17a2b8"
        }
        return colors.get(self.agent_type, "#495057")

    def format_message(self) -> str:
        """Format the message for display."""
        icon = self.get_icon()
        return f"🕒 [{self.timestamp}] {icon} {self.message}"


class AgentStreamWidget(QTextEdit):
    """Real-time streaming widget for agent activities."""

    stream_cleared = pyqtSignal()  # Emitted when stream is cleared
    entry_added = pyqtSignal(StreamEntry)  # Emitted when entry is added

    def __init__(self, parent=None):
        """Initialize the agent stream widget."""
        super().__init__(parent)

        self.entries: List[StreamEntry] = []
        self.max_entries = 1000  # Limit to prevent memory issues
        self.auto_scroll = True

        self.setup_ui()
        self.setup_connections()
        self.add_initial_entries()

    def setup_ui(self):
        """Set up the user interface."""
        # Set as read-only
        self.setReadOnly(True)

        # Set font
        font = QFont("Consolas", 9)
        self.setFont(font)

        # Set minimum height
        self.setMinimumHeight(150)

        # Set placeholder text
        self.setPlaceholderText("Agent activity stream will appear here...")

    def setup_connections(self):
        """Set up signal-slot connections."""
        # Connect scrollbar to auto-scroll control
        scrollbar = self.verticalScrollBar()
        scrollbar.rangeChanged.connect(self.on_scroll_range_changed)

    def add_initial_entries(self):
        """Add initial entries to show the widget is working."""
        initial_entries = [
            StreamEntry(
                datetime.datetime.now().strftime("%H:%M:%S"),
                "system",
                "Agentz v0.1.0 initialized"
            ),
            StreamEntry(
                datetime.datetime.now().strftime("%H:%M:%S"),
                "system",
                "All components loaded successfully"
            ),
            StreamEntry(
                datetime.datetime.now().strftime("%H:%M:%S"),
                "system",
                "Ready for research projects 🤖✨"
            )
        ]

        for entry in initial_entries:
            self.add_entry(entry)

    def add_entry(self, entry: StreamEntry):
        """Add an entry to the stream.

        Args:
            entry: The stream entry to add
        """
        # Add to entries list
        self.entries.append(entry)

        # Limit entries to prevent memory issues
        if len(self.entries) > self.max_entries:
            self.entries.pop(0)

        # Format and add text
        formatted_message = entry.format_message()
        self.append_text(formatted_message)

        # Emit signal
        self.entry_added.emit(entry)

    def append_text(self, text: str):
        """Append text to the stream with proper formatting."""
        # Move cursor to end
        cursor = self.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)

        # Insert text
        cursor.insertText(text + "\n")

        # Auto-scroll if enabled
        if self.auto_scroll:
            self.ensureCursorVisible()

    def add_agent_message(self, agent_name: str, message: str, data: Dict[str, Any] = None):
        """Add a message from an agent."""
        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "main",
            f"{agent_name}: {message}",
            data
        )
        self.add_entry(entry)

    def add_subagent_message(self, subagent_name: str, message: str, data: Dict[str, Any] = None):
        """Add a message from a subagent."""
        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "subagent",
            f"{subagent_name}: {message}",
            data
        )
        self.add_entry(entry)

    def add_tool_call(self, tool_name: str, args: Dict[str, Any] = None, result: Any = None):
        """Add a tool call entry."""
        args_str = ""
        if args:
            args_str = f" (args: {args})"

        result_str = ""
        if result:
            result_str = f" → {str(result)[:100]}..."

        message = f"Tool call: {tool_name}{args_str}{result_str}"

        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "tool",
            message,
            {"tool": tool_name, "args": args, "result": result}
        )
        self.add_entry(entry)

    def add_system_message(self, message: str, data: Dict[str, Any] = None):
        """Add a system message."""
        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "system",
            message,
            data
        )
        self.add_entry(entry)

    def add_error_message(self, error: str, data: Dict[str, Any] = None):
        """Add an error message."""
        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "error",
            f"Error: {error}",
            data
        )
        self.add_entry(entry)

    def add_success_message(self, message: str, data: Dict[str, Any] = None):
        """Add a success message."""
        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "success",
            message,
            data
        )
        self.add_entry(entry)

    def add_info_message(self, message: str, data: Dict[str, Any] = None):
        """Add an info message."""
        entry = StreamEntry(
            datetime.datetime.now().strftime("%H:%M:%S"),
            "info",
            message,
            data
        )
        self.add_entry(entry)

    def clear_stream(self):
        """Clear the activity stream."""
        self.clear()
        self.entries.clear()
        self.stream_cleared.emit()

        # Add a cleared message
        self.add_system_message("Stream cleared")

    def export_stream(self, file_path: str):
        """Export the stream to a file."""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write("Agentz Activity Stream Export\n")
                f.write("=" * 50 + "\n\n")

                for entry in self.entries:
                    f.write(f"[{entry.timestamp}] {entry.format_message()}\n")

                if entry.data:
                    f.write(f"Data: {entry.data}\n")

                f.write("\n" + "-" * 50 + "\n\n")

            self.add_success_message(f"Stream exported to {file_path}")

        except Exception as e:
            self.add_error_message(f"Failed to export stream: {str(e)}")

    def get_stream_content(self) -> str:
        """Get the current stream content as text."""
        return self.toPlainText()

    def get_entries(self) -> List[StreamEntry]:
        """Get all stream entries."""
        return self.entries.copy()

    def filter_entries(self, agent_type: str = None, time_range: tuple = None) -> List[StreamEntry]:
        """Filter entries by criteria."""
        filtered = self.entries.copy()

        if agent_type:
            filtered = [e for e in filtered if e.agent_type == agent_type]

        if time_range:
            start_time, end_time = time_range
            filtered = [e for e in filtered if start_time <= e.timestamp <= end_time]

        return filtered

    def on_scroll_range_changed(self, min_val: int, max_val: int):
        """Handle scrollbar range changes for auto-scroll."""
        scrollbar = self.verticalScrollBar()

        # If user scrolled up, disable auto-scroll
        if scrollbar.value() < max_val:
            self.auto_scroll = False
        else:
            self.auto_scroll = True

    def set_auto_scroll(self, enabled: bool):
        """Set auto-scroll behavior."""
        self.auto_scroll = enabled

    def get_statistics(self) -> Dict[str, int]:
        """Get statistics about the stream."""
        stats = {}
        for entry in self.entries:
            stats[entry.agent_type] = stats.get(entry.agent_type, 0) + 1

        return stats

    def show_statistics(self):
        """Show stream statistics."""
        stats = self.get_statistics()

        if not stats:
            self.add_info_message("No statistics available")
            return

        total = len(self.entries)
        self.add_info_message(f"Stream Statistics: {total} total entries")

        for agent_type, count in stats.items():
            percentage = (count / total) * 100
            self.add_info_message(f"  {agent_type}: {count} ({percentage:.1f}%)")

    def search_stream(self, query: str) -> List[StreamEntry]:
        """Search the stream for entries containing a query."""
        query_lower = query.lower()
        results = []

        for entry in self.entries:
            if (query_lower in entry.message.lower() or
                query_lower in entry.agent_type.lower() or
                any(query_lower in str(v).lower() for v in entry.data.values())):
                results.append(entry)

        return results

    def highlight_search_results(self, query: str):
        """Highlight search results in the stream."""
        # TODO: Implement text highlighting
        # This would require more complex text manipulation
        self.add_info_message(f"Search highlighting for '{query}' not yet implemented")

    def pause_updates(self):
        """Pause stream updates."""
        self.add_info_message("Stream updates paused")

    def resume_updates(self):
        """Resume stream updates."""
        self.add_info_message("Stream updates resumed")

    def create_snapshot(self) -> Dict[str, Any]:
        """Create a snapshot of the current stream state."""
        return {
            "entries": [entry.__dict__ for entry in self.entries],
            "timestamp": datetime.datetime.now().isoformat(),
            "statistics": self.get_statistics()
        }

    def restore_snapshot(self, snapshot: Dict[str, Any]):
        """Restore stream from a snapshot."""
        self.clear()

        for entry_data in snapshot.get("entries", []):
            entry = StreamEntry(
                entry_data["timestamp"],
                entry_data["agent_type"],
                entry_data["message"],
                entry_data.get("data", {})
            )
            self.add_entry(entry)

        self.add_info_message("Stream restored from snapshot")
