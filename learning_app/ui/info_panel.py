"""Information panel for displaying instructions."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QFrame
from PySide6.QtCore import Qt


class InfoPanel(QWidget):
    """Panel for showing instructions and information."""
    
    def __init__(self, title: str = "Информация", parent=None):
        super().__init__(parent)
        self.title = title
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the info panel UI."""
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Title
        self.title_label = QLabel(self.title)
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #ffffff;
            background-color: #3a6ea5;
            padding: 5px;
            border-radius: 4px;
        """)
        layout.addWidget(self.title_label)
        
        # Content
        self.content = QTextEdit()
        self.content.setReadOnly(True)
        self.content.setStyleSheet("""
            QTextEdit {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 1px solid #3a6ea5;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        layout.addWidget(self.content)
        
        self.setLayout(layout)
        
        # Panel styling
        self.setStyleSheet("""
            InfoPanel {
                background-color: #1e1e1e;
                border: 1px solid #3a6ea5;
                border-radius: 6px;
            }
        """)
    
    def set_text(self, text: str):
        """Set the content text."""
        self.content.setPlainText(text)
    
    def append_text(self, text: str):
        """Append text to the content."""
        self.content.append(text)
    
    def clear(self):
        """Clear the content."""
        self.content.clear()