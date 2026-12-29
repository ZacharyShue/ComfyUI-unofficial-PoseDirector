"""Optional read-only inventory. Run with the Python used by ComfyUI."""
from importlib.metadata import version, PackageNotFoundError
from pathlib import Path
import sys

if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    missing = False
    for package in ("numpy", "Pillow", "torch", "comfyui-frontend-package"):
        try:
            print(package, version(package))
        except PackageNotFoundError:
            print(package, "metadata not found")
            missing |= package != "comfyui-frontend-package"
    for name in ("__init__.py", "prompt_pin.py", "region_export.py", "stage.py", "web/stage.js", "web/stage.html", "web/pin.js", "web/editor.html"):
        present = Path(__file__).parent.joinpath(name).is_file()
        print(name, "OK" if present else "missing")
        missing |= not present
    sys.exit(int(missing))
