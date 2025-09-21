"""
Chat Widget

This module provides a chat interface widget for AI assistant interaction.
"""

from PyQt6.QtWidgets import (
    QListWidget, QVBoxLayout, QHBoxLayout, QWidget, QTextEdit,
    QPushButton, QLineEdit, QLabel, QSplitter, QListWidgetItem
)
from PyQt6.QtCore import pyqtSignal, Qt, QTimer
from PyQt6.QtGui import QFont, QTextDocument
from typing import Dict, Any, List
import datetime


class ChatMessage:
    """Represents a chat message."""

    def __init__(self, sender: str, content: str, timestamp: str = None):
        """Initialize a chat message.

        Args:
            sender: Who sent the message ("user" or "assistant")
            content: Message content
            timestamp: Message timestamp (auto-generated if None)
        """
        self.sender = sender
        self.content = content
        self.timestamp = timestamp or datetime.datetime.now().strftime("%H:%M:%S")

    def is_user(self) -> bool:
        """Check if this is a user message."""
        return self.sender == "user"

    def is_assistant(self) -> bool:
        """Check if this is an assistant message."""
        return self.sender == "assistant"


class ChatWidget(QWidget):
    """Chat interface widget for AI assistant interaction."""

    message_sent = pyqtSignal(str)  # Emitted when user sends a message
    agent_action_requested = pyqtSignal(str, dict)  # Emitted when agent action is requested

    def __init__(self, parent=None):
        """Initialize the chat widget."""
        super().__init__(parent)

        self.messages: List[ChatMessage] = []
        self.is_processing = False

        self.setup_ui()
        self.setup_connections()
        self.load_initial_messages()

    def setup_ui(self):
        """Set up the user interface."""
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header_layout = QHBoxLayout()

        header_label = QLabel("💬 AI Assistant")
        header_label.setStyleSheet("font-weight: bold; font-size: 12px; padding: 4px;")
        header_layout.addWidget(header_label)

        # New chat button
        self.new_chat_button = QPushButton("New Chat")
        self.new_chat_button.setMaximumWidth(80)
        self.new_chat_button.clicked.connect(self.new_chat)
        header_layout.addWidget(self.new_chat_button)

        main_layout.addLayout(header_layout)

        # Chat area splitter
        splitter = QSplitter(Qt.Orientation.Vertical)

        # Messages area
        self.messages_list = QListWidget()
        self.messages_list.setMinimumHeight(200)
        splitter.addWidget(self.messages_list)

        # Input area
        input_widget = QWidget()
        input_layout = QVBoxLayout(input_widget)

        # Input text area
        self.input_text = QTextEdit()
        self.input_text.setMaximumHeight(80)
        self.input_text.setPlaceholderText("Type your message here... (Ctrl+Enter to send)")
        input_layout.addWidget(self.input_text)

        # Button row
        button_layout = QHBoxLayout()

        self.send_button = QPushButton("Send")
        self.send_button.setStyleSheet("background-color: #007acc; color: white;")
        self.send_button.clicked.connect(self.send_message)
        button_layout.addWidget(self.send_button)

        # Quick actions
        quick_actions_label = QLabel("Quick Actions:")
        quick_actions_label.setStyleSheet("font-size: 10px; color: #666;")
        button_layout.addWidget(quick_actions_label)

        self.analyze_button = QPushButton("📊 Analyze")
        self.analyze_button.clicked.connect(lambda: self.quick_action("analyze"))
        button_layout.addWidget(self.analyze_button)

        self.write_button = QPushButton("📝 Write")
        self.write_button.clicked.connect(lambda: self.quick_action("write"))
        button_layout.addWidget(self.write_button)

        self.research_button = QPushButton("🔍 Research")
        self.research_button.clicked.connect(lambda: self.quick_action("research"))
        button_layout.addWidget(self.research_button)

        input_layout.addLayout(button_layout)
        splitter.addWidget(input_widget)

        # Set splitter proportions
        splitter.setSizes([400, 150])

        main_layout.addWidget(splitter)

    def setup_connections(self):
        """Set up signal-slot connections."""
        self.input_text.textChanged.connect(self.on_input_changed)

        # Handle Ctrl+Enter for sending messages
        from PyQt6.QtGui import QShortcut, QKeySequence
        shortcut = QShortcut(QKeySequence("Ctrl+Return"), self)
        shortcut.activated.connect(self.send_message)

    def load_initial_messages(self):
        """Load initial welcome messages."""
        welcome_messages = [
            ChatMessage("assistant", "🤖 AI Assistant"),
            ChatMessage("assistant", "How can I help you with your research today?"),
            ChatMessage("assistant", ""),
            ChatMessage("assistant", "💡 **Quick Actions:**"),
            ChatMessage("assistant", "• 📊 **Analyze Data** - Analyze datasets and generate insights"),
            ChatMessage("assistant", "• 📝 **Write Report** - Generate comprehensive reports"),
            ChatMessage("assistant", "• 🔍 **Literature Review** - Conduct systematic literature reviews"),
            ChatMessage("assistant", "• 📋 **Create Todo List** - Plan complex research projects"),
            ChatMessage("assistant", "• 💾 **Export Results** - Export findings in various formats"),
        ]

        for message in welcome_messages:
            self.add_message(message)

    def add_message(self, message: ChatMessage):
        """Add a message to the chat."""
        self.messages.append(message)

        # Create list item
        item = QListWidgetItem()

        # Format message content
        if message.sender == "user":
            item.setText(f"👤 [{message.timestamp}] {message.content}")
        else:
            item.setText(f"🤖 [{message.timestamp}] {message.content}")

        # Add to list
        self.messages_list.addItem(item)

        # Scroll to bottom
        self.messages_list.scrollToBottom()

    def send_message(self):
        """Send the current message."""
        if self.is_processing:
            return

        content = self.input_text.toPlainText().strip()
        if not content:
            return

        # Clear input
        self.input_text.clear()

        # Add user message
        user_message = ChatMessage("user", content)
        self.add_message(user_message)

        # Emit signal
        self.message_sent.emit(content)

        # Show processing indicator
        self.set_processing_state(True)

        # TODO: Process message through agent manager
        # For now, simulate response
        QTimer.singleShot(1000, lambda: self.simulate_response(content))

    def simulate_response(self, user_input: str):
        """Simulate AI response (placeholder)."""
        # This is a placeholder - will be replaced with actual agent integration
        responses = [
            f"I understand you want to: {user_input[:50]}...",
            "I'm processing your request...",
            "Let me think about that...",
            "That's an interesting question!",
        ]

        response = ChatMessage("assistant", "I'm currently in development mode. The full AI integration will be implemented soon! 🚧")
        self.add_message(response)

        self.set_processing_state(False)

    def quick_action(self, action: str):
        """Handle quick action button clicks."""
        actions = {
            "analyze": ("analyze_data", {"data_type": "general"}),
            "write": ("write_report", {"report_type": "general"}),
            "research": ("literature_review", {"topic": "general"})
        }

        if action in actions:
            action_name, action_data = actions[action]

            # Add user action message
            action_message = ChatMessage("user", f"Quick action: {action_name}")
            self.add_message(action_message)

            # Emit signal
            self.agent_action_requested.emit(action_name, action_data)

            # Show processing
            self.set_processing_state(True)

            # Simulate response
            QTimer.singleShot(1500, lambda: self.simulate_quick_action_response(action_name))

    def simulate_quick_action_response(self, action_name: str):
        """Simulate response to quick action."""
        response = ChatMessage("assistant", f"Executing {action_name}... (This is a placeholder - full implementation coming soon!)")
        self.add_message(response)
        self.set_processing_state(False)

    def set_processing_state(self, processing: bool):
        """Set the processing state of the chat."""
        self.is_processing = processing

        if processing:
            self.input_text.setEnabled(False)
            self.send_button.setText("Processing...")
            self.send_button.setEnabled(False)
        else:
            self.input_text.setEnabled(True)
            self.send_button.setText("Send")
            self.send_button.setEnabled(True)

    def on_input_changed(self):
        """Handle input text changes."""
        # Enable/disable send button based on content
        has_content = bool(self.input_text.toPlainText().strip())
        self.send_button.setEnabled(has_content and not self.is_processing)

    def new_chat(self):
        """Start a new chat conversation."""
        reply = self.show_confirmation(
            "New Chat",
            "Are you sure you want to start a new chat? This will clear the current conversation."
        )

        if reply:
            self.clear_chat()

    def clear_chat(self):
        """Clear the chat history."""
        self.messages.clear()
        self.messages_list.clear()
        self.load_initial_messages()

    def show_confirmation(self, title: str, message: str) -> bool:
        """Show a confirmation dialog."""
        from PyQt6.QtWidgets import QMessageBox

        reply = QMessageBox.question(
            self, title, message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        return reply == QMessageBox.StandardButton.Yes

    def export_chat(self):
        """Export chat history."""
        # TODO: Implement chat export functionality
        self.show_info("Export Chat", "Chat export will be implemented here.")

    def show_info(self, title: str, message: str):
        """Show an information message."""
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(self, title, message)

    def get_chat_history(self) -> List[ChatMessage]:
        """Get the current chat history."""
        return self.messages.copy()

    def set_chat_history(self, messages: List[ChatMessage]):
        """Set the chat history."""
        self.messages = messages
        self.messages_list.clear()

        for message in messages:
            self.add_message(message)
