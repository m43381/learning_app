"""Test section placeholder."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt
from core.abstract_section import AbstractSection
from ui.custom_button import CustomButton


class TestSection(AbstractSection):
    """Test section placeholder."""
    
    def setup_ui(self):
        """Setup the test section UI."""
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("Тестирование")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #ffffff;")
        layout.addWidget(title)
        
        # Coming soon message
        message = QLabel("Раздел в разработке")
        message.setAlignment(Qt.AlignCenter)
        message.setStyleSheet("font-size: 18px; color: #888888;")
        layout.addWidget(message)
        
        # Back button
        back_btn = CustomButton("Назад", "←")
        back_btn.clicked.connect(lambda: self.switch_section.emit("menu"))
        layout.addWidget(back_btn)
        
        self.setLayout(layout)
    
    def get_section_name(self) -> str:
        return "Тестирование"