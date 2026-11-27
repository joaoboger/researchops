// Templater user script: tp.user.pickProject(tp) -> project slug chosen from 10-Projects/*
async function pickProject(tp, allowNone = false) {
  const root = app.vault.getAbstractFileByPath("10-Projects");
  const slugs = (root?.children ?? [])
    .filter((f) => f.children !== undefined)
    .map((f) => f.name)
    .sort();
  if (!slugs.length && !allowNone) {
    throw new Error("No projects in 10-Projects. Run the 'project' template first.");
  }
  const labels = allowNone ? ["(no project)", ...slugs] : slugs;
  const values = allowNone ? ["", ...slugs] : slugs;
  return await tp.system.suggester(labels, values, true, "Project");
}
module.exports = pickProject;
