"""Instruction section placeholder."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea, QFrame
from PySide6.QtCore import Qt
from core.abstract_section import AbstractSection
from ui.custom_button import CustomButton


class InstructionSection(AbstractSection):
    """Instruction section placeholder."""
    
    def setup_ui(self):
        """Setup the instruction section UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Инструкция")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #ffffff; padding: 10px;")
        layout.addWidget(title)
        
        # Scroll area for instructions
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #2b2b2b;
            }
        """)
        
        # Content widget
        content = QWidget()
        content_layout = QVBoxLayout()
        
        instruction_text = QLabel("""
            <h2>Инструкция по работе с обучающей средой</h2>
            <p>Данное приложение предназначено для изучения работы с физической установкой.</p>
            
            <h3>Раздел "Стенд"</h3>
            <p>В разделе "Стенд" вы можете взаимодействовать с виртуальной копией реальной установки.</p>
            <ul>
                <li>Переключайте тумблеры для изменения состояния установки</li>
                <li>Нажимайте кнопки для выполнения определенных действий</li>
                <li>Наблюдайте за изменениями на индикаторах</li>
                <li>Следуйте подсказкам для правильного выполнения операций</li>
            </ul>
            
            <h3>Раздел "Тестирование"</h3>
            <p>В разработке. Здесь будут проверочные вопросы и задания.</p>
            
            <h3>Общие рекомендации</h3>
            <p>Следуйте инструкциям на экране. При возникновении вопросов обращайтесь к инструктору.</p>
        """)
        instruction_text.setWordWrap(True)
        instruction_text.setStyleSheet("color: #ffffff; padding: 10px;")
        
        content_layout.addWidget(instruction_text)
        content_layout.addStretch()
        
        content.setLayout(content_layout)
        scroll.setWidget(content)
        
        layout.addWidget(scroll)
        
        # Back button
        back_btn = CustomButton("Назад", "←")
        back_btn.clicked.connect(lambda: self.switch_section.emit("menu"))
        
        # Button layout
        button_layout = QVBoxLayout()
        button_layout.addWidget(back_btn)
        button_layout.setContentsMargins(10, 10, 10, 10)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def get_section_name(self) -> str:
        return "Инструкция"