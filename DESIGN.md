---
name: Dan File
description: One person's quad-ruled working notebook in mathematics, data, production engineering, running and music.
colors:
  paper: "#fbfcfe"
  grid-blue: "#d6e2f3"
  ink-navy: "#14213d"
  ink-soft: "#3a4767"
  margin-blue: "#3d5a9c"
  rule-blue: "#9fb6dc"
  code-paper: "#f1f5fb"
  select-blue: "#cddbf3"
  blueprint-paper: "#0f1828"
  blueprint-grid: "#1b2942"
  blueprint-ink: "#dfe6f4"
  blueprint-ink-soft: "#a9b6cf"
  blueprint-blue: "#93acdf"
  blueprint-rule: "#34496f"
  blueprint-code-paper: "#142036"
  blueprint-select: "#2b4170"
typography:
  display:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(56px, 7.2vw, 96px)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(36px, 4.4vw, 56px)"
    fontWeight: 800
    lineHeight: 1.07
    letterSpacing: "-0.03em"
  list-title:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(40px, 5vw, 64px)"
    fontWeight: 800
    lineHeight: "72px"
    letterSpacing: "-0.03em"
  post-number:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "56px"
    fontWeight: 800
    lineHeight: "72px"
    letterSpacing: "-0.02em"
    fontFeature: "tnum"
  section-head:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "28px"
    fontWeight: 800
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  subsection-head:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "21px"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  margin-number:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "26px"
    fontWeight: 800
    lineHeight: 1
    fontFeature: "tnum"
  entry-title:
    fontFamily: "Source Serif 4, Charter, Georgia, serif"
    fontSize: "21px"
    fontWeight: 400
    lineHeight: 1.3
  lede:
    fontFamily: "Source Serif 4, Charter, Georgia, serif"
    fontSize: "21px"
    fontWeight: 400
    lineHeight: "36px"
  body:
    fontFamily: "Source Serif 4, Charter, Georgia, serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.65
  frame:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 500
    lineHeight: "24px"
  label:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: "24px"
    letterSpacing: "0.1em"
  code:
    fontFamily: "JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: "24px"
rounded:
  code: "3px"
  focus: "2px"
spacing:
  quarter: "6px"
  half: "12px"
  u: "24px"
  u-1-5: "36px"
  u2: "48px"
  u3: "72px"
  u4: "96px"
  gutter: "48px"
  margin: "216px"
  measure: "68ch"
components:
  entry-row:
    textColor: "{colors.ink-navy}"
    typography: "{typography.entry-title}"
    height: "72px"
  entry-row-hover:
    backgroundColor: "rgba(61,90,156,.07)"
  nav-link:
    textColor: "{colors.ink-navy}"
    typography: "{typography.label}"
    padding: "12px 0"
  nav-link-active:
    textColor: "{colors.margin-blue}"
  subject-filter:
    textColor: "{colors.ink-navy}"
    typography: "{typography.frame}"
    padding: "12px 0"
  masthead:
    backgroundColor: "{colors.paper}"
    height: "72px"
  code-block:
    backgroundColor: "{colors.code-paper}"
    textColor: "{colors.ink-navy}"
    typography: "{typography.code}"
    rounded: "{rounded.code}"
    padding: "11px 24px"
  inline-code:
    backgroundColor: "{colors.code-paper}"
    rounded: "{rounded.code}"
    padding: "1px 5px"
  sample-note:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.margin-blue}"
    typography: "{typography.frame}"
    padding: "11px 24px"
  pager-link:
    textColor: "{colors.ink-navy}"
    padding: "12px 0"
  footer:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-soft}"
    height: "72px"
---

# Design System: Dan File

## Overview

**Creative North Star: "The Quad-Ruled Notebook"**

The site is one person's working notebook printed on cool white quad paper. A 24px blue ruling is the visible ground of every page, and every block edge, row height and line height is a whole or half square of that ruling. Entries are numbered in a wide left margin column the way a lab notebook is, oldest is No. 1, and the number travels with the entry from the list to the post head to the pager. The page explains nothing about itself: the grid, the margin and the numbers carry the identity.

