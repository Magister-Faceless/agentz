"""
Workspace Manager

This module manages project workspaces and file organization.
"""

from PyQt6.QtCore import QObject, pyqtSignal
from pathlib import Path
from typing import Dict, Any, Optional, List
import json
import shutil


class WorkspaceManager(QObject):
    """Manages project workspaces and file organization."""

    # Signals
    workspace_created = pyqtSignal(str)  # workspace_path
    workspace_opened = pyqtSignal(str)   # workspace_path
    workspace_closed = pyqtSignal(str)   # workspace_path
    workspace_deleted = pyqtSignal(str)  # workspace_path

    def __init__(self, workspace_root: Optional[Path] = None):
        """Initialize the workspace manager.

        Args:
            workspace_root: Root directory for workspaces
        """
        super().__init__()

        self.workspace_root = workspace_root or Path.home() / "agentz_workspaces"
        self.current_workspace = None
        self.workspaces = {}  # name -> path mapping

        # Create workspace root if needed
        self.workspace_root.mkdir(parents=True, exist_ok=True)

        # Load existing workspaces
        self.load_workspaces()

    def load_workspaces(self):
        """Load existing workspaces from disk."""
        try:
            workspace_file = self.workspace_root / "workspaces.json"
            if workspace_file.exists():
                with open(workspace_file, 'r') as f:
                    self.workspaces = json.load(f)
        except Exception:
            # If loading fails, start with empty workspaces
            self.workspaces = {}

    def save_workspaces(self):
        """Save workspaces to disk."""
        try:
            workspace_file = self.workspace_root / "workspaces.json"
            with open(workspace_file, 'w') as f:
                json.dump(self.workspaces, f, indent=2)
        except Exception as e:
            print(f"Error saving workspaces: {e}")

    def create_workspace(self, name: str, description: str = "") -> Optional[Path]:
        """Create a new workspace.

        Args:
            name: Name of the workspace
            description: Optional description

        Returns:
            Path to created workspace, or None if failed
        """
        try:
            # Sanitize workspace name
            safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).rstrip()

            if not safe_name:
                return None

            # Create workspace directory
            workspace_path = self.workspace_root / safe_name
            workspace_path.mkdir(parents=True, exist_ok=True)

            # Create workspace metadata
            metadata = {
                "name": safe_name,
                "description": description,
                "created": str(Path.cwd()),
                "path": str(workspace_path)
            }

            # Save metadata
            metadata_file = workspace_path / "workspace.json"
            with open(metadata_file, 'w') as f:
                json.dump(metadata, f, indent=2)

            # Update workspaces registry
            self.workspaces[safe_name] = str(workspace_path)
            self.save_workspaces()

            self.workspace_created.emit(str(workspace_path))
            return workspace_path

        except Exception as e:
            print(f"Error creating workspace: {e}")
            return None

    def open_workspace(self, workspace_path: str) -> bool:
        """Open a workspace.

        Args:
            workspace_path: Path to the workspace

        Returns:
            True if workspace opened successfully
        """
        try:
            path = Path(workspace_path)

            if not path.exists():
                return False

            # Check if it's a valid workspace
            metadata_file = path / "workspace.json"
            if not metadata_file.exists():
                return False

            # Load metadata
            with open(metadata_file, 'r') as f:
                metadata = json.load(f)

            self.current_workspace = path
            self.workspace_opened.emit(str(path))

            return True

        except Exception as e:
            print(f"Error opening workspace: {e}")
            return False

    def close_workspace(self):
        """Close the current workspace."""
        if self.current_workspace:
            workspace_path = str(self.current_workspace)
            self.current_workspace = None
            self.workspace_closed.emit(workspace_path)

    def delete_workspace(self, workspace_name: str) -> bool:
        """Delete a workspace.

        Args:
            workspace_name: Name of workspace to delete

        Returns:
            True if workspace deleted successfully
        """
        try:
            if workspace_name not in self.workspaces:
                return False

            workspace_path = Path(self.workspaces[workspace_name])

            # Close if currently open
            if self.current_workspace and self.current_workspace == workspace_path:
                self.close_workspace()

            # Delete workspace directory
            if workspace_path.exists():
                shutil.rmtree(workspace_path)

            # Remove from registry
            del self.workspaces[workspace_name]
            self.save_workspaces()

            self.workspace_deleted.emit(workspace_path)
            return True

        except Exception as e:
            print(f"Error deleting workspace: {e}")
            return False

    def list_workspaces(self) -> List[Dict[str, Any]]:
        """List all available workspaces.

        Returns:
            List of workspace information dictionaries
        """
        workspaces = []

        for name, path_str in self.workspaces.items():
            path = Path(path_str)
            metadata_file = path / "workspace.json"

            try:
                if metadata_file.exists():
                    with open(metadata_file, 'r') as f:
                        metadata = json.load(f)

                    # Add file count
                    file_count = sum(1 for f in path.rglob('*') if f.is_file())

                    workspace_info = {
                        "name": name,
                        "path": path_str,
                        "description": metadata.get("description", ""),
                        "created": metadata.get("created", ""),
                        "file_count": file_count
                    }
                    workspaces.append(workspace_info)
                else:
                    # Fallback for workspaces without metadata
                    workspaces.append({
                        "name": name,
                        "path": path_str,
                        "description": "",
                        "created": "",
                        "file_count": 0
                    })

            except Exception:
                # Skip workspaces that can't be read
                continue

        return sorted(workspaces, key=lambda x: x["name"])

    def get_current_workspace(self) -> Optional[Path]:
        """Get the current workspace path."""
        return self.current_workspace

    def get_workspace_path(self, workspace_name: str) -> Optional[Path]:
        """Get the path for a workspace by name."""
        if workspace_name in self.workspaces:
            return Path(self.workspaces[workspace_name])
        return None

    def get_workspace_info(self, workspace_name: str) -> Optional[Dict[str, Any]]:
        """Get information about a workspace."""
        workspaces = self.list_workspaces()
        for workspace in workspaces:
            if workspace["name"] == workspace_name:
                return workspace
        return None

    def rename_workspace(self, old_name: str, new_name: str) -> bool:
        """Rename a workspace.

        Args:
            old_name: Current workspace name
            new_name: New workspace name

        Returns:
            True if workspace renamed successfully
        """
        try:
            if old_name not in self.workspaces:
                return False

            # Get the old path
            old_path = Path(self.workspaces[old_name])

            # Sanitize new name
            safe_new_name = "".join(c for c in new_name if c.isalnum() or c in (' ', '-', '_')).rstrip()

            if not safe_new_name:
                return False

            # Create new path
            new_path = self.workspace_root / safe_new_name

            # Rename directory
            old_path.rename(new_path)

            # Update metadata file
            metadata_file = new_path / "workspace.json"
            if metadata_file.exists():
                with open(metadata_file, 'r') as f:
                    metadata = json.load(f)

                metadata["name"] = safe_new_name

                with open(metadata_file, 'w') as f:
                    json.dump(metadata, f, indent=2)

            # Update registry
            self.workspaces[safe_new_name] = str(new_path)
            del self.workspaces[old_name]
            self.save_workspaces()

            # Update current workspace if needed
            if self.current_workspace and self.current_workspace == old_path:
                self.current_workspace = new_path

            return True

        except Exception as e:
            print(f"Error renaming workspace: {e}")
            return False
