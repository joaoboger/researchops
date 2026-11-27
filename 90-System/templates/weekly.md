<%*
const week = tp.date.now("GGGG-[W]WW");
const target = `50-Journal/weekly/${week}`;
if (tp.file.path(true).replace(/\.md$/, "") !== target) await tp.file.move(target);
tR += `---
type: weekly
week: ${week}
date: ${tp.date.now("YYYY-MM-DD")}
tags: [weekly]
---
# Week ${week}

## Review checklist
- [ ] Boards: move cards; Done cards get ✅ date; overdue 📅 cards rescheduled or dropped
- [ ] Experiments: status, \`commit\`, \`finished\`, W&B link filled for anything that ran
- [ ] Claims: status/confidence changed only with a dated Evidence-log line
- [ ] Papers: deadlines on track (Home → Papers); Overleaf pulled/pushed
- [ ] Literature: triage to-read; set \`status\` on what I read
- [ ] Repos: nothing unpushed on any machine; Zotero synced
- [ ] Inbox (\`00-Inbox/\`) emptied into projects or dropped
- [ ] Loop: run \`python3 90-System/lint/vault_lint.py\` (one-way links, done without own words or commit, claims without evidence, open clarifications); fix or note each line
- [ ] Results dictionary: run \`python3 90-System/lint/results_lint.py\`; resolve or note each line it reports ([[results]])
- [ ] Lessons: this week's bugs, failed runs and feedback logged in [[lessons]] (repeat → date in \`seen\`); one open lesson from *Recurring* or *Not encoded* turned into a test, assert or template guard

## What moved
<!-- Experiments finished, results, merged code, writing. -->

\`\`\`tasks
done this week
group by folder
short mode
\`\`\`

## Claims changed
<!-- Status/confidence changes and the evidence behind them. -->

\`\`\`base
filters:
  and:
    - 'type == "claim"'
    - 'updated >= today() - "7d"'
views:
  - type: table
    name: Claims updated in the last 7 days
    order: [file.name, title, project, status, confidence, updated]
\`\`\`

## Blocked
<!-- What is waiting on whom (review, compute, data, a person)? -->

## Next week's top 3
1. 
2. 
3. 
`;
-%>
