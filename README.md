# Dan File: working notes

A personal blog built with [Hugo](https://gohugo.io), hosted on GitHub Pages.

## Write a post

```sh
hugo new posts/my-post-name.md     # creates a draft
hugo server -D                     # preview at http://localhost:1313 (drafts included)
```

Set `draft: false` (or delete the line) when it's ready, then push to `main`.

Front matter:

```yaml
title: "Which primes are sums of two squares?"
date: 2026-12-08
subjects: ["Math"]                  # one or more; each gets its own page under /subjects/
revisions:                         # optional, shown in the margin
  - date: 2026-12-10
    note: Fixed a sign in the second equation.
```

Entry numbers (No. 1, 2, 3…) come from the date order and are assigned automatically.

**Math:** `$inline$` or `\(inline\)`, `$$display$$` or `\[display\]`. It's rendered to HTML at build time (KaTeX), so pages ship no math JavaScript. The KaTeX stylesheet and fonts are hosted in `static/katex/` (v0.19.1). If equations ever look misaligned after a Hugo upgrade, the stylesheet probably needs updating to the KaTeX version that Hugo's release notes ask for.

**Code:** fenced blocks with a language, e.g. ```` ```python ````.

**Figures:** put the post in a folder (`content/posts/my-post/index.md`), drop the image next to it, and write
`![Alt text describing the image](plot.png "Caption shown under the figure")`. Figures are numbered automatically.

## Deploy

1. Create a GitHub repo and push this folder to `main`.
2. In the repo: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Each push to `main` builds and publishes via `.github/workflows/hugo.yml`.

For a custom domain, add it under Settings → Pages and add a `static/CNAME` file containing the domain.

## Placeholders to replace

- `content/about.md` and `content/now.md` are placeholders.
- `title` in `hugo.toml` if the blog gets a name other than "Dan File".
