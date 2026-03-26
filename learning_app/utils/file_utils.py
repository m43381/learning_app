"""File handling utilities."""
import os
from pathlib import Path


def get_project_root() -> Path:
    """Get the project root directory."""
    return Path(__file__).parent.parent


def ensure_dir(path: Path) -> None:
    """Ensure directory exists."""
    path.mkdir(parents=True, exist_ok=True)


def get_asset_path(relative_path: str) -> Path:
    """Get absolute path to an asset."""
    root = get_project_root()
    return root / "assets" / relative_path


def file_exists(file_path: str) -> bool:
    """Check if a file exists."""
    return os.path.exists(file_path)