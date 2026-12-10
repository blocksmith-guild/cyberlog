# BlockSmith central blog feed (GitHub Pages, blog.digitalsmith.ch)

This repo publishes the blog posts and one central RSS feed at
`https://blog.digitalsmith.ch/feed.xml`. The landing page on www.asymmetric.ch
(and anything else: newsletter tools, LinkedIn automations, agents) reads that one feed.

## Set up once

1. Push this folder to the public repo `blocksmith-guild/cyberlog`:
   ```
   git init -b main
   git add .
   git commit -m "Blog feed"
   git remote add origin https://github.com/blocksmith-guild/cyberlog.git
   git push -u origin main
   ```
2. In the repo: Settings → Pages → Build from branch `main`, folder `/ (root)`.
   The `CNAME` file sets the custom domain to `blog.digitalsmith.ch`.
3. DNS for digitalsmith.ch: `blog` CNAME `blocksmith-guild.github.io`.
4. Optional but recommended: in your GitHub account settings → Pages, verify `digitalsmith.ch`
   (a TXT record), so no other GitHub account can claim the subdomain.
5. Once the certificate is issued (Settings → Pages shows it), tick "Enforce HTTPS".
6. Check `https://blog.digitalsmith.ch/feed.xml`.

## Publish a post

Add a Markdown file to `_posts/` named `YYYY-MM-DD-short-title.md`, then run `./build.sh` to make its hero:

```
---
layout: post
title: "Post title"
date: 2026-12-15 09:00:00 +0100
description: "One or two sentences. This is what the landing page and RSS readers show."
tags: [authentication]
---

Post text in Markdown.
```

Commit and push. GitHub Pages rebuilds the site and `feed.xml` (latest 20 posts)
automatically; the landing page shows the newest 3 on its next load.

## Notes

- GitHub Pages sends `Access-Control-Allow-Origin: *`, so the landing page can read the
  feed from another domain in the browser.
- A post dated in the future is not published until that date (Jekyll default).

## Build locally (heroes, site, feed)

    ./build.sh            # heroes -> Jekyll build in _site/ -> feed and page checks
    ./build.sh serve      # same, then preview at http://127.0.0.1:4000/
    ./build.sh --force    # regenerate every hero

`scripts/heroes.py` makes `assets/heroes/<slug>.jpg` (1200x630, also the social preview) from each
post's front matter, with the brand assets in `$BRAND_DIR` (default
`~/Pictures/images/assets/blockSmith/branding`). Optional front matter: `hero_bg:` (a file in
`backgrounds/`), `hero_title:` (shorter title for the image). Text after the first ". " or ": " of
the title is drawn in cyber-red. Commit the heroes; `_site/` is not committed, GitHub Pages builds it.

Drafts live in `_pending` (a link to the articles folder): not built, not committed.
