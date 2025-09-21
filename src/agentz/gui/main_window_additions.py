# Additional methods for MainWindow class
# These methods should be added to the MainWindow class in main_window.py

def setup_toolbar(self):
    """Set up the toolbar."""
    self.toolbar = ToolbarWidget(self)
    self.addToolBar(self.toolbar)

    # Connect toolbar signals
    self.toolbar.action_triggered.connect(self.on_toolbar_action)
    self.toolbar.theme_changed.connect(self.on_theme_changed)
    self.toolbar.project_selected.connect(self.on_project_selected)

def setup_status_bar(self):
    """Set up the status bar."""
    self.status_bar = StatusBarWidget(self)
    self.setStatusBar(self.status_bar)
