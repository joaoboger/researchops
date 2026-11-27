<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const slug = await tp.user.pickProject(tp);
const id = await tp.user.nextId(tp, slug, "experiments");
const title = await tp.system.prompt(`${id}: title`, "", true);

// Optional: link one claim now (more can be added to `claims` by hand).
const claimFiles = app.vault.getMarkdownFiles()
  .filter((f) => f.parent?.path === `10-Projects/${slug}/claims`)
  .sort((a, b) => a.basename.localeCompare(b.basename));
const claimLabels = ["(no claim yet)", ...claimFiles.map((f) =>
  `${f.basename}: ${app.metadataCache.getFileCache(f)?.frontmatter?.title ?? ""}`)];
const claim = await tp.system.suggester(claimLabels, [null, ...claimFiles], true, "Claim this experiment tests");

// Edit to your machines (keep in sync with 40-Resources/compute/machines.md).
const MACHINES = ["laptop", "workstation", "cluster", "cloud"];
const machine = await tp.system.suggester(MACHINES, MACHINES, true, "Machine");

const projFile = app.vault.getAbstractFileByPath(`10-Projects/${slug}/${slug}.md`);
const projFm = projFile ? app.metadataCache.getFileCache(projFile)?.frontmatter ?? {} : {};
const repo = projFm.repo ?? "";

// Back-link: add this experiment to the claim's evidence list.
if (claim) {
  await app.fileManager.processFrontMatter(claim, (fm) => {
    fm.evidence = Array.isArray(fm.evidence) ? fm.evidence : [];
    fm.evidence.push(`[[${id}]]`);
    fm.updated = tp.date.now("YYYY-MM-DD");
  });
}

await tp.file.move(`10-Projects/${slug}/experiments/${id}`);

tR += `---
type: experiment
id: ${id}
title: ${q(title)}
project: "[[${slug}]]"
claims: [${claim ? `"[[${claim.basename}]]"` : ""}]
status: planned
machine: ${machine}
repo: ${q(repo)}
commit: ""
wandb_group: ${id}
wandb_url: ""
job_ids: []
started:
finished:
tags: [experiment]
---
# ${id}: ${title}

## Question
<!-- What question does this answer, and which claim does it move? -->

## Setup
<!-- Config, command, data split. Diff vs baseline. Seeds. Unknowns as [NEEDS CLARIFICATION: …]; none may remain once running. -->
- Command:
- Config / overrides:
- Diff vs baseline:

## Results
<!-- Numbers + W&B panels. Link the run(s). -->

## In my own words
<!-- Written by you, not the AI, before the claim changes: what the result means, why you believe it, and the most likely way it is wrong. If you cannot write this, the experiment is not done. -->

## Interpretation
<!-- What this means for the claim(s). Update the claim's status / evidence log. -->

## Next
- 
`;
-%>
