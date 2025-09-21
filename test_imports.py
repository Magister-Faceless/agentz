#!/usr/bin/env python3
"""
Test individual imports to identify specific issues
"""

import sys
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_import(module_name, description):
    """Test importing a specific module"""
    try:
        exec(f"import {module_name}")
        print(f"✅ {description}")
        return True
    except Exception as e:
        print(f"❌ {description}: {e}")
        return False

def test_from_import(from_module, import_item, description):
    """Test importing from a specific module"""
    try:
        exec(f"from {from_module} import {import_item}")
        print(f"✅ {description}")
        return True
    except Exception as e:
        print(f"❌ {description}: {e}")
        return False

print("🧪 Testing Agentz Module Imports...")
print("=" * 50)

# Test basic imports
test_import("PyQt6.QtWidgets", "PyQt6 QtWidgets")
test_import("PyQt6.QtCore", "PyQt6 QtCore") 
test_import("PyQt6.QtGui", "PyQt6 QtGui")

print("\n📦 Testing Agentz Package Structure...")
test_import("agentz", "Agentz main package")
test_from_import("agentz", "config", "Agentz config module")

print("\n🎨 Testing GUI Components...")
test_import("agentz.gui", "GUI package")
test_import("agentz.gui.widgets", "Widgets package")

print("\n🔧 Testing Individual Widgets...")
test_from_import("agentz.gui.widgets", "FileExplorerWidget", "File Explorer Widget")
test_from_import("agentz.gui.widgets", "EditorWidget", "Editor Widget")
test_from_import("agentz.gui.widgets", "ChatWidget", "Chat Widget")
test_from_import("agentz.gui.widgets", "AgentStreamWidget", "Agent Stream Widget")
test_from_import("agentz.gui.widgets", "StatusBarWidget", "Status Bar Widget")
test_from_import("agentz.gui.widgets", "ToolbarWidget", "Toolbar Widget")

print("\n🏠 Testing Main Window...")
test_from_import("agentz.gui", "MainWindow", "Main Window")

print("\n⚙️ Testing Backend Components...")
test_import("agentz.backend", "Backend package")
test_from_import("agentz.backend", "AgentManager", "Agent Manager")
test_from_import("agentz.backend", "StreamManager", "Stream Manager")
test_from_import("agentz.backend", "FileManager", "File Manager")

print("\n🔧 Testing Services...")
test_import("agentz.services", "Services package")
test_from_import("agentz.services", "WorkspaceManager", "Workspace Manager")
test_from_import("agentz.services", "SessionManager", "Session Manager")

print("\n" + "=" * 50)
print("Import testing complete!")
