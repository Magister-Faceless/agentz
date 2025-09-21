"""
Agentz GUI Styling and Themes

This module provides styling and theming functionality for the Agentz PyQt6 application.
"""

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from typing import Dict, Any

# Default stylesheet
DEFAULT_STYLESHEET = """
/* Main Application Styles */
QMainWindow {
    background-color: #f8f9fa;
    border: none;
}

/* Menu Bar */
QMenuBar {
    background-color: #ffffff;
    border-bottom: 1px solid #e1e5e9;
    padding: 2px;
}

QMenuBar::item {
    padding: 8px 12px;
    margin: 2px;
    border-radius: 4px;
}

QMenuBar::item:selected {
    background-color: #e3f2fd;
}

/* Dock Widgets */
QDockWidget {
    titlebar-close-icon: url(:/icons/close.png);
    titlebar-normal-icon: url(:/icons/undock.png);
}

QDockWidget::title {
    text-align: left;
    background-color: #f1f3f4;
    padding: 8px;
    border-bottom: 1px solid #dadce0;
    font-weight: bold;
}

QDockWidget::close-button,
QDockWidget::float-button {
    border: none;
    background: transparent;
    padding: 4px;
    border-radius: 2px;
}

QDockWidget::close-button:hover,
QDockWidget::float-button:hover {
    background-color: #e8eaed;
}

/* Tree Widget (File Explorer) */
QTreeWidget {
    background-color: #ffffff;
    border: 1px solid #e1e5e9;
    border-radius: 4px;
    selection-background-color: #e3f2fd;
    alternate-background-color: #fafbfc;
}

QTreeWidget::item {
    padding: 4px;
    border-bottom: 1px solid #f1f3f4;
}

QTreeWidget::item:selected {
    background-color: #e3f2fd;
    color: #1565c0;
}

QTreeWidget::item:hover {
    background-color: #f3e5f5;
}

/* Text Editor */
QTextEdit, QPlainTextEdit {
    background-color: #ffffff;
    border: 1px solid #e1e5e9;
    border-radius: 4px;
    padding: 8px;
    font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
    font-size: 11px;
    line-height: 1.4;
}

QTextEdit:focus, QPlainTextEdit:focus {
    border: 2px solid #2196f3;
}

/* List Widget (Chat) */
QListWidget {
    background-color: #ffffff;
    border: 1px solid #e1e5e9;
    border-radius: 4px;
    selection-background-color: #e3f2fd;
}

QListWidget::item {
    padding: 8px;
    border-bottom: 1px solid #f1f3f4;
}

QListWidget::item:selected {
    background-color: #e3f2fd;
    color: #1565c0;
}

QListWidget::item:hover {
    background-color: #f3e5f5;
}

/* Buttons */
QPushButton {
    background-color: #1976d2;
    color: #ffffff;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: 500;
    font-size: 10px;
}

QPushButton:hover {
    background-color: #1565c0;
}

QPushButton:pressed {
    background-color: #0d47a1;
}

QPushButton:disabled {
    background-color: #bdbdbd;
    color: #757575;
}

/* Tool Buttons */
QToolButton {
    background-color: transparent;
    border: none;
    padding: 4px;
    border-radius: 2px;
}

QToolButton:hover {
    background-color: #e3f2fd;
}

QToolButton:pressed {
    background-color: #bbdefb;
}

/* Status Bar */
QStatusBar {
    background-color: #f8f9fa;
    border-top: 1px solid #e1e5e9;
    padding: 4px;
}

QStatusBar::item {
    border: none;
}

/* Progress Bar */
QProgressBar {
    border: 1px solid #e1e5e9;
    border-radius: 4px;
    text-align: center;
    background-color: #ffffff;
}

QProgressBar::chunk {
    background-color: #2196f3;
    border-radius: 2px;
}

/* Input Fields */
QLineEdit, QComboBox, QSpinBox {
    background-color: #ffffff;
    border: 1px solid #e1e5e9;
    border-radius: 4px;
    padding: 6px 8px;
    font-size: 10px;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
    border: 2px solid #2196f3;
}

/* Scroll Bars */
QScrollBar:vertical {
    border: none;
    background-color: #f1f3f4;
    width: 12px;
    border-radius: 6px;
}

QScrollBar::handle:vertical {
    background-color: #bdbdbd;
    border-radius: 6px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background-color: #9e9e9e;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

QScrollBar:horizontal {
    border: none;
    background-color: #f1f3f4;
    height: 12px;
    border-radius: 6px;
}

QScrollBar::handle:horizontal {
    background-color: #bdbdbd;
    border-radius: 6px;
    min-width: 20px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #9e9e9e;
}
"""

