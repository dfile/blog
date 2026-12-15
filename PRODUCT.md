# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Hugo (already installed via Homebrew; single binary, no Node dependencies) with Markdown posts, KaTeX for math, Hugo's built-in Chroma highlighting for code. Static output deployed to GitHub Pages via a GitHub Actions workflow. Chosen with the user over Astro for durability and zero dependencies; revisit Astro only if interactive JS demos become a need.

## Users

Primarily the author: the blog is a place to think in public, working through ideas in math and data science. Secondary readers are curious technical people who arrive from a link or search and read one post closely; they are a bonus, not the target.

## Product Purpose

A personal blog that makes it easy to write and publish technical reasoning (prose, equations, code, static plots) and keeps it readable for years. Success: the author publishes without friction, and a reader can follow a derivation or argument end to end without the page getting in the way.

## Positioning

One person's working notebook in mathematics and data science. The unfinished, exploratory voice is the point; it is not a polished tutorial site or a résumé.

## Operating Context

Posts are written as Markdown files in a git repo and published by pushing to GitHub. Readers arrive on desktop and mobile, mostly to single posts, and spend real time reading math and code.

## Capabilities and Constraints

- Must render inline and display LaTeX math and syntax-highlighted code blocks well.
- Figures are static images (plots exported from Python); no notebooks or interactive demos for now.
- Topics: math and data science (narrowed by the user on 2026-12-13 from a wider list that included software, SRE, running and music). Readers need to be able to browse by topic.
- Static hosting only (GitHub Pages): no server, no database.
- Open: custom domain (the user has one, not yet given). Site title defaults to "Dan File" until the user names the blog.

## Brand Commitments

None yet beyond the author's name.

## Evidence on Hand

No existing posts, logo or assets. Do not fabricate posts, bios, credentials or reader quotes; placeholder content must be clearly marked as a sample.

Confirmed author facts (from the user, 2026-12-13; used on the About page): data scientist in financial services; background in number theory, specifically automorphic representation theory, with five years of research after the Ph.D. before a career change to data science for financial services; inventor on several patents for machine-learning-assisted systems for cloud computing; recent breakthroughs in number theory have revived their interest, and they are reading about the Riemann Hypothesis and elliptic curve cryptography. Do not add specifics beyond these (institutions, patent counts, dates). The user asked (2026-12-13) that the site not name their employer: keep the employer's name off public pages and out of this repo.

## Product Principles

1. Writing comes first: publishing a post is just adding a Markdown file.
2. Reading math and code is the core experience; everything else is secondary.
3. Exploratory and honest: drafts of thought are welcome, so the site should not feel like a corporate portfolio.
4. Durable and simple: static files, no dependencies the author has to babysit.
