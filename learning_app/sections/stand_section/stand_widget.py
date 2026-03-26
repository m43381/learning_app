"""Main stand widget placeholder."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt
from core.abstract_section import AbstractSection
from ui.custom_button import CustomButton


class StandWidget(AbstractSection):
    """Stand simulation section."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
    
    def setup_ui(self):
        """Setup the stand UI."""
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("Стенд")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #ffffff;")
        layout.addWidget(title)
        
        # Placeholder message
        message = QLabel("Стенд в разработке\nСкоро здесь появится симуляция установки")
        message.setAlignment(Qt.AlignCenter)
        message.setStyleSheet("font-size: 16px; color: #888888;")
        layout.addWidget(message)
        
        # Back button
        back_btn = CustomButton("Назад", "←")
        back_btn.clicked.connect(lambda: self.switch_section.emit("menu"))
        layout.addWidget(back_btn)
        
        self.setLayout(layout)
    
    def get_section_name(self) -> str:
        return "Стенд"