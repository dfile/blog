---
version: 1
slug: "layouts-home-html"
primary_target: "layouts/home.html"
related_targets: ["layouts/page.html"]
---

# Surface: blog home index + post page (Hugo)

Scope: home (full index of entries), single post, subject (taxonomy) pages, About, Now, RSS. Mode: Read.
Audience/job: the author thinking in public; technical readers following one derivation end to end.
Constraints: static, no client JS beyond nothing; math rendered server-side (transform.ToMath), Chroma code, static figures.
Open decisions: custom domain; final blog name (defaults to "Dan File"); real About/Now copy.

## Direction contract

THESIS: The blog is a quad-ruled notebook: every entry is numbered in the margin and everything snaps to the blue ruling. It refuses both the cream-serif essay page and the terminal dev blog.

OWN-WORLD: Cool white paper (#fbfcfe) under a 24px blue quad ruling (#d6e2f3), navy ink (#14213d), a mid-blue (#3d5a9c) for margin numbers and labels, 1px rules in #9fb6dc. No red margin line (user removed it). Hanken Grotesk heavy for the name and headings, Source Serif 4 for reading, JetBrains Mono only for code. Dark scheme: the same notebook as blueprint at night (navy ground, faint grid).

STORY: Reader sees whose notebook this is and what subjects it covers, scans numbered entries newest first, filters by subject, opens one, reads math and code comfortably, sees when it was revised, and moves to the next or previous entry.

FIRST VIEWPORT: Matches the chosen sketch: 216px left margin column holding "Notebook / N entries"; name at 96px weight 800 on the grid; one-sentence lede; nav (Entries, About, Now, RSS) plus subject filters; the entry list with numbers right-aligned in the margin column, rows 72px (three squares), title, subject, date.

FORM: Quad notebook, grounded card chosen after two re-rolls with steer "graph paper, plain-type name, no red line"; list position: grounded variant of the competitive construction-grid challenger (crouwel-grid-specimen). seed:3aac69e8a0bb8cd4

FINISH: "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
