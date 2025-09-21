#!/usr/bin/env python3
"""
Simple test to verify Agentz application can launch
"""

import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

try:
    from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel
    from PyQt6.QtCore import Qt
    
    print("✅ PyQt6 imports successful")
    
    # Test basic PyQt6 functionality
    app = QApplication(sys.argv)
    
    window = QMainWindow()
    window.setWindowTitle("Agentz Test")
    window.setGeometry(100, 100, 800, 600)
    
    label = QLabel("🎉 Agentz Test Window - PyQt6 Working!", window)
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    window.setCentralWidget(label)
    
    print("✅ Basic PyQt6 window created")
    
    # Test agentz imports
    try:
        from agentz.config import AppConfig
        print("✅ Agentz config import successful")
        
        from agentz.gui.main_window import MainWindow
        print("✅ Agentz main window import successful")
        
        # Create config
        config = AppConfig()
        print("✅ Agentz config created")
        
        # Create main window
        main_window = MainWindow(config)
        print("✅ Agentz main window created")
        
        window.close()
        main_window.show()
        
        print("🚀 Launching Agentz application...")
        sys.exit(app.exec())
        
    except Exception as e:
        print(f"❌ Agentz import error: {e}")
        print("🔧 Showing basic test window instead...")
        
        window.show()
        sys.exit(app.exec())
        
except Exception as e:
    print(f"❌ PyQt6 error: {e}")
    print("Please check PyQt6 installation")
    sys.exit(1)
