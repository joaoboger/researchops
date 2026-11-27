<%*
const q = (s) => JSON.stringify(s ?? "");
const slug = await tp.user.pickProject(tp);
const id = await tp.user.nextId(tp, slug, "grants");
const funder = await tp.system.prompt(`${id}: funder name`, "", true);
const url = await tp.system.prompt("Funder / application URL", "", false);
const deadline = await tp.system.prompt("Next deadline (YYYY-MM-DD, blank if unknown)", "", false);
await tp.file.move(`10-Projects/${slug}/grants/${id}`);
tR += `---
type: grant
id: ${id}
title: ${q(funder)}
funder: ${q(funder)}
project: "[[${slug}]]"
trip: ""
status: candidate
eligibility: unchecked
currency: EUR
amount_requested:
amount_awarded:
window_opens:
deadline: ${deadline}
decision_expected:
url: ${q(url)}
created: ${tp.date.now("YYYY-MM-DD")}
updated: ${tp.date.now("YYYY-MM-DD")}
tags: [grant]
---
# ${id}: ${funder}

## Fit (eligibility)
<!-- nationality / residency / affiliation / field / what it covers; cite the funder page. eligibility: unchecked | yes | no | unclear -->

## Window and deadlines
<!-- opens, closes, decision date, retroactive funding allowed? Keep \`deadline\` in YAML = next actionable date -->

## Application checklist
- [ ] Confirm eligibility (ask the funder if unclear)
- [ ] 

## Documents
<!-- drafts in 10-Projects/${slug}/grants/${id}/; list each requested document and its status -->

## Budget requested
<!-- link the trip's budget table; what this grant is meant to cover -->

## Log
<!-- dated lines: contacted, submitted, answer received -->
`;
-%>
