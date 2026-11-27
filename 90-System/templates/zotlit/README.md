# ZotLit templates

Used by the ZotLit plugin (Settings → ZotLit → Templates → Template folder = this folder). Not Templater templates; don't insert them with Templater.

| file | renders |
|---|---|
| `zotlit-filename.liquid.md` | `@<citekey>` → note lands at `20-Literature/@citekey.md` |
| `zotlit-note.liquid.md` | body on creation: title line, links, my sections (Summary, Key claims / results, Relevance to my projects), then the managed region |
| `zotlit-content.liquid.md` | the managed region (`%%zt-managed%%`…`%%/zt-managed%%`): Annotations grouped by colour + Zotero child notes. Re-rendered by "ZotLit: Update literature note"; never edit it by hand |
| `zotlit-annotation.liquid.md` | one annotation callout: page link back into Zotero, text, comment |

Frontmatter is not in these files: it's ZotLit "Managed Frontmatter" (Settings → ZotLit → Templates → Frontmatter): type, citekey, title, authors, year, status (keep), projects (append, from Zotero collections `_Projects/<slug>`), tags (append), zotero, doi, url, plus the system key `zotero-key`.

Note: ZotLit ignores Liquid's `{%-` whitespace trimming, so the content template builds its output in one `{% liquid %}` block with an explicit newline variable.
