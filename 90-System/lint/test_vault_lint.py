"""The vault lint reports the loop's broken promises: one-way claim/experiment links, experiments closed
without the owner's own words or a commit, claims moved without evidence, open clarification markers."""
from vault_lint import lint


def note(path, meta, body=""):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{meta}\n---\n# x\n{body}")


def test_lint_reports_one_way_links(tmp_path):
    p = tmp_path / "10-Projects/x"
    note(p / "claims/CLM-x-001.md", 'type: claim\nstatus: hypothesis\nevidence:\n  - "[[EXP-x-002]]"\n  - "[[EXP-x-009]]"')
    note(p / "experiments/EXP-x-001.md", 'type: experiment\nstatus: planned\nclaims: ["[[CLM-x-001]]"]')
    note(p / "experiments/EXP-x-002.md", "type: experiment\nstatus: planned\nclaims: []")
    assert lint(tmp_path) == [
        "CLM-x-001: evidence [[EXP-x-002]], which does not list it in claims",
        "CLM-x-001: evidence [[EXP-x-009]], which does not exist",
        "EXP-x-001: claims [[CLM-x-001]], which does not list it in evidence",
    ]


def test_lint_reports_closed_without_own_words_commit_or_evidence(tmp_path):
    p = tmp_path / "10-Projects/x"
    log = "## Evidence log\n<!-- - YYYY-MM-DD [[EXP-x-NNN]]: result -->\n"
    note(p / "claims/CLM-x-001.md", 'type: claim\nstatus: supported\nevidence: ["[[EXP-x-001]]"]', log)
    words = "## In my own words\n<!-- yours -->\n\n## Interpretation\nfine\n"
    note(p / "experiments/EXP-x-001.md", 'type: experiment\nstatus: done\nclaims: ["[[CLM-x-001]]"]\nrepo: "https://r"\ncommit: ""', words)
    # Same gaps, but in states where they are allowed: no report.
    note(p / "claims/CLM-x-002.md", 'type: claim\nstatus: hypothesis\nevidence: ["[[EXP-x-002]]"]', log)
    note(p / "experiments/EXP-x-002.md", 'type: experiment\nstatus: done\nclaims: ["[[CLM-x-002]]"]\nrepo: ""\ncommit: ""',
         "## In my own words\nIt means X; it could be wrong if Y.\n")
    assert lint(tmp_path) == [
        "CLM-x-001: status supported with no dated line in the Evidence log",
        'EXP-x-001: done with an empty "In my own words"',
        "EXP-x-001: done with no commit recorded (repo is set)",
    ]


def test_lint_reports_open_clarifications_past_planning(tmp_path):
    p = tmp_path / "10-Projects/x"
    q = "[NEEDS CLARIFICATION: which baseline?] and [NEEDS CLARIFICATION: threshold?]"
    note(p / "claims/CLM-x-001.md", "type: claim\nstatus: hypothesis\nevidence: []", q)
    note(p / "experiments/EXP-x-001.md", 'type: experiment\nstatus: running\nclaims: []\nrepo: ""', q)
    assert lint(tmp_path) == ["EXP-x-001: running with 2 open [NEEDS CLARIFICATION] markers"]