Two inks do all the work: navy for writing, a mid-blue for what the notebook's owner adds in the margin (numbers, labels, list markers, figure numbers). Hanken Grotesk at heavy weights is the frame voice (name, headings, labels, dates); Source Serif 4 is the reading voice; JetBrains Mono appears only inside code. In dark mode the same notebook becomes a blueprint at night: navy ground, faint grid, pale ink.

The world refuses the cream-serif essay page and the terminal dev blog, and it refuses the red margin line of a school exercise book, which the author explicitly removed.

**Key Characteristics:**
- Visible 24px quad ruling as the page ground; the reading column is opaque paper over it.
- A 216px margin column on desktop that holds entry numbers and metadata, right-aligned against the gutter.
- Rows, mastheads and footers three squares tall (72px), separated by 1px blue rules.
- Two inks (navy, mid-blue), no accent hue, no gradients, no shadows.
- Heavy grotesque frame, calm serif reading text, mono only for code.

## Colors

A restrained blue-on-white notebook palette: one paper, one ruling, two inks and a hairline rule, mirrored into a navy blueprint for dark mode.

### Primary
- **Margin Blue** (#3d5a9c; blueprint #93acdf): the notebook owner's annotation ink. Entry numbers, post numbers, uppercase labels, subject names in rows, list markers, figure and footnote numbers, active nav, focus rings. Never a fill.

### Neutral
- **Paper** (#fbfcfe; blueprint #0f1828): the sheet. Also the opaque backing of the reading column, masthead, footer and sample note so text never sits on the grid.
- **Grid Blue** (#d6e2f3; blueprint #1b2942): the 1px quad ruling, drawn every 24px across the whole body; also the inline-code border.
- **Ink Navy** (#14213d; blueprint #dfe6f4): all running text and headings; the 2px heavy rule under table heads and above the pager.
- **Ink Soft** (#3a4767; blueprint #a9b6cf): dates, meta, captions, footnotes, blockquotes, footer.
- **Rule Blue** (#9fb6dc; blueprint #34496f): 1px separators between entry rows, under the masthead, above the footer, around code blocks, figures and the sample note; resting link underline color.
- **Code Paper** (#f1f5fb; blueprint #142036): code block and inline-code ground.
- **Select Blue** (#cddbf3; blueprint #2b4170): text selection.
- **Wash** (rgba(61,90,156,.07); blueprint rgba(147,172,223,.08)): the only tint, used for the entry-row hover.

### Named Rules
**The Two Inks Rule.** Text is navy or mid-blue and nothing else; mid-blue marks what the margin adds (numbers, labels, markers), navy carries what the entry says. Syntax highlighting is the single sanctioned exception, and its hues are muted to sit with the inks.

**The No Red Line Rule.** The notebook has no red margin rule and no red anywhere in the frame; the margin is defined by space and right-aligned numbers, not by a colored line.

## Typography

**Display / Frame Font:** Hanken Grotesk (variable 100 to 900, self-hosted WOFF2), fallback ui-sans-serif, system-ui. Used heavy (800) for the name, titles and numbers, and at 500 to 600 for nav, meta and labels.
**Body Font:** Source Serif 4 (variable 200 to 900, roman and italic, optical sizing on), fallback Charter, Georgia. The reading voice for posts, entry titles and the lede.
**Mono Font:** JetBrains Mono 400, fallback ui-monospace, SFMono-Regular, Menlo. Code and kbd only.

### Hierarchy
- **Display** (800, clamp 56 to 96px, line-height 1, -0.035em): the site name on the home page only.
- **List Title** (800, clamp 40 to 64px on a 72px line, -0.03em): subject and section page titles.
- **Headline** (800, clamp 36 to 56px, 1.07, -0.03em, max 18em, balanced): post titles.
- **Post Number** (800, 56px on 72px, -0.02em, tabular): the entry number in a post's margin, with a 16px uppercase "No." prefix; 44px under 1100px, 32px under 760px.
- **Margin Number** (800, 26px, tabular): entry numbers in list rows; 20px on phones.
- **Section Head** (h2: 800, 28px, 1.25) and **Subsection Head** (h3: 700, 21px; h4: 700, 17px): grotesque headings inside prose.
- **Entry Title / Lede** (serif 400, 21px): list row titles (1.3) and the home lede (36px line, max 34em).
- **Body** (serif 400, 18px, 1.65; 17px on phones; measure 68ch, hyphenated): post prose.
- **Frame** (grotesque 500, 14 to 15px on a 24px line): dates, meta, subject filters, captions, footer, tables.
- **Label** (grotesque 600, 11 to 13px, uppercase, 0.1 to 0.14em tracking, margin blue): margin metadata, nav (15px), table heads, pager direction, definition terms in post meta.
- **Code** (mono 400, 15px on a 24px line; inline at 0.84em).

### Named Rules
**The Mono Is For Code Rule.** JetBrains Mono appears only inside code and kbd. Numbers, dates and labels are Hanken Grotesk with tabular figures, never mono.

**The Frame Speaks Grotesque Rule.** Everything that frames an entry (name, titles, numbers, nav, meta, captions, tables) is Hanken Grotesk; only the writing itself and entry titles are serif.

## Layout

One unit governs everything: the square (`--u`, 24px). Line heights for frame text are 24px; rows, masthead and footer are 72px (three squares); vertical gaps are 6, 12, 24, 36, 48, 72 and 96px.

Every page uses the same four-column frame: margin column (216px, nine squares), gutter (48px), content (fluid), right edge (72px). Entry rows add two fixed columns of 192px for subject and date and span the full sheet edge to edge with 1px rule-blue separators. The reading column is capped at 68ch and painted opaque paper with a 24px paper halo (`box-shadow: 0 0 0 24px paper`) so the grid stops at its edge; code blocks bleed one square past it on both sides.

Breakpoints: at 1100px the margin narrows to 120px (five squares) and the gutter to 24px; at 760px the margin collapses to 48px, the margin content (home notebook line, list label, post number and meta, revisions) moves into the content column, and entry rows become two lines with the number spanning both.

### Named Rules
**The Whole Squares Rule.** Block edges, row heights and frame line heights land on multiples of 24px (halves and quarters for padding). Borders are compensated (11px padding beside a 1px border) so outer edges stay on the ruling.

**The Margin Holds The Numbers Rule.** On desktop, entry numbers, post numbers, post meta and revision history live in the 216px margin column, right-aligned against the gutter; the content column holds only titles and writing.

## Elevation & Depth

Flat. There are no shadows for elevation anywhere; depth comes only from opaque paper laid over the visible grid (reading column, masthead, footer, sample note). The single `box-shadow` in the system is a zero-blur paper halo used as a mask, not a lift.

### Shadow Vocabulary
- **Paper halo** (`box-shadow: 0 0 0 24px var(--paper)`; 12px on phones): extends the reading column's opaque paper one square past its text so prose never touches the ruling.

### Named Rules
**The Paper Over Grid Rule.** Layering is expressed by covering the grid with paper, never by casting a shadow.

## Shapes

Square-cornered and ruled. Corners are square except code surfaces (3px) and the focus ring (2px). Edges are 1px rule-blue hairlines; 2px navy rules mark the heaviest divisions (under table heads, above the pager); 2px underlines at a 6px offset mark the current nav item and subject. Figures get a 1px rule-blue frame on white.

## Components

### Entry Row (signature)
The notebook's index line. A full-width link three squares tall (min 72px): margin number (26px, 800, margin blue, right-aligned, 24px from the gutter), serif title (21px), uppercase subject (13px, 0.12em, margin blue) and tabular date (15px, ink soft, right-aligned). A revised entry carries a small "rev. N" label after the title. Rows sit between 1px rule-blue lines. Hover: wash fill, title underline in rule blue, number nudges 6px left (0.35s, ease-out expo). Focus: 2px blue outline inset 2px, square.

### Navigation
Uppercase grotesque links (600, 15px, 0.1em) with 12px vertical padding to give a 48px hit band, 36px apart. Hover turns margin blue; the current page is margin blue with a 2px underline at 6px offset.

### Subject Filters
A labeled row ("Subjects" label, 12px uppercase blue) of grotesque links (500, 15px) each followed by a 12px tabular count in margin blue. Current subject goes to weight 800 with the 2px underline.

### Masthead
Inner-page header, 72px tall on opaque paper with a 1px rule beneath: site name (800, 22px) right-aligned in the margin column, nav in the content column.

### Post Head
Margin column carries "No. N" (post number) and a definition list of Written, Subject, Reading (11px uppercase blue terms, 14px frame values); the content column carries the headline. An optional revision history sits in the margin beside the prose: 11px "Revisions" label, then dated notes (13px on an 18px line, date in 600 ink).

### Prose
Serif body on opaque paper, 24px paragraph spacing. Links are navy with a margin-blue underline and turn blue on hover. Heading anchors (#) appear on hover. List markers are margin blue. Blockquotes are italic ink soft with a 24px indent and no bar. Tables are grotesque 15px, tabular, with 12px uppercase blue heads over a 2px navy rule and 1px rule-blue row lines. Figures are auto-numbered "Fig. N" in bold blue before a 14px grotesque caption. Footnote refs are bold grotesque blue.

### Code Block
Code paper ground, 1px rule-blue border, 3px corners, 11px by 24px padding, 15px mono on a 24px line, bleeding one square past the measure on each side. Inline code: code paper, 1px grid-blue border, 3px corners, 1px by 5px padding. Chroma tokens are muted notebook inks (keywords #2d3f8f bold, strings #2f6b4f, comments #58648a italic, numbers #9a4a1c, builtins #5b3e9a), with a brighter blueprint set in dark mode.

### Pager
Two columns under a 2px navy rule, 72px below the prose: a 12px uppercase blue direction label ("Previous · No. N") over a 19px bold grotesque title that turns blue on hover. Single column on phones.

### Sample Note
A boxed frame-text note (14px, margin blue) on opaque paper with a 1px rule-blue border, used only to mark placeholder entries as samples.

### Footer
72px band on opaque paper with a 1px rule above: site name, notebook number and RSS in 14px ink-soft grotesque.

## Do's and Don'ts

### Do:
- **Do** keep the 24px quad ruling (#d6e2f3 on #fbfcfe) visible as the page ground and lay opaque paper over it wherever text is read.
- **Do** size rows, mastheads and footers to three squares (72px) and frame line heights to one square (24px).
- **Do** put entry numbers right-aligned in the margin column (216px on desktop) in margin blue (#3d5a9c), Hanken Grotesk 800 with tabular figures.
- **Do** separate list rows and bands with 1px rule-blue (#9fb6dc) hairlines; reserve 2px navy (#14213d) for table heads and the pager.
- **Do** set reading text in Source Serif 4 at 18px/1.65 within 68ch.
- **Do** mirror every color token in the blueprint scheme when adding one.
- **Do** keep motion to color and small transforms on the ease-out-expo curve (cubic-bezier(.16,1,.3,1), 0.2 to 0.35s), disabled under reduced motion.

### Don't:
- **Don't** draw a red (or any colored) vertical margin line; the author removed it.
- **Don't** drift toward the cream-paper serif essay page or the terminal/monospace dev blog.
- **Don't** use JetBrains Mono for anything but code.
- **Don't** add elevation shadows, gradients or a third accent hue.
- **Don't** stack an uppercase label above a heading as a kicker; uppercase labels belong in the margin column, in table heads, or as the label of a control row.
- **Don't** round corners beyond the 3px code surfaces.
