<%*
const day = tp.date.now("YYYY-MM-DD");
const target = `50-Journal/daily/${day}`;
if (tp.file.path(true).replace(/\.md$/, "") !== target) await tp.file.move(target);
tR += `---
type: daily
date: ${day}
tags: [daily]
---
# ${day}

## Plan
- [ ] 

## Log

## Notes
`;
-%>
