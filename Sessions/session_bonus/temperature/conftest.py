import sys
from pathlib import Path

folder = Path(__file__).resolve().parent / "src"
if str(folder) not in sys.path:
    sys.path.insert(0, str(folder))
