from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
FIGURE_DIR = ROOT / "figures"

def load_nodes(filename="nodes_template.csv"):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing nodes file: {path}")
    return pd.read_csv(path)

def load_routes(filename="routes_template.csv"):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing routes file: {path}")
    return pd.read_csv(path)

def ensure_figure_dir():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    return FIGURE_DIR
