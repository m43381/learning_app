"""Manages section switching and main window layout."""
from PySide6.QtWidgets import QStackedWidget, QWidget, QVBoxLayout, QStatusBar
from PySide6.QtCore import Qt
from core.abstract_section import AbstractSection
from core.signal_bus import SignalBus


class SectionManager(QWidget):
    """Manages all sections and handles switching between them."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.sections = {}
        self.stack = QStackedWidget()
        self.status_bar = QStatusBar()
        self.signal_bus = SignalBus()
        
        self.setup_ui()
        self.connect_signals()
    
    def setup_ui(self):
        """Setup the main layout."""
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        layout.addWidget(self.stack)
        layout.addWidget(self.status_bar)
        
        self.setLayout(layout)
        
        # Set status bar style
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background-color: #2b2b2b;
                color: #ffffff;
                padding: 2px;
            }
        """)
    
    def connect_signals(self):
        """Connect global signals."""
        self.signal_bus.show_status_message.connect(self.show_status_message)
    
    def add_section(self, name: str, section: AbstractSection):
        """Add a section to the manager."""
        if name not in self.sections:
            self.sections[name] = section
            self.stack.addWidget(section)
            section.switch_section.connect(self.switch_to_section)
    
    def switch_to_section(self, name: str):
        """Switch to a specific section."""
        if name in self.sections:
            # Call on_exit for current section
            current = self.current_section()
            if current:
                current.on_exit()
            
            # Switch to new section
            self.stack.setCurrentWidget(self.sections[name])
            
            # Call on_enter for new section
            self.sections[name].on_enter()
            
            # Update status
            self.show_status_message(f"Переключено на раздел: {self.sections[name].get_section_name()}", 2000)
    
    def current_section(self) -> AbstractSection:
        """Return the currently active section."""
        current = self.stack.currentWidget()
        if current:
            return current
        return None
    
    def show_status_message(self, message: str, timeout: int = 3000):
        """Show a message in the status bar."""
        self.status_bar.showMessage(message, timeout)