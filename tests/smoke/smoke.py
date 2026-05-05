from __future__ import annotations

from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[2]


if __name__ == "__main__":
    runpy.run_path(
        str(ROOT / "k8s" / "components" / "hook-scripts" / "smoke.py"),
        run_name="__main__",
    )
