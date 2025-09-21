"""
File Manager

This module handles file system operations and bridges between the virtual
filesystem used by agents and the real filesystem.
"""

from PyQt6.QtCore import QObject, pyqtSignal
from pathlib import Path
from typing import Dict, Any, Optional, List
import os
import shutil
import hashlib


class FileManager(QObject):
    """Manages file operations for the Agentz application."""

    # Signals
    file_created = pyqtSignal(str, str)  # file_path, content_type
    file_modified = pyqtSignal(str, str)  # file_path, content_type
    file_deleted = pyqtSignal(str)        # file_path
    file_error = pyqtSignal(str, str)     # operation, error_message

    def __init__(self, workspace_root: Optional[Path] = None):
        """Initialize the file manager.

        Args:
            workspace_root: Root directory for file operations
        """
        super().__init__()

        self.workspace_root = workspace_root or Path.home() / "agentz_workspaces"
        self.virtual_files: Dict[str, str] = {}  # filename -> content
        self.allowed_extensions = {
            '.txt', '.md', '.py', '.js', '.html', '.css', '.json',
            '.xml', '.csv', '.xlsx', '.docx', '.pdf', '.tex'
        }
        self.max_file_size = 50 * 1024 * 1024  # 50MB

        # Create workspace directory
        self.workspace_root.mkdir(parents=True, exist_ok=True)

    def set_workspace_root(self, root_path: Path):
        """Set the workspace root directory."""
        self.workspace_root = root_path
        self.workspace_root.mkdir(parents=True, exist_ok=True)

    def is_path_allowed(self, file_path: Path) -> bool:
        """Check if a file path is allowed for operations."""
        try:
            # Check if path is within workspace
            resolved_path = file_path.resolve()
            workspace_resolved = self.workspace_root.resolve()

            # Ensure the path is within workspace (prevent directory traversal)
            if not str(resolved_path).startswith(str(workspace_resolved)):
                return False

            # Check file extension
            if file_path.suffix.lower() not in self.allowed_extensions:
                return False

            # Check if file exists and size
            if file_path.exists() and file_path.stat().st_size > self.max_file_size:
                return False

            return True

        except Exception:
            return False

    def create_file(self, file_path: str, content: str = "",
                   content_type: str = "text") -> bool:
        """Create a new file.

        Args:
            file_path: Path where to create the file
            content: Initial content for the file
            content_type: Type of content (text, binary, etc.)

        Returns:
            True if file created successfully
        """
        try:
            path = Path(file_path)

            # Check if path is allowed
            if not self.is_path_allowed(path):
                self.file_error.emit("create", f"Path not allowed: {file_path}")
                return False

            # Create directory if needed
            path.parent.mkdir(parents=True, exist_ok=True)

            # Write file
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

            # Add to virtual filesystem
            self.virtual_files[path.name] = content

            self.file_created.emit(str(path), content_type)
            return True

        except Exception as e:
            self.file_error.emit("create", str(e))
            return False

    def read_file(self, file_path: str) -> Optional[str]:
        """Read a file's content.

        Args:
            file_path: Path to the file to read

        Returns:
            File content as string, or None if error
        """
        try:
            path = Path(file_path)

            # Check if path is allowed
            if not self.is_path_allowed(path):
                self.file_error.emit("read", f"Path not allowed: {file_path}")
                return None

            if not path.exists():
                self.file_error.emit("read", f"File not found: {file_path}")
                return None

            # Read file
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Update virtual filesystem
            self.virtual_files[path.name] = content

            return content

        except Exception as e:
            self.file_error.emit("read", str(e))
            return None

    def update_file(self, file_path: str, content: str) -> bool:
        """Update an existing file.

        Args:
            file_path: Path to the file to update
            content: New content for the file

        Returns:
            True if file updated successfully
        """
        try:
            path = Path(file_path)

            # Check if path is allowed
            if not self.is_path_allowed(path):
                self.file_error.emit("update", f"Path not allowed: {file_path}")
                return False

            if not path.exists():
                self.file_error.emit("update", f"File not found: {file_path}")
                return False

            # Update file
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

            # Update virtual filesystem
            self.virtual_files[path.name] = content

            self.file_modified.emit(str(path), "text")
            return True

        except Exception as e:
            self.file_error.emit("update", str(e))
            return False

    def delete_file(self, file_path: str) -> bool:
        """Delete a file.

        Args:
            file_path: Path to the file to delete

        Returns:
            True if file deleted successfully
        """
        try:
            path = Path(file_path)

            # Check if path is allowed
            if not self.is_path_allowed(path):
                self.file_error.emit("delete", f"Path not allowed: {file_path}")
                return False

            if not path.exists():
                self.file_error.emit("delete", f"File not found: {file_path}")
                return False

            # Delete file
            path.unlink()

            # Remove from virtual filesystem
            if path.name in self.virtual_files:
                del self.virtual_files[path.name]

            self.file_deleted.emit(str(path))
            return True

        except Exception as e:
            self.file_error.emit("delete", str(e))
            return False

    def list_files(self, directory: str = None) -> List[Dict[str, Any]]:
        """List files in a directory.

        Args:
            directory: Directory to list (workspace root if None)

        Returns:
            List of file information dictionaries
        """
        try:
            search_dir = Path(directory) if directory else self.workspace_root

            # Check if path is allowed
            if not self.is_path_allowed(search_dir):
                self.file_error.emit("list", f"Directory not allowed: {directory}")
                return []

            if not search_dir.exists():
                return []

            files = []
            for item in search_dir.iterdir():
                if item.is_file():
                    files.append({
                        "name": item.name,
                        "path": str(item),
                        "size": item.stat().st_size,
                        "modified": item.stat().st_mtime,
                        "extension": item.suffix.lower()
                    })

            return files

        except Exception as e:
            self.file_error.emit("list", str(e))
            return []

    def copy_file(self, src_path: str, dest_path: str) -> bool:
        """Copy a file from source to destination.

        Args:
            src_path: Source file path
            dest_path: Destination file path

        Returns:
            True if file copied successfully
        """
        try:
            src = Path(src_path)
            dest = Path(dest_path)

            # Check if paths are allowed
            if not self.is_path_allowed(src) or not self.is_path_allowed(dest):
                self.file_error.emit("copy", "Paths not allowed")
                return False

            if not src.exists():
                self.file_error.emit("copy", f"Source file not found: {src_path}")
                return False

            # Create destination directory if needed
            dest.parent.mkdir(parents=True, exist_ok=True)

            # Copy file
            shutil.copy2(src, dest)

            self.file_created.emit(str(dest), "copy")
            return True

        except Exception as e:
            self.file_error.emit("copy", str(e))
            return False

    def move_file(self, src_path: str, dest_path: str) -> bool:
        """Move a file from source to destination.

        Args:
            src_path: Source file path
            dest_path: Destination file path

        Returns:
            True if file moved successfully
        """
        try:
            src = Path(src_path)
            dest = Path(dest_path)

            # Check if paths are allowed
            if not self.is_path_allowed(src) or not self.is_path_allowed(dest):
                self.file_error.emit("move", "Paths not allowed")
                return False

            if not src.exists():
                self.file_error.emit("move", f"Source file not found: {src_path}")
                return False

            # Create destination directory if needed
            dest.parent.mkdir(parents=True, exist_ok=True)

            # Move file
            shutil.move(src, dest)

            # Update virtual filesystem
            if src.name in self.virtual_files:
                self.virtual_files[dest.name] = self.virtual_files.pop(src.name)

            self.file_created.emit(str(dest), "move")
            return True

        except Exception as e:
            self.file_error.emit("move", str(e))
            return False

    def get_file_hash(self, file_path: str) -> Optional[str]:
        """Get the hash of a file.

        Args:
            file_path: Path to the file

        Returns:
            File hash as hexadecimal string, or None if error
        """
        try:
            path = Path(file_path)

            if not self.is_path_allowed(path) or not path.exists():
                return None

            # Calculate SHA256 hash
            hash_sha256 = hashlib.sha256()
            with open(path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_sha256.update(chunk)

            return hash_sha256.hexdigest()

        except Exception:
            return None

    def search_files(self, query: str, directory: str = None) -> List[Dict[str, Any]]:
        """Search for files containing the query text.

        Args:
            query: Search query
            directory: Directory to search in (workspace root if None)

        Returns:
            List of files containing the query
        """
        results = []
        search_dir = Path(directory) if directory else self.workspace_root

        try:
            for file_path in search_dir.rglob('*'):
                if file_path.is_file() and file_path.suffix in self.allowed_extensions:
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            if query.lower() in content.lower():
                                results.append({
                                    "path": str(file_path),
                                    "name": file_path.name,
                                    "matches": content.lower().count(query.lower())
                                })
                    except Exception:
                        # Skip files that can't be read
                        continue

        except Exception as e:
            self.file_error.emit("search", str(e))

        return results

    def export_virtual_file(self, filename: str, real_path: str) -> bool:
        """Export a virtual file to the real filesystem.

        Args:
            filename: Name of virtual file
            real_path: Real path to export to

        Returns:
            True if export successful
        """
        if filename not in self.virtual_files:
            self.file_error.emit("export", f"Virtual file not found: {filename}")
            return False

        try:
            path = Path(real_path)
            path.parent.mkdir(parents=True, exist_ok=True)

            with open(path, 'w', encoding='utf-8') as f:
                f.write(self.virtual_files[filename])

            return True

        except Exception as e:
            self.file_error.emit("export", str(e))
            return False

    def import_file_to_virtual(self, real_path: str, virtual_name: str = None) -> bool:
        """Import a real file into the virtual filesystem.

        Args:
            real_path: Path to real file
            virtual_name: Name for virtual file (defaults to real filename)

        Returns:
            True if import successful
        """
        try:
            path = Path(real_path)

            if not self.is_path_allowed(path) or not path.exists():
                self.file_error.emit("import", f"File not accessible: {real_path}")
                return False

            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            filename = virtual_name or path.name
            self.virtual_files[filename] = content

            return True

        except Exception as e:
            self.file_error.emit("import", str(e))
            return False
