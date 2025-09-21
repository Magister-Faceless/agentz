#!/usr/bin/env python3
"""
Agentz Main Application Entry Point

This is the main entry point for the Agentz desktop application.
It initializes the PyQt6 application, sets up the main window,
and starts the event loop.
"""

import sys
import os
from pathlib import Path

# Add src to path for imports
src_path = Path(__file__).parent.parent
sys.path.insert(0, str(src_path))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QIcon

from agentz.config import get_config
from agentz.gui.main_window import MainWindow
from agentz.gui.styles import apply_styles


def setup_exception_handling():
    """Set up global exception handling for the application."""

    def exception_hook(exctype, value, traceback):
        """Handle uncaught exceptions."""
        print(f"Uncaught exception: {exctype.__name__}: {value}")
        import traceback
        traceback.print_exception(exctype, value, traceback)

        # In a real application, you might want to show a dialog
        # or log to a file instead of just printing

    sys.excepthook = exception_hook


def setup_application():
    """Set up the QApplication instance with proper configuration."""

    # Create application instance
    app = QApplication(sys.argv)

    # Set application properties
    app.setApplicationName("Agentz")
    app.setApplicationVersion("0.1.0")
    app.setOrganizationName("Agentz")
    app.setOrganizationDomain("agentz.dev")

    # Set application icon if available
    icon_path = src_path / "resources" / "icons" / "app_icon.png"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))

    # Set high DPI scaling attributes for better display
    app.setAttribute(Qt.ApplicationAttribute.AA_EnableHighDpiScaling, True)
    app.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps, True)

    return app


def load_configuration():
    """Load application configuration."""
    config = get_config()

    # Load user config if available
    user_config_file = config.config_dir / "user_config.json"
    if user_config_file.exists():
        config.load_from_file(user_config_file)
        print(f"Loaded user configuration from {user_config_file}")

    return config


def initialize_logging(config):
    """Initialize logging for the application."""
    import logging

    # Create logs directory if it doesn't exist
    config.logs_dir.mkdir(parents=True, exist_ok=True)

    # Set up logging
    log_file = config.get_log_file("agentz")
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )

    logger = logging.getLogger(__name__)
    logger.info("Agentz application starting...")

    return logger


def create_main_window(config, logger):
    """Create and configure the main application window."""

    # Apply styling
    apply_styles(QApplication.instance(), config.ui.theme)

    # Create main window
    logger.info("Creating main window...")
    window = MainWindow(config)

    # Set window properties
    window.setWindowTitle(config.ui.window_title)
    window.resize(config.ui.window_width, config.ui.window_height)

    # Set minimum size
    window.setMinimumSize(config.ui.min_width, config.ui.min_height)

    logger.info("Main window created successfully")
    return window


def setup_signal_handlers(window, logger):
    """Set up signal handlers for clean shutdown."""

    def signal_handler(signum, frame):
        """Handle shutdown signals gracefully."""
        logger.info(f"Received signal {signum}, shutting down...")
        window.close()

    import signal

    # Handle common termination signals
    if hasattr(signal, 'SIGINT'):
        signal.signal(signal.SIGINT, signal_handler)  # Ctrl+C
    if hasattr(signal, 'SIGTERM'):
        signal.signal(signal.SIGTERM, signal_handler)  # Kill command


def show_startup_message(window, logger):
    """Show startup information to user."""
    logger.info("Agentz application ready")

    # Show welcome message in status bar
    window.statusBar().showMessage("Agentz started successfully. Ready for research!", 5000)

    # You could also show a welcome dialog or splash screen here
    # For now, we'll just log the successful startup


def main():
    """Main application entry point."""

    # Setup exception handling
    setup_exception_handling()

    # Create application
    app = setup_application()

    try:
        # Load configuration
        config = load_configuration()

        # Initialize logging
        logger = initialize_logging(config)

        # Create main window
        window = create_main_window(config, logger)

        # Setup signal handlers
        setup_signal_handlers(window, logger)

        # Show startup message
        show_startup_message(window, logger)

        # Show main window
        window.show()

        # Start event loop
        logger.info("Starting Qt event loop...")
        exit_code = app.exec()

        # Cleanup
        logger.info("Application shutting down...")

        return exit_code

    except Exception as e:
        print(f"Error starting Agentz: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    """Script entry point."""
    sys.exit(main())
