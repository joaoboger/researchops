"""Report-only lint for the research loop (claims and experiments in 10-Projects/).

Prints one line per problem; exit code 0 either way. Run from anywhere:
    python3 90-System/lint/vault_lint.py [vault]
Test: cd 90-System/lint && uv run --no-project --with pytest python -m pytest -q -p no:cacheprovider
"""

import re
import sys
from pathlib import Path

from results_lint import front, links

MARKER = "[NEEDS CLARIFICATION"


def section(text, heading):
    """Body of a '## heading' section, without HTML comments."""
    body = text.partition(f"## {heading}\n")[2].split("\n## ")[0]
    return re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()


def lint(vault):
    vault = Path(vault)
    notes = {}
    for kind in ("claims", "experiments"):
        for p in vault.glob(f"10-Projects/*/{kind}/*.md"):
            notes[p.stem] = (front(p), p.read_text())
    out = []
    for name, (f, text) in sorted(notes.items()):
        is_claim = f.get("type") == "claim"
        field, back = ("evidence", "claims") if is_claim else ("claims", "evidence")
        for target in links(f.get(field)):
            if target not in notes:
                out.append(f"{name}: {field} [[{target}]], which does not exist")
            elif name not in links(notes[target][0].get(back)):
                out.append(f"{name}: {field} [[{target}]], which does not list it in {back}")
        status = f.get("status")
        if is_claim and status in ("testing", "supported", "refuted") \
                and not re.search(r"^- \d{4}-\d{2}-\d{2}", section(text, "Evidence log"), re.M):
            out.append(f"{name}: status {status} with no dated line in the Evidence log")
        if not is_claim and status == "done":
            if not section(text, "In my own words"):
                out.append(f'{name}: done with an empty "In my own words"')
            if f.get("repo") and not f.get("commit"):
                out.append(f"{name}: done with no commit recorded (repo is set)")
        if status not in ("hypothesis", "planned", "abandoned", "dropped") and (n := text.count(MARKER)):
            out.append(f"{name}: {status} with {n} open {MARKER}] markers")
    return out


if __name__ == "__main__":
    problems = lint(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[2])
    print("\n".join(problems) or "research loop: no problems")