# Dark theme stylesheet
DARK_STYLESHEET = """
/* Dark Theme - Main Application */
QMainWindow {
    background-color: #1a1a1a;
    color: #ffffff;
    border: none;
}

/* Menu Bar */
QMenuBar {
    background-color: #2d2d2d;
    border-bottom: 1px solid #404040;
    padding: 2px;
}

QMenuBar::item {
    padding: 8px 12px;
    margin: 2px;
    border-radius: 4px;
    color: #ffffff;
}

QMenuBar::item:selected {
    background-color: #404040;
}

/* Dock Widgets */
QDockWidget {
    titlebar-close-icon: url(:/icons/close.png);
    titlebar-normal-icon: url(:/icons/undock.png);
}

QDockWidget::title {
    text-align: left;
    background-color: #2d2d2d;
    padding: 8px;
    border-bottom: 1px solid #404040;
    font-weight: bold;
    color: #ffffff;
}

QDockWidget::close-button,
QDockWidget::float-button {
    border: none;
    background: transparent;
    padding: 4px;
    border-radius: 2px;
}

QDockWidget::close-button:hover,
QDockWidget::float-button:hover {
    background-color: #404040;
}

/* Tree Widget (File Explorer) */
QTreeWidget {
    background-color: #2d2d2d;
    border: 1px solid #404040;
    border-radius: 4px;
    selection-background-color: #404040;
    alternate-background-color: #333333;
    color: #ffffff;
}

QTreeWidget::item {
    padding: 4px;
    border-bottom: 1px solid #404040;
    color: #ffffff;
}

QTreeWidget::item:selected {
    background-color: #404040;
    color: #ffffff;
}

QTreeWidget::item:hover {
    background-color: #404040;
}

/* Text Editor */
QTextEdit, QPlainTextEdit {
    background-color: #1e1e1e;
    border: 1px solid #404040;
    border-radius: 4px;
    padding: 8px;
    font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
    font-size: 11px;
    line-height: 1.4;
    color: #d4d4d4;
}

QTextEdit:focus, QPlainTextEdit:focus {
    border: 2px solid #007acc;
}

/* List Widget (Chat) */
QListWidget {
    background-color: #2d2d2d;
    border: 1px solid #404040;
    border-radius: 4px;
    selection-background-color: #404040;
    color: #ffffff;
}

QListWidget::item {
    padding: 8px;
    border-bottom: 1px solid #404040;
    color: #ffffff;
}

QListWidget::item:selected {
    background-color: #404040;
    color: #ffffff;
}

QListWidget::item:hover {
    background-color: #404040;
}

/* Buttons */
QPushButton {
    background-color: #007acc;
    color: #ffffff;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: 500;
    font-size: 10px;
}

QPushButton:hover {
    background-color: #106ebe;
}

QPushButton:pressed {
    background-color: #005a9e;
}

QPushButton:disabled {
    background-color: #404040;
    color: #808080;
}

/* Tool Buttons */
QToolButton {
    background-color: transparent;
    border: none;
    padding: 4px;
    border-radius: 2px;
    color: #ffffff;
}

QToolButton:hover {
    background-color: #404040;
}

QToolButton:pressed {
    background-color: #505050;
}

/* Status Bar */
QStatusBar {
    background-color: #2d2d2d;
    border-top: 1px solid #404040;
    padding: 4px;
    color: #ffffff;
}

QStatusBar::item {
    border: none;
}

/* Progress Bar */
QProgressBar {
    border: 1px solid #404040;
    border-radius: 4px;
    text-align: center;
    background-color: #2d2d2d;
    color: #ffffff;
}

QProgressBar::chunk {
    background-color: #007acc;
    border-radius: 2px;
}

/* Input Fields */
QLineEdit, QComboBox, QSpinBox {
    background-color: #2d2d2d;
    border: 1px solid #404040;
    border-radius: 4px;
    padding: 6px 8px;
    font-size: 10px;
    color: #ffffff;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
    border: 2px solid #007acc;
}

/* Scroll Bars */
QScrollBar:vertical {
    border: none;
    background-color: #2d2d2d;
    width: 12px;
    border-radius: 6px;
}

QScrollBar::handle:vertical {
    background-color: #505050;
    border-radius: 6px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background-color: #606060;
}

QScrollBar:horizontal {
    border: none;
    background-color: #2d2d2d;
    height: 12px;
    border-radius: 6px;
}

QScrollBar::handle:horizontal {
    background-color: #505050;
    border-radius: 6px;
    min-width: 20px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #606060;
}
"""

# Theme configurations
THEMES = {
    "default": {
        "stylesheet": DEFAULT_STYLESHEET,
        "name": "Default Light",
        "description": "Clean light theme with professional appearance"
    },
    "dark": {
        "stylesheet": DARK_STYLESHEET,
        "name": "Dark Mode",
        "description": "Dark theme for low-light environments"
    }
}

def apply_styles(app: QApplication, theme: str = "default") -> None:
    """Apply styling to the application.

    Args:
        app: The QApplication instance
        theme: Theme name to apply
    """
    if theme not in THEMES:
        theme = "default"

    app.setStyleSheet(THEMES[theme]["stylesheet"])

def get_available_themes() -> Dict[str, Dict[str, str]]:
    """Get dictionary of available themes.

    Returns:
        Dictionary mapping theme keys to theme info
    """
    return THEMES.copy()

def apply_theme_by_name(app: QApplication, theme_name: str) -> bool:
    """Apply a theme by its display name.

    Args:
        app: The QApplication instance
        theme_name: Display name of the theme

    Returns:
        True if theme was applied successfully
    """
    for theme_key, theme_info in THEMES.items():
        if theme_info["name"] == theme_name:
            apply_styles(app, theme_key)
            return True

    return False
