"""
Session Manager

This module manages user sessions and application state persistence.
"""

from PyQt6.QtCore import QObject, pyqtSignal, QTimer
from pathlib import Path
from typing import Dict, Any, Optional
import json
import datetime


class SessionManager(QObject):
    """Manages user sessions and application state."""

    # Signals
    session_loaded = pyqtSignal(dict)  # session_data
    session_saved = pyqtSignal(dict)   # session_data
    session_error = pyqtSignal(str)    # error_message

    def __init__(self, session_dir: Optional[Path] = None):
        """Initialize the session manager.

        Args:
            session_dir: Directory to store session files
        """
        super().__init__()

        self.session_dir = session_dir or Path.home() / ".agentz" / "sessions"
        self.current_session = None
        self.auto_save_timer = None
        self.auto_save_enabled = True

        # Create session directory
        self.session_dir.mkdir(parents=True, exist_ok=True)

        # Setup auto-save
        self.setup_auto_save()

    def setup_auto_save(self):
        """Set up automatic session saving."""
        self.auto_save_timer = QTimer(self)
        self.auto_save_timer.timeout.connect(self.save_current_session)
        self.auto_save_timer.start(30000)  # Auto-save every 30 seconds

    def create_session(self, session_name: str = None) -> str:
        """Create a new session.

        Args:
            session_name: Optional name for the session

        Returns:
            Session ID
        """
        if not session_name:
            session_name = f"session_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"

        session_id = f"{session_name}_{id(self)}"

        self.current_session = {
            "session_id": session_id,
            "name": session_name,
            "created": datetime.datetime.now().isoformat(),
            "last_saved": datetime.datetime.now().isoformat(),
            "data": {
                "windows": {},
                "projects": [],
                "settings": {},
                "history": []
            }
        }

        return session_id

    def load_session(self, session_name: str) -> bool:
        """Load a session from disk.

        Args:
            session_name: Name of the session to load

        Returns:
            True if session loaded successfully
        """
        try:
            session_file = self.session_dir / f"{session_name}.json"

            if not session_file.exists():
                self.session_error.emit(f"Session file not found: {session_name}")
                return False

            with open(session_file, 'r') as f:
                session_data = json.load(f)

            self.current_session = session_data
            self.session_loaded.emit(session_data)

            return True

        except Exception as e:
            self.session_error.emit(f"Error loading session: {str(e)}")
            return False

    def save_current_session(self) -> bool:
        """Save the current session to disk.

        Returns:
            True if session saved successfully
        """
        if not self.current_session:
            return False

        try:
            # Update last saved time
            self.current_session["last_saved"] = datetime.datetime.now().isoformat()

            # Save to file
            session_file = self.session_dir / f"{self.current_session['name']}.json"
            with open(session_file, 'w') as f:
                json.dump(self.current_session, f, indent=2)

            self.session_saved.emit(self.current_session)
            return True

        except Exception as e:
            self.session_error.emit(f"Error saving session: {str(e)}")
            return False

    def save_session_as(self, session_name: str) -> bool:
        """Save the current session with a new name.

        Args:
            session_name: New name for the session

        Returns:
            True if session saved successfully
        """
        if not self.current_session:
            return False

        # Update session name
        old_name = self.current_session.get("name", "")
        self.current_session["name"] = session_name

        success = self.save_current_session()

        if not success:
            # Revert name change on failure
            self.current_session["name"] = old_name

        return success

    def close_session(self):
        """Close the current session."""
        if self.current_session:
            # Auto-save before closing
            self.save_current_session()
            self.current_session = None

    def update_session_data(self, key: str, value: Any):
        """Update a piece of session data.

        Args:
            key: Data key
            value: Data value
        """
        if self.current_session:
            self.current_session["data"][key] = value

    def get_session_data(self, key: str) -> Any:
        """Get a piece of session data.

        Args:
            key: Data key

        Returns:
            Data value or None if not found
        """
        if self.current_session and "data" in self.current_session:
            return self.current_session["data"].get(key)
        return None

    def add_to_history(self, item: Dict[str, Any]):
        """Add an item to session history.

        Args:
            item: History item to add
        """
        if self.current_session:
            history = self.current_session["data"].get("history", [])
            history.append({
                **item,
                "timestamp": datetime.datetime.now().isoformat()
            })

            # Limit history size
            max_history = 100
            if len(history) > max_history:
                history = history[-max_history:]

            self.current_session["data"]["history"] = history

    def get_history(self) -> list:
        """Get session history.

        Returns:
            List of history items
        """
        if self.current_session and "data" in self.current_session:
            return self.current_session["data"].get("history", [])
        return []

    def clear_history(self):
        """Clear session history."""
        if self.current_session and "data" in self.current_session:
            self.current_session["data"]["history"] = []

    def list_sessions(self) -> list:
        """List all available sessions.

        Returns:
            List of session information dictionaries
        """
        sessions = []

        try:
            for session_file in self.session_dir.glob("*.json"):
                try:
                    with open(session_file, 'r') as f:
                        session_data = json.load(f)

                    sessions.append({
                        "name": session_data.get("name", session_file.stem),
                        "session_id": session_data.get("session_id", ""),
                        "created": session_data.get("created", ""),
                        "last_saved": session_data.get("last_saved", ""),
                        "file_path": str(session_file)
                    })

                except Exception:
                    # Skip corrupted session files
                    continue

        except Exception as e:
            self.session_error.emit(f"Error listing sessions: {str(e)}")

        return sorted(sessions, key=lambda x: x.get("last_saved", ""), reverse=True)

    def delete_session(self, session_name: str) -> bool:
        """Delete a session.

        Args:
            session_name: Name of session to delete

        Returns:
            True if session deleted successfully
        """
        try:
            session_file = self.session_dir / f"{session_name}.json"

            if session_file.exists():
                session_file.unlink()
                return True
            else:
                return False

        except Exception as e:
            self.session_error.emit(f"Error deleting session: {str(e)}")
            return False

    def export_session(self, session_name: str, export_path: str) -> bool:
        """Export a session to a file.

        Args:
            session_name: Name of session to export
            export_path: Path to export to

        Returns:
            True if session exported successfully
        """
        try:
            session_file = self.session_dir / f"{session_name}.json"

            if not session_file.exists():
                return False

            # Copy file to export location
            export_file = Path(export_path)
            import shutil
            shutil.copy2(session_file, export_file)

            return True

        except Exception as e:
            self.session_error.emit(f"Error exporting session: {str(e)}")
            return False

    def import_session(self, import_path: str) -> Optional[str]:
        """Import a session from a file.

        Args:
            import_path: Path to session file to import

        Returns:
            Name of imported session, or None if failed
        """
        try:
            import_file = Path(import_path)

            if not import_file.exists():
                return None

            # Load session data
            with open(import_file, 'r') as f:
                session_data = json.load(f)

            # Generate new session name with timestamp
            original_name = session_data.get("name", import_file.stem)
            new_name = f"{original_name}_imported_{datetime.datetime.now().strftime('%H%M%S')}"

            session_data["name"] = new_name
            session_data["session_id"] = f"{new_name}_{id(self)}"
            session_data["imported"] = datetime.datetime.now().isoformat()

            # Save with new name
            new_file = self.session_dir / f"{new_name}.json"
            with open(new_file, 'w') as f:
                json.dump(session_data, f, indent=2)

            return new_name

        except Exception as e:
            self.session_error.emit(f"Error importing session: {str(e)}")
            return None

    def get_session_info(self, session_name: str) -> Optional[Dict[str, Any]]:
        """Get information about a session.

        Args:
            session_name: Name of the session

        Returns:
            Session information dictionary or None if not found
        """
        sessions = self.list_sessions()
        for session in sessions:
            if session["name"] == session_name:
                return session
        return None

    def set_auto_save_enabled(self, enabled: bool):
        """Enable or disable auto-save.

        Args:
            enabled: Whether to enable auto-save
        """
        self.auto_save_enabled = enabled

        if enabled and self.auto_save_timer:
            self.auto_save_timer.start()
        elif not enabled and self.auto_save_timer:
            self.auto_save_timer.stop()

    def cleanup_old_sessions(self, days_old: int = 30):
        """Clean up sessions older than specified days.

        Args:
            days_old: Age threshold in days
        """
        try:
            cutoff_date = datetime.datetime.now() - datetime.timedelta(days=days_old)

            cleaned_count = 0
            for session_file in self.session_dir.glob("*.json"):
                try:
                    # Check modification time
                    if session_file.stat().st_mtime < cutoff_date.timestamp():
                        session_file.unlink()
                        cleaned_count += 1

                except Exception:
                    continue

            if cleaned_count > 0:
                print(f"Cleaned up {cleaned_count} old sessions")

        except Exception as e:
            self.session_error.emit(f"Error cleaning up sessions: {str(e)}")
