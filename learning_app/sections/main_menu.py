"""Main menu section with buttons to navigate to other sections."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QSpacerItem, QSizePolicy
from PySide6.QtCore import Qt
from core.abstract_section import AbstractSection
from ui.custom_button import CustomButton


class MainMenu(AbstractSection):
    """Main menu section with navigation buttons."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
    
    def setup_ui(self):
        """Setup the main menu UI."""
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("Обучающая среда")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: #ffffff;
            margin: 20px;
        """)
        layout.addWidget(title)
        
        # Spacer
        layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # Section buttons
        self.stand_btn = CustomButton("Стенд", "🏭")
        self.stand_btn.clicked.connect(lambda: self.switch_section.emit("stand"))
        layout.addWidget(self.stand_btn)
        
        self.test_btn = CustomButton("Тестирование", "📝")
        self.test_btn.clicked.connect(lambda: self.switch_section.emit("test"))
        layout.addWidget(self.test_btn)
        
        self.instruction_btn = CustomButton("Инструкция", "📚")
        self.instruction_btn.clicked.connect(lambda: self.switch_section.emit("instruction"))
        layout.addWidget(self.instruction_btn)
        
        # Spacer
        layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        self.setLayout(layout)
        
        # Set background color
        self.setStyleSheet("""
            MainMenu {
                background-color: #1e1e1e;
            }
        """)
    
    def get_section_name(self) -> str:
        return "Главное меню"