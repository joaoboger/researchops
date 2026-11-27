<%*
const q = (s) => JSON.stringify(s ?? "");
const slug = (await tp.system.prompt("Project slug (kebab-case, e.g. koopman)", "", true)).trim();
if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) throw new Error(`Invalid slug '${slug}'`);
const base = `10-Projects/${slug}`;
if (app.vault.getAbstractFileByPath(base)) throw new Error(`${base} already exists`);
const summary = await tp.system.prompt("One-line summary", "", false);
const repo = await tp.system.prompt("Repo URL (https://github.com/...)", "", false);
const wandb = await tp.system.prompt("W&B project (blank if none)", "", false);
const clone = await tp.system.prompt("Local clone path of the repo (blank if none)", "", false);

await app.vault.createFolder(base);
for (const sub of ["claims", "experiments", "decisions", "ideas", "sketches"]) {
  await app.vault.createFolder(`${base}/${sub}`);
  await app.vault.adapter.write(`${base}/${sub}/.gitkeep`, "");
}
await app.vault.create(`${base}/board.md`, `---

kanban-plugin: board

---

## Planned



## In progress



## Waiting review



## Done

**Complete**


%% kanban:settings
\`\`\`
{"kanban-plugin":"board","list-collapse":[false,false,false,false]}
\`\`\`
%%
`);
await tp.file.move(`${base}/${slug}`);

tR += `---
type: project
status: active
summary: ${q(summary)}
repo: ${q(repo)}
clone: ${q(clone)}
wandb_project: ${q(wandb)}
started: ${tp.date.now("YYYY-MM-DD")}
tags: [project]
---
# ${slug}

## Goal

## Current focus

## Key claims
\`\`\`base
filters:
  and:
    - 'type == "claim"'
    - file.inFolder(this.file.folder)
views:
  - type: table
    name: Claims
    order: [file.name, title, status, confidence, evidence, updated]
\`\`\`

## Experiments
\`\`\`base
filters:
  and:
    - 'type == "experiment"'
    - file.inFolder(this.file.folder)
views:
  - type: table
    name: Experiments
    order: [file.name, title, status, machine, claims, started, finished]
\`\`\`

## Links
- Board: [[${base}/board|board]]
- Repo: ${repo || "—"}
- W&B: ${wandb ? `https://wandb.ai/<entity>/${wandb}` : "—"}
`;
-%>
