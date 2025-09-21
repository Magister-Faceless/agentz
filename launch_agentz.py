#!/usr/bin/env python3
"""
Launch the full Agentz application
"""

import sys
import traceback
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

print("🚀 Launching Agentz Application...")
print("=" * 50)

try:
    # Test individual imports first
    print("📦 Testing imports...")
    from PyQt6.QtWidgets import QApplication
    print("✅ PyQt6.QtWidgets imported")

    from agentz.config import AppConfig
    print("✅ Agentz config imported")

    from agentz.gui.main_window import MainWindow
    print("✅ MainWindow imported")

    print("🎉 All imports successful!")

    # Create application
    app = QApplication(sys.argv)
    app.setApplicationName("Agentz")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Agentz Project")

    print("✅ QApplication created")

    # Create configuration
    config = AppConfig()
    print("✅ Configuration created")

    # Create main window
    main_window = MainWindow(config)
    print("✅ Main window created")

    print("🚀 Showing main window...")
    main_window.show()

    print("🎯 Agentz IDE launched successfully!")
    print("📋 Expected: Professional IDE interface with dockable panels")
    print("   - File Explorer (left)")
    print("   - Editor (center)")
    print("   - AI Assistant (right)")
    print("   - Agent Stream (bottom)")
    print("   - Menu Bar and Toolbar")

    sys.exit(app.exec())

except Exception as e:
    print(f"❌ Error launching application: {e}")
    print("\n🔍 Detailed traceback:")
    traceback.print_exc()
    sys.exit(1)
