"""Report-only lint for the results dictionary (40-Resources/theory/results.md).

Prints one line per problem; exit code 0 either way. Run from anywhere:
    python3 90-System/lint/results_lint.py [vault]
Test: cd 90-System/lint && uv run --no-project --with pytest python -m pytest -q -p no:cacheprovider
"""

import re
import sys
from pathlib import Path

REQUIRED = ["id", "title", "kind", "locator", "status"]


def front(path):
    """Top-level frontmatter keys -> raw text (inline or block lists both kept as text)."""
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.S)
    out, key = {}, None
    for line in (m.group(1).splitlines() if m else []):
        k = re.match(r"^([\w-]+):\s?(.*)$", line)
        if k:
            key = k.group(1)
            out[key] = k.group(2)
        elif key:
            out[key] += "\n" + line
    return {k: v.strip().strip('"') for k, v in out.items()}


def links(text):
    return re.findall(r"\[\[([^\]|#]+)", text or "")


def readings(path):
    """Entries in the note's Verification log."""
    log = path.read_text().partition("## Verification log")[2].split("\n## ")[0]
    return sum(line.startswith("- ") for line in log.splitlines())


def lint(vault):
    vault = Path(vault)
    paths = {p.stem: p for p in (vault / "40-Resources/theory/results").glob("*.md")}
    res = {name: front(p) for name, p in paths.items()}
    out = []
    for name, f in sorted(res.items()):
        miss = [k for k in REQUIRED if not f.get(k)]
        if f.get("kind") != "derivation" and not f.get("citekey"):
            miss.append("citekey")
        if miss:
            out.append(f"{name}: missing {', '.join(miss)}")
        if f.get("id") and f["id"] != name:
            out.append(f"{name}: id '{f['id']}' differs from the filename")
        if f.get("status") not in ("V", "P", "U"):
            out.append(f"{name}: status '{f.get('status')}' is not V, P or U")
        if f.get("status") == "V" and f.get("kind") != "derivation" and (n := readings(paths[name])) < 2:
            out.append(f"{name}: V with {n} reading{'s' * (n != 1)} in the Verification log (needs 2)")
        for u in links(f.get("uses")):
            if u not in res:
                out.append(f"{name}: uses [[{u}]], which does not exist")
            elif f.get("status") == "V" and res[u].get("status") != "V":
                out.append(f"{name}: V but uses [[{u}]] ({res[u].get('status')})")
    for p in sorted(vault.glob("10-Projects/*/claims/CLM-*.md")):
        for u in links(front(p).get("relies_on")):
            if u not in res:
                out.append(f"{p.stem}: relies_on [[{u}]], which does not exist")
            elif res[u].get("status") != "V":
                out.append(f"{p.stem}: relies on [[{u}]] ({res[u].get('status')})")
    return out


if __name__ == "__main__":
    problems = lint(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[2])
    print("\n".join(problems) or "results dictionary: no problems")
