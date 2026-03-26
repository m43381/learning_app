"""Abstract base class for all sections."""
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal


class AbstractSection(QWidget):
    """Base class for all application sections."""
    
    # Signal emitted when section wants to switch to another section
    switch_section = Signal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface. Must be overridden."""
        raise NotImplementedError("Subclasses must implement setup_ui()")
    
    def on_enter(self):
        """Called when this section becomes active."""
        pass
    
    def on_exit(self):
        """Called when this section is about to be deactivated."""
        pass
    
    def get_section_name(self) -> str:
        """Return the name of this section."""
        raise NotImplementedError("Subclasses must implement get_section_name()")