from pathlib import Path


def test_required_folders_exist():
    root = Path(__file__).resolve().parents[1]
    for name in ["frontend", "backend", "data", "scripts", "configs"]:
        assert (root / name).exists()
