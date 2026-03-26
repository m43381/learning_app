"""Global signal bus for cross-module communication."""
from PySide6.QtCore import QObject, Signal


class SignalBus(QObject):
    """Singleton for global application signals."""
    
    _instance = None
    
    # Global signals
    show_status_message = Signal(str, int)  # message, timeout_ms
    show_error = Signal(str)
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        super().__init__()
        self._initialized = True