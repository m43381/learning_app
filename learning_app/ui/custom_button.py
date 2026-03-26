"""Custom styled button component."""
from PySide6.QtWidgets import QPushButton
from PySide6.QtCore import Qt


class CustomButton(QPushButton):
    """Custom button with consistent styling."""
    
    def __init__(self, text: str, icon: str = "", parent=None):
        super().__init__(text, parent)
        self.icon_text = icon
        self.setup_ui()
    
    def setup_ui(self):
        """Setup button styling."""
        if self.icon_text:
            self.setText(f"{self.icon_text}  {self.text()}")
        
        self.setMinimumHeight(50)
        self.setCursor(Qt.PointingHandCursor)
        
        self.setStyleSheet("""
            CustomButton {
                background-color: #3a6ea5;
                border: none;
                border-radius: 8px;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 10px 20px;
                margin: 5px;
            }
            CustomButton:hover {
                background-color: #4d7db8;
            }
            CustomButton:pressed {
                background-color: #2d5a8c;
            }
        """)