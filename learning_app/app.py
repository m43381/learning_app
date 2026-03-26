"""Main application class."""
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import Qt
from sections.section_manager import SectionManager
from sections.main_menu import MainMenu
from sections.test_section import TestSection
from sections.instruction_section import InstructionSection
from sections.stand_section.stand_widget import StandWidget
from utils.file_utils import get_asset_path


class LearningApp(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.section_manager = None
        self.setup_ui()
        self.apply_styles()
        self.setup_sections()
    
    def setup_ui(self):
        """Setup the main window UI."""
        self.setWindowTitle("Обучающая среда")
        self.setGeometry(100, 100, 1200, 800)
        
        # Set window icon (if you have one)
        # self.setWindowIcon(QIcon(str(get_asset_path("icons/app_icon.png"))))
    
    def apply_styles(self):
        """Apply stylesheet to the application."""
        style_path = get_asset_path("styles.qss")
        if style_path.exists():
            with open(style_path, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        else:
            # Default style
            self.setStyleSheet("""
                QMainWindow {
                    background-color: #1e1e1e;
                }
            """)
    
    def setup_sections(self):
        """Setup all application sections."""
        # Create section manager
        self.section_manager = SectionManager(self)
        self.setCentralWidget(self.section_manager)
        
        # Create sections
        menu = MainMenu()
        stand = StandWidget()
        test = TestSection()
        instruction = InstructionSection()
        
        # Add sections to manager
        self.section_manager.add_section("menu", menu)
        self.section_manager.add_section("stand", stand)
        self.section_manager.add_section("test", test)
        self.section_manager.add_section("instruction", instruction)
        
        # Start with menu
        self.section_manager.switch_to_section("menu")


def main():
    """Application entry point."""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = LearningApp()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()