"""Copies the logo given at generation, if any, over the placeholder."""
import shutil
import sys
from pathlib import Path

logo = r"""{{ cookiecutter.logo }}""".strip()
if logo:
    src = Path(logo).expanduser()
    if not src.is_absolute():
        # relative to the generated folder, i.e. the repository root
        src = Path.cwd() / src
    if not src.is_file():
        sys.exit(f"logo not found: {src}")
    shutil.copyfile(src, Path(".dox/images/logo.png"))
