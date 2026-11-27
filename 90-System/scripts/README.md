---
type: system
---
# Templater user scripts

Templater loads every `.js` file here as `tp.user.<filename>` (Templater setting
"Script files folder location" = `90-System/scripts`).

- `pickProject.js`: `tp.user.pickProject(tp, allowNone?)` shows a suggester over the folders in `10-Projects/`.
- `nextId.js`: `tp.user.nextId(tp, slug, "experiments"|"claims"|"decisions"|"grants"|"trips")` returns the next sequential ID for that project.
