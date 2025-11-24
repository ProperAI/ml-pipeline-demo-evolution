
from pathlib import Path

def get_project_root(anchor_name: str = "Capstone25") -> Path:
    path = Path(__file__).resolve()
    while path.name != anchor_name:
        path = path.parent
        if path == path.parent:
            raise RuntimeError(f"Anchor folder '{anchor_name}' not found")
    return path


# potential use case:
# from Capstone25.utils.get_project_root import get_project_root

# BASE_DIR = get_project_root()
# CONFIG_FILE = BASE_DIR / "config" / "config.yaml"
