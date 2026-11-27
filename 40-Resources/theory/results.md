---
type: dashboard
title: Results dictionary
tags: [result, theory]
---
# Results dictionary

Theorems, propositions, definitions and empirical results from the papers your projects rest on, one note per result in `results/`, each with its source, exact locator, hypotheses and verification status. Your AI agent uses it to check ideas and results ("does a result cover our setting?"); you feed it the papers you choose. One note per result, as in Lean blueprints (status plus `uses`) and nanopublications (one claim with its provenance). Example: [[drv-pendulum-smallangle]].

**Status:**
- **V**: two independent readings of the source agree.
- **P**: partly verified (what is missing is said in the Verification log).
- **U**: not verified.

A result is only as good as what it `uses`: a V result that uses a U result is reported by the lint.

**ID and filename** = `<citekey>-<locator>`, e.g. `korda2018convergence-thm2`. Our own derivations are `drv-<project>-<locator>`.

## How it runs
1. **Ingest.** Tell your agent "ingest @citekey" or give an arXiv id. The agent reads the primary source (LaTeX via `arxiv.org/e-print/<id>` when it exists, else the full text) and records `version`. It writes one note per result that bears on your projects, asking when unsure which ones. Statements are close paraphrases, and every hypothesis goes on its own line, including the implicit ones. New notes start at **U**. Template *result*.
2. **Verify.** A fresh subagent gets only the locator, statement, hypotheses and conclusion, not the drafting reasoning, and re-reads the source. If it agrees, the note becomes **V** with both readings in the Verification log. If not, fix the note or set **P** and state the difference. A result one of your papers cites also gets your own line in the log.
3. **Check (how the agent uses it).**
   - State the requirement precisely: which object, which space, which data, which property.
   - Find candidate results: the Dictionary view, `topics`, grep.
   - Mark each hypothesis as holds, fails or unknown in our setting, with the reason.
   - Answer citing result IDs. U and P results are reported as such, never as settled.
   - If nothing matches, say the dictionary does not answer it and propose a paper to ingest.
4. **Our derivations** are `kind: derivation`. They stay **U** until a unit test or a source confirms them; `verified` and the log link that test.
5. **Claims** list the results they rest on in `relies_on`. The CLM template has the field.
6. **Lint** (weekly review, report-only): `python3 90-System/lint/results_lint.py`. It reports:
   - missing fields;
   - IDs that don't match filenames;
   - broken `uses` and `relies_on` links;
   - V results with fewer than two readings in their Verification log ([[LSN-lessons-008]]);
   - V results that use non-V results;
   - claims that rest on non-V results.
7. **Corrections** edit the note in place and add a log line. Never delete: a wrong result gets status **P** or **U** with the reason. Never rewrite many notes in one pass.

## Dictionary
![[results.base#Dictionary]]

## Not verified
![[results.base#Not verified]]

## Our derivations
![[results.base#Our derivations]]
