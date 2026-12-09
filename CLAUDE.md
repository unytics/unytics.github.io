# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a static marketing website for Unytics (unytics.io), hosted on GitHub Pages. The site showcases fractional Head of Data services, data applications portfolio, and open-source tools. It's a bilingual website supporting English and French.

## Site Structure

- **`/src/templates/`**: Shared HTML layout template (`layout.html`)
- **`/src/homepage/`**: Homepage content fragments (`en.html`, `fr.html`)
- **`/src/blog/`**: Blog markdown posts in English (`*.md`)
- **`/src/blog/fr/`**: Blog markdown posts in French (`*.md`)
- **`build.py`**: Build script — generates all HTML from `src/` into root
- **Root**: English homepage (`index.html` — generated)
- **`/fr/`**: French homepage (`fr/index.html` — generated)
- **`/blog/`**: Generated blog HTML (indexes + post pages)
- **`/static/`**: Shared CSS and JavaScript files (`style.css`, `script.js`)
- **`/assets/`**: All images, logos, and static assets
- **404 page**: `404.html` at root only (GitHub Pages limitation)
- **SEO files**: `sitemap.xml`, `sitemap_index.xml`, `robots.txt`, `CNAME`

## Key Architecture Patterns

### Language System

The site implements client-side language detection and switching:
- Browser language auto-detection on first visit
- localStorage persistence of language preference
- Manual language selection overrides auto-detection
- Language switcher buttons in navigation
- French URLs use `/fr/` prefix with proper hreflang tags

### Path Resolution

All generated pages use absolute paths:
- CSS: `href="/static/style.css"`
- JS: `src="/static/script.js"`
- Assets: `src="/assets/filename.ext"`
- Favicon: `href="/assets/favicon.ico"`

### JavaScript Features (static/script.js)

Single shared JavaScript file handles:
- Language detection, switching, and preference storage
- Mobile menu toggle
- Accordion functionality for case study details
- Email copy-to-clipboard with toast notifications
- Dynamic content based on current page language

## Custom Slash Commands

The `.claude/commands/` directory contains workflow automation:

- **`/screenshot`**: Copies most recent screenshot from Windows Screenshots folder (`/mnt/c/Users/conta/Pictures/Screenshots/`) to `assets/`, with optional renaming
- **`/download`**: Copies most recent file from Windows Downloads folder (`/mnt/c/Users/conta/Downloads/`) to `assets/`, with optional renaming
- **`/generate-french`**: Translates English `index.html` to French with proper structure, paths, and metadata

## Content Update Workflow

**IMPORTANT**: When the user requests content updates to the website:
1. **Always update the English version first** (homepage: `src/homepage/en.html`, blog: `src/blog/*.md`)
2. **Then update the French version** (homepage: `src/homepage/fr.html`, blog: `src/blog/fr/*.md`)
3. Both versions must be kept in sync with equivalent translations
4. **After any content change**, run `uv run build.py` to regenerate all HTML

This ensures both language versions stay consistent and up-to-date.

## Blog Workflow

Blog posts are written and edited in English in `src/blog/*.md`. French translations are maintained in `src/blog/fr/*.md` with the same filenames.

**IMPORTANT**: When a blog post is created or edited:
1. Write/edit the English version in `src/blog/*.md`
2. Create/update the matching French translation in `src/blog/fr/*.md` (same filename)
3. Each file has its own YAML frontmatter with `title`, `description`, and `date`
4. French frontmatter must have translated `title` and `description`
5. Run `uv run build.py` to regenerate all HTML

The build script requires a French translation for every English blog post — it will fail if one is missing.

**Internal links can point to later posts**: a post may link to any other post, whatever its frontmatter `date` — an overview links to the deep dives written after it, and an older post gets a link to the newer post that develops it. The only requirement is that the target exists in `src/blog/` when the link is pushed: `build.py` publishes every post regardless of its date.

