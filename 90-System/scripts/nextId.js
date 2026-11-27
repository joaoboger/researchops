// Templater user script: tp.user.nextId(tp, slug, kind) -> e.g. "EXP-pendulum-007"
// kind is the subfolder: "experiments" | "claims" | "decisions" | "grants" | "trips".
// Scans 10-Projects/<slug>/<kind>/ for existing IDs and returns max + 1.
const PREFIX = { experiments: "EXP", claims: "CLM", decisions: "DEC", grants: "GRT", trips: "TRIP" };

async function nextId(tp, slug, kind) {
  const prefix = PREFIX[kind];
  if (!prefix) throw new Error(`nextId: unknown kind '${kind}'`);
  const folder = `10-Projects/${slug}/${kind}`;
  const re = new RegExp(`^${prefix}-${slug.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}-(\\d+)$`);
  let max = 0;
  for (const f of app.vault.getMarkdownFiles()) {
    if (f.parent?.path !== folder) continue;
    const m = f.basename.match(re);
    if (m) max = Math.max(max, parseInt(m[1], 10));
  }
  return `${prefix}-${slug}-${String(max + 1).padStart(3, "0")}`;
}
module.exports = nextId;
