<%*
const q = (s) => JSON.stringify(s ?? "");
const slug = await tp.user.pickProject(tp);
const id = await tp.user.nextId(tp, slug, "trips");
const title = await tp.system.prompt(`${id}: trip title (e.g. Summer school Lisbon 2027)`, "", true);
const location = await tp.system.prompt("Location", "", false);
const start = await tp.system.prompt("Event start (YYYY-MM-DD)", "", false);
const end = await tp.system.prompt("Event end (YYYY-MM-DD)", "", false);
await tp.file.move(`10-Projects/${slug}/trips/${id}`);
tR += `---
type: trip
id: ${id}
title: ${q(title)}
project: "[[${slug}]]"
paper: ""
location: ${q(location)}
start: ${start}
end: ${end}
status: planning
registration: todo
visa: todo
flights: todo
hotel: todo
budget_total:
funding_secured:
currency: EUR
tags: [trip]
---
# ${id}: ${title}

Per-item status values: todo | in-progress | done | n/a. Trip \`status\`: planning | booked | travelled | done | cancelled.
No booking numbers, passport data or card details here (the vault syncs to GitHub); keep them in the confirmation emails / password manager.

## Event
- Conference / workshop sites, dates, poster rules, camera-ready: 

## Registration
- Where, fee, deadline, author-registration rule, invitation letter: 

## Visa and travel admin
- Visa type, lead time, employer travel approval / travel insurance: 

## Flights
- Plan (dates, route), price, cancellation terms: 

## Hotel
- Plan (dates, area), price, cancellation terms: 

## Budget
| Item | Estimate | Actual | Covered by |
|---|---|---|---|
| Registration | | | |
| Flights | | | |
| Hotel | | | |
| Visa | | | |
| Insurance / local | | | |

## Funding
<!-- grants in \`grants/\` that target this trip; keep funding_secured in YAML in sync -->

## Log
`;
-%>