## Translation Guidelines

When creating or updating French translations:
- Translate "Fractional Head of Data" as "Responsable des Données Fractionné"
- Keep technical terms and product names in English where appropriate
- Update all meta tags: title, description, og:*, twitter:*, keywords
- Set `lang="fr"` on `<html>` tag
- Update canonical URL to `https://unytics.io/fr/`
- Set `og:locale` to `fr_FR`, `og:locale:alternate` to `en_US`
- Ensure French button has `active` class, English button does not
- **Never translate**: class names, IDs, data attributes, anchor links, external URLs

## SEO Considerations

- Both language versions have full hreflang implementation
- Sitemap includes both language versions with proper annotations
- Meta tags are fully localized per language
- Canonical URLs point to correct language version
- Social media metadata (Open Graph, Twitter Cards) is localized

## Asset Management

All images live in `/assets/`:
- Logos for open-source tools (SVG format)
- Portfolio screenshots (PNG format)
- Profile photos (JPG format)
- Favicon (ICO and SVG formats)

When adding new assets, use the `/screenshot` or `/download` commands to copy from Windows filesystem.

## Development Workflow

The site uses a Python build script (`build.py`) to generate HTML from templates and content:
- Run `uv run build.py` to build all pages (homepage + blog)
- Run `uv run build.py serve` to build and start a local dev server on port 8000
- Run `uv run build.py serve --port 3000` for a custom port
- Generated HTML files are committed to the repo (required for GitHub Pages)
- GitHub Pages automatically serves updates on push
- Edit content in `src/homepage/*.html` (homepage) or `src/blog/*.md` (blog posts)
- Edit shared layout in `src/templates/layout.html`
- Edit styles in `static/style.css` and scripts in `static/script.js`

## GitHub Pages Hosting

- Custom domain: `unytics.io` (configured via CNAME)
- Repository: `unytics.github.io`
- Branch: `master`
- Root directory serves English site
- Subdirectories serve alternate languages
- Single 404.html at root handles all not-found scenarios
- **Source files are kept off the site by `_config.yml`**: Pages runs Jekyll on the whole branch root, which publishes every file and renders each Markdown file with front matter as its own page (`src/blog/<slug>.md` was public at `/src/blog/<slug>.html`, unpublished posts included). Any new source or internal file at the root (scripts, notes, drafts) goes into its `exclude` list.
- **Any new source or internal file at the root also goes into the excludes of the "Assemble the site" step** of `.github/workflows/site.yml`, which builds the site that GitHub Actions deploys.

## CI: `.github/workflows/site.yml`

- **Pull requests**: runs `uv run build.py`; fails if the build fails (e.g. a blog post without its French translation) or if the committed pages differ from its output. Always commit the result of `uv run build.py`.
- **Push to `master`**: deploys the site built by the workflow when Settings > Pages > Source is "GitHub Actions"; while it is "Deploy from a branch", Pages publishes the branch itself and the workflow waits for it.
- **Preview of each pull request** (from a branch of this repository): the built site is deployed to the Cloudflare Pages project `unytics-io-preview`, at `https://pr-<number>.unytics-io-preview.pages.dev/` ("View deployment" on the pull request), not indexed by search engines (`X-Robots-Tag: noindex` on every response, no sitemap, canonical and hreflang still on `unytics.io`). Needs the `CLOUDFLARE_ACCOUNT_ID` secret and the "Cloudflare Pages: Edit" permission on the token (token "GitHub – unytics.github.io deploy"); without them the job only warns.
- **Cloudflare cache**: once deployed, purges this site's paths from the Cloudflare cache of `unytics.io` (`/`, the root files, and `/blog`, `/fr`, `/static`, `/assets` by prefix), never `/bigfunctions/` or `/bi-components/`. Needs the `CLOUDFLARE_API_TOKEN` repository secret (Zone Read and Cache Purge on the `unytics.io` zone); without it the step only warns.
