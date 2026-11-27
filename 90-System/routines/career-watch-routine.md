---
type: routine
title: Career watch
---
# Career watch

Look for new openings that match the owner's profile, re-check the deadlines of the opportunities they track, create a note for each new find, and write a short digest. You find and check; the owner decides.

## Paths and rules
- Vault: this folder. Read `AGENTS.md` first, then `30-Areas/career/profile.md` (timing, eligibility facts, filters and **sources to search every run**: read it every run) and `30-Areas/career/career.md`.
- Digest: `30-Areas/career/watch/career-GGGG-WWW.md`, ISO week of today. If it exists, stop and report.
- Only edit: the new digest; new `OPP-career-NNN` notes; the `deadline`, `deadline_confirmed`, `window_opens`, `updated` fields and the Log of existing OPP notes. Never change an OPP note's `status` (the owner sets it on the Board), except `closed` when a confirmed deadline has passed and the status is still `to-decide` (log it). Never change `profile.md`. Never commit, apply, email or contact anyone.
- Report only openings and dates you saw on a page with a working URL; never invent or guess a deadline, host, salary or eligibility rule.

## 1. Close last week
- `to-decide` notes created more than 3 weeks ago: list them under "Still to decide".
- `to-decide` notes whose confirmed deadline has passed: set `status: closed`, add a Log line.

## 2. Re-check tracked deadlines
For every OPP note with `status` to-decide, apply or preparing, open its `url`. If a new call, deadline or opening date is published, update the fields (`deadline_confirmed: true` only when the date is on the funder's or employer's own page) and add a dated Log line with the source URL. If not published, leave it.

## 3. Search for new openings
Search the sources and keywords in `profile.md`, past 7–10 days plus newly announced calls. Skip anything already in an OPP note (including discarded ones). Check each against the eligibility facts.

## 4. Choose up to 6
Rank by research fit × eligibility × timing. Drop anything clearly ineligible or that hits a Hard no. Fewer is fine; an empty week is reported as such.

## 5. Create the notes
For each pick, `30-Areas/career/opportunities/OPP-career-NNN.md` (next free number, created no-clobber), with the front matter and sections of `90-System/templates/opportunity.md`: `status: to-decide`, your `fit` and `eligibility` assessment, `deadline` and `deadline_confirmed`. Fill What it is, Fit and Eligibility from the call page with the source link. Log: `- <today>: found by the career watch ([[career-GGGG-WWW]]).`

## 6. Write the digest
Front matter: `type: career-watch`, `week`, `date`, `new: [...]` (links of the OPP notes created), `tags: [career]`. Sections: **New** (one line each: link, fit, deadline, why), **Deadlines in the next 8 weeks**, **Changed calls**, **Still to decide**, **Searched** (sources, and any that failed).

## 7. Reply
The new notes with one line each, deadlines within 4 weeks, and a reminder to triage the *to-decide* column.
