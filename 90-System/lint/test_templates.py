"""Every Templater template's script block must parse as JavaScript (needs node on PATH).
Run: cd 90-System/lint && uv run --no-project --with pytest python -m pytest -q -p no:cacheprovider"""

import re
import subprocess
from pathlib import Path

import pytest

TEMPLATES = sorted((Path(__file__).parents[1] / "templates").glob("*.md"))


@pytest.mark.parametrize("path", TEMPLATES, ids=lambda p: p.name)
def test_template_script_parses(path, tmp_path):
    block = re.search(r"<%\*(.*?)-%>", path.read_text(), re.S)
    assert block, f"{path.name}: no <%* … -%> block"
    js = tmp_path / "t.js"
    js.write_text("(async () => {" + block.group(1) + "})")
    r = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True)
    assert r.returncode == 0, f"{path.name}: {r.stderr.splitlines()[-1] if r.stderr else r.stdout}"
