"""The lint reports V-on-U dependencies, claims on unverified results and broken links, in both YAML list styles."""
from results_lint import lint


def note(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{text}\n---\n# x\n")


def test_lint_reports_unverified_dependencies(tmp_path):
    r = tmp_path / "40-Resources/theory/results"
    note(r / "a-thm1.md", 'id: a-thm1\ntitle: "t"\nkind: theorem\ncitekey: a\nlocator: "Thm 1"\nstatus: U\nuses: []')
    note(r / "a-thm2.md", 'id: a-thm2\ntitle: "t"\nkind: theorem\ncitekey: a\nlocator: "Thm 2"\nstatus: V\nuses:\n  - "[[a-thm1]]"\n  - "[[a-gone]]"')
    note(r / "drv-x-eq1.md", 'id: drv-x-eq1\ntitle: "t"\nkind: derivation\ncitekey: ""\nlocator: "eq 1"\nstatus: "V"\nuses: []')
    note(tmp_path / "10-Projects/x/claims/CLM-x-001.md", 'type: claim\nrelies_on: ["[[a-thm1]]", "[[drv-x-eq1]]"]')
    got = lint(tmp_path)
    assert got == [
        "a-thm2: V with 0 readings in the Verification log (needs 2)",
        "a-thm2: V but uses [[a-thm1]] (U)",
        "a-thm2: uses [[a-gone]], which does not exist",
        "CLM-x-001: relies on [[a-thm1]] (U)",
    ], got


def test_lint_reports_missing_fields_and_id_mismatch(tmp_path):
    note(tmp_path / "40-Resources/theory/results/b-thm1.md", 'id: b-thm9\nkind: theorem\nstatus: X')
    got = lint(tmp_path)
    assert "b-thm1: missing title, locator, citekey" in got
    assert "b-thm1: id 'b-thm9' differs from the filename" in got
    assert "b-thm1: status 'X' is not V, P or U" in got


def test_lint_reports_v_with_a_single_reading(tmp_path):
    r = tmp_path / "40-Resources/theory/results"
    meta = 'title: "t"\nkind: theorem\ncitekey: c\nlocator: "Thm 1"\nstatus: V\nuses: []'
    note(r / "c-thm1.md", "id: c-thm1\n" + meta)
    (r / "c-thm1.md").write_text((r / "c-thm1.md").read_text() + "## Verification log\n- 2026-01-01 AI: read\n")
    note(r / "c-thm2.md", "id: c-thm2\n" + meta)
    (r / "c-thm2.md").write_text((r / "c-thm2.md").read_text() + "## Verification log\n- one\n- two\n")
    assert lint(tmp_path) == ["c-thm1: V with 1 reading in the Verification log (needs 2)"]
