# /// script
# dependencies = ["markdown"]
# ///
"""Build script for unytics.io — generates homepage + blog HTML from templates and markdown."""

import gzip
import http.server
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
SITE_URL = "https://unytics.io"
BOOKING_URL = "https://unytics.io/book-meeting/"

NEWSLETTER_FORM = {
    "en": "https://cdn.forms-content.sg-form.com/aebe3f17-38d0-11f1-b0e1-1649d933d8bb",
    "fr": "https://cdn.forms-content.sg-form.com/7a15104f-38d2-11f1-b0e1-1649d933d8bb",
}

I18N = {
    "en": {
        "lang": "en",
        "nav_pitfalls": "Pitfalls",
        "nav_solutions": "Solutions",
        "nav_case_studies": "Case Studies",
        "nav_offers": "Offers",
        "nav_about": "About Unytics",
        "nav_cta": "Free Data Call",
        "skip_link_text": "Skip to main content",
        "copyright_text": "All rights reserved.",
        "toast_text": "Email copied to clipboard!",
        "privacy_label": "Privacy policy",
        "privacy_url": "/privacy/",
        "newsletter_btn": "Subscribe to Newsletter",
        "newsletter_form_url": NEWSLETTER_FORM["en"],
        "home_url": "/",
        "blog_index_url": "/blog/",
        "og_locale": "en_US",
        "og_locale_alt": "fr_FR",
        "en_active": "active",
        "fr_active": "",
    },
    "fr": {
        "lang": "fr",
        "nav_pitfalls": "Pi\u00e8ges",
        "nav_solutions": "Solutions",
        "nav_case_studies": "Cas Clients",
        "nav_offers": "Offres",
        "nav_about": "A propos d'Unytics",
        "nav_cta": "Appel Data Gratuit",
        "skip_link_text": "Aller au contenu principal",
        "copyright_text": "Tous droits r\u00e9serv\u00e9s.",
        "toast_text": "Email copi\u00e9 dans le presse-papier !",
        "privacy_label": "Politique de confidentialit\u00e9",
        "privacy_url": "/fr/confidentialite/",
        "newsletter_btn": "S'abonner \u00e0 la Newsletter",
        "newsletter_form_url": NEWSLETTER_FORM["fr"],
        "home_url": "/fr/",
        "blog_index_url": "/blog/fr/",
        "og_locale": "fr_FR",
        "og_locale_alt": "en_US",
        "en_active": "",
        "fr_active": "active",
    },
}


def homepage_nav_links(i18n: dict) -> str:
    return (
        f'<li><a href="{i18n["home_url"]}#pain-points">{i18n["nav_pitfalls"]}</a></li>\n'
        f'                <li><a href="{i18n["home_url"]}#services">{i18n["nav_solutions"]}</a></li>\n'
        f'                <li><a href="{i18n["home_url"]}#data-applications">{i18n["nav_case_studies"]}</a></li>\n'
        f'                <li><a href="{i18n["home_url"]}#about">{i18n["nav_offers"]}</a></li>\n'
        f'                <li><a href="{i18n["blog_index_url"]}">Blog</a></li>'
    )


def blog_nav_links(i18n: dict) -> str:
    return f'<li><a href="{i18n["home_url"]}">{i18n["nav_about"]}</a></li>'


HOMEPAGE_EN_HEAD_EXTRA = """\
<meta name="keywords" content="fractional head of data, fractional data leadership, data consulting, data apps, data team scaling, BigQuery, fraud prevention, self-service data platform, data leadership, scale-up, data engineering, serverless architecture">

    <!-- Structured Data -->
    <script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "Unytics",
        "description": "Fractional Head of Data for scale-ups. Strategic leadership and execution: Revenue-generating Data Apps, team scaling, self-service platforms. Ex-Head of Data at Nickel (0 to 40 people, 800+ users).",
        "url": "https://unytics.io",
        "founder": {
            "@type": "Person",
            "name": "Paul Marcombes",
            "jobTitle": "Fractional Head of Data",
            "sameAs": "https://linkedin.com/in/paul-marcombes/"
        },
        "areaServed": "Worldwide",
        "serviceType": ["Fractional Head of Data", "Data Apps", "Data Team Scaling", "Serverless Data Architecture", "Fraud Prevention", "Self-Service Data Platform"]
    }
    </script>"""

HOMEPAGE_FR_HEAD_EXTRA = """\
<meta name="keywords" content="head of data \u00e0 temps partiel, head of data fractionn\u00e9, conseil data, data apps, croissance \u00e9quipe data, BigQuery, pr\u00e9vention fraude, plateforme data self-service, leadership data, scale-up, ing\u00e9nierie des donn\u00e9es, architecture serverless">

    <!-- Structured Data -->
    <script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "Unytics",
        "description": "Head of Data \u00e0 temps partiel pour scale-ups. Leadership strat\u00e9gique et ex\u00e9cution : Data Apps g\u00e9n\u00e9ratrices de revenus, croissance d'\u00e9quipe, plateformes self-service. Ex-Head of Data Nickel (0 \u00e0 40 personnes, 800+ utilisateurs).",
        "url": "https://unytics.io/fr/",
        "founder": {
            "@type": "Person",
            "name": "Paul Marcombes",
            "jobTitle": "Head of Data \u00e0 temps partiel",
            "sameAs": "https://linkedin.com/in/paul-marcombes/"
        },
        "areaServed": "Worldwide",
        "serviceType": ["Head of Data \u00e0 temps partiel", "Data Apps", "Croissance \u00e9quipe data", "Architecture data serverless", "Pr\u00e9vention fraude", "Plateforme data self-service"]
    }
    </script>"""

HOMEPAGE_CONFIG = {
    "en": {
        "title": "Unytics - Fractional Head of Data | Turn Your Data Team Into a Revenue Driver",
        "description": "Fractional Head of Data for scale-ups. Strategic leadership and execution: Revenue-generating Data Apps (\u20ac2M+ fraud prevention), team growth from 0 to 40 people, 800+ self-service users. By Paul Marcombes, ex-Head of Data at Nickel.",
        "canonical_url": f"{SITE_URL}/",
        "og_type": "website",
        "hreflang_en": f"{SITE_URL}/",
        "hreflang_fr": f"{SITE_URL}/fr/",
        "content_file": "src/homepage/en.html",
        "output_file": "index.html",
        "head_extra": HOMEPAGE_EN_HEAD_EXTRA,
    },
    "fr": {
        "title": "Unytics - Head of Data \u00e0 temps partiel | Transformez votre \u00e9quipe data en g\u00e9n\u00e9rateur de revenus",
        "description": "Head of Data \u00e0 temps partiel pour scale-ups. Leadership strat\u00e9gique et ex\u00e9cution : Data Apps g\u00e9n\u00e9ratrices de revenus (\u20ac2M+ pr\u00e9vention fraude), croissance d'\u00e9quipe de 0 \u00e0 40 personnes, 800+ utilisateurs autonomes. Par Paul Marcombes, ex-Head of Data Nickel.",
        "canonical_url": f"{SITE_URL}/fr/",
        "og_type": "website",
        "hreflang_en": f"{SITE_URL}/",
        "hreflang_fr": f"{SITE_URL}/fr/",
        "content_file": "src/homepage/fr.html",
        "output_file": "fr/index.html",
        "head_extra": HOMEPAGE_FR_HEAD_EXTRA,
    },
}


# The privacy policy: src/privacy/<lang>.md, one page per language. Its URL is in I18N (privacy_url).
PRIVACY_PATHS = {"en": I18N["en"]["privacy_url"], "fr": I18N["fr"]["privacy_url"]}
PRIVACY_DATE = "2026-12-16"  # the effective date, for the sitemap


def build_privacy(lang: str, template: str) -> None:
    """Build the privacy policy page of a language from src/privacy/<lang>.md."""
    i18n = I18N[lang]
    metadata, body = parse_frontmatter((SRC / "privacy" / f"{lang}.md").read_text(encoding="utf-8"))
    title = metadata["title"]
    # [TOC] in the markdown becomes a clickable table of contents of the H2 and H3; each heading
    # sets its own id ({#playground}), the same in both languages, so that links to sections stay stable
    toc_title = {"en": "Contents", "fr": "Sommaire"}[lang]
    html_body = markdown.markdown(
        body,
        extensions=["tables", "attr_list", "toc"],
        extension_configs={"toc": {"toc_depth": "2-3", "title": toc_title}},
    )
    html_body = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", html_body, count=1)
    effective = {"en": "Effective date:", "fr": "Date d'entr\u00e9e en vigueur :"}[lang]
    content = f"""
        <article class="blog-post privacy-policy">
            <div class="container">
                <div class="blog-post-header">
                    <p class='blog-post-date'>{effective} {metadata["date"]}</p>
                    <h1>{title}</h1>
                </div>
                <div class="blog-post-content">
                    {html_body}
                </div>
            </div>
        </article>"""
    path = PRIVACY_PATHS[lang]
    context = {
        **i18n,
        "title": f"{title} | Unytics",
        "description": metadata.get("description", ""),
        "canonical_url": f"{SITE_URL}{path}",
        "og_type": "website",
        "hreflang_en": f"{SITE_URL}{PRIVACY_PATHS['en']}",
        "hreflang_fr": f"{SITE_URL}{PRIVACY_PATHS['fr']}",
        "content": content,
        "head_extra": "",
        "nav_links": blog_nav_links(i18n),
    }
    output_path = ROOT / path.strip("/") / "index.html"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_template(template, context), encoding="utf-8")
    print(f"  {output_path.relative_to(ROOT)}")


def slugify(filename: str) -> str:
    """Convert a markdown filename to a URL-safe slug."""
    name = Path(filename).stem
    slug = name.lower()
    slug = re.sub(r"[^a-z0-9\-]", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    slug = slug.strip("-")
    return slug


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse optional YAML frontmatter from markdown text.

    Returns (metadata_dict, body_text).
    """
    metadata = {}
    body = text

    if text.startswith("---\n") or text.startswith("---\r\n"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            frontmatter_lines = parts[1].strip().splitlines()
            for line in frontmatter_lines:
                if ":" in line:
                    key, _, value = line.partition(":")
                    value = value.strip()
                    # Strip surrounding quotes
                    if (
                        len(value) >= 2
                        and value[0] == value[-1]
                        and value[0] in ('"', "'")
                    ):
                        value = value[1:-1]
                    metadata[key.strip()] = value
            body = parts[2].strip()

    # Fallback: extract title from first H1
    if "title" not in metadata:
        h1_match = re.match(r"^#\s+(.+)$", body, re.MULTILINE)
        if h1_match:
            metadata["title"] = h1_match.group(1).strip()

    # Fallback: extract description from first paragraph
    if "description" not in metadata:
        lines = body.split("\n")
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                metadata["description"] = stripped[:160]
                break

    return metadata, body


def render_template(template: str, context: dict) -> str:
    """Replace {{key}} placeholders in template with context values."""
    result = template
    for key, value in context.items():
        result = result.replace("{{" + key + "}}", str(value))
    # Clean up trailing spaces in class attributes (from empty placeholders)
    result = re.sub(r'class="([^"]*?)\s+"', r'class="\1"', result)
    return result


def read_template() -> str:
    """Read the layout template."""
    return (SRC / "templates" / "layout.html").read_text(encoding="utf-8")


def build_homepage(lang: str, template: str) -> None:
    """Build a homepage HTML file from the template and content fragment."""
    config = HOMEPAGE_CONFIG[lang]
    i18n = I18N[lang]

    content = (ROOT / config["content_file"]).read_text(encoding="utf-8")

    context = {
        **i18n,
        **config,
        "content": content,
        "nav_links": homepage_nav_links(i18n),
    }
    html = render_template(template, context)

    output_path = ROOT / config["output_file"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print(f"  {config['output_file']}")


def build_post(md_path: Path, lang: str, template: str) -> dict:
    """Build a single blog post HTML page. Returns post metadata for the index."""
    text = md_path.read_text(encoding="utf-8")
    metadata, body = parse_frontmatter(text)

    slug = metadata.get("slug") or slugify(md_path.name)
    title = metadata.get("title", slug)
    description = metadata.get("description", "")
    date = metadata.get("date", "")

    i18n = I18N[lang]

    # Convert markdown to HTML
    html_body = markdown.markdown(body, extensions=["fenced_code", "tables"])

    # Remove the H1 from the rendered body since we display it in the header
    html_body = re.sub(r"<h1>.*?</h1>\s*", "", html_body, count=1)

    # Build article content
    back_label = "&larr; Blog" if lang == "en" else "&larr; Blog"
    date_display = date
    newsletter_btn = i18n["newsletter_btn"]
    article_html = f"""
        <article class="blog-post">
            <div class="container">
                <div class="blog-post-topbar">
                    <a href="{i18n["blog_index_url"]}" class="blog-back-link">{back_label}</a>
                    <button class="btn-secondary newsletter-open-btn">{newsletter_btn}</button>
                </div>
                <div class="blog-post-header">
                    {"<p class='blog-post-date'>" + date_display + "</p>" if date_display else ""}
                    <h1>{title}</h1>
                </div>
                <div class="blog-post-content">
                    {html_body}
                </div>
                <button class="btn-secondary newsletter-open-btn">{newsletter_btn}</button>
            </div>
        </article>"""

    # Build hreflang URLs
    if lang == "en":
        hreflang_en = f"{SITE_URL}/blog/{slug}/"
        hreflang_fr = f"{SITE_URL}/blog/fr/{slug}/"
        canonical_url = hreflang_en
    else:
        hreflang_en = f"{SITE_URL}/blog/{slug}/"
        hreflang_fr = f"{SITE_URL}/blog/fr/{slug}/"
        canonical_url = hreflang_fr

    context = {
        **i18n,
        "title": f"{title} | Unytics Blog",
        "description": description,
        "canonical_url": canonical_url,
        "og_type": "article",
        "hreflang_en": hreflang_en,
        "hreflang_fr": hreflang_fr,
        "content": article_html,
        "head_extra": "",
        "nav_links": blog_nav_links(i18n),
    }

    html = render_template(template, context)

    # Write output
    if lang == "en":
        output_path = ROOT / "blog" / slug / "index.html"
    else:
        output_path = ROOT / "blog" / "fr" / slug / "index.html"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print(f"  {output_path.relative_to(ROOT)}")

    return {
        "title": title,
        "description": description,
        "date": date,
        "slug": slug,
        "md_filename": md_path.name,
    }


def build_blog_index(posts: list[dict], lang: str, template: str) -> None:
    """Build the blog listing page."""
    i18n = I18N[lang]

    # Sort by date descending
    sorted_posts = sorted(posts, key=lambda p: p.get("date", ""), reverse=True)

    # Generate cards HTML
    cards = []
    for post in sorted_posts:
        if post.get("url"):
            post_url = post["url"]
        elif lang == "en":
            post_url = f"/blog/{post['slug']}/"
        else:
            post_url = f"/blog/fr/{post['slug']}/"

        badge_html = ""
        if post.get("kind"):
            badge_html = (
                '<span class="blog-card-badge">'
                '<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" '
                'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/><path d="M10 8l5 2-5 2z" fill="currentColor"/>'
                f'</svg>{post["kind"]}</span>'
            )
        date_html = (
            f'<p class="blog-card-date"><span>{post.get("date", "")}</span>{badge_html}</p>'
            if post.get("date") or badge_html else ""
        )
        card_class = "blog-card blog-card-presentation" if post.get("kind") else "blog-card"
        desc_html = f"<p>{post['description']}</p>" if post.get("description") else ""
        cards.append(
            f"""                <a href="{post_url}" class="{card_class}">
                    {date_html}
                    <h2>{post["title"]}</h2>
                    {desc_html}
                </a>"""
        )

    cards_html = "\n".join(cards)
    newsletter_btn = i18n["newsletter_btn"]

    content = f"""
        <section class="blog-listing">
            <div class="container">
                <h1>Blog</h1>
                <button class="btn-secondary newsletter-open-btn">{newsletter_btn}</button>
                <div class="blog-cards">
{cards_html}
                </div>
            </div>
        </section>"""

    if lang == "en":
        canonical_url = f"{SITE_URL}/blog/"
        hreflang_en = f"{SITE_URL}/blog/"
        hreflang_fr = f"{SITE_URL}/blog/fr/"
    else:
        canonical_url = f"{SITE_URL}/blog/fr/"
        hreflang_en = f"{SITE_URL}/blog/"
        hreflang_fr = f"{SITE_URL}/blog/fr/"

    blog_description = {
        "en": "Insights on data leadership, engineering, and AI by Paul Marcombes.",
        "fr": "R\u00e9flexions sur le leadership data, l'ing\u00e9nierie et l'IA par Paul Marcombes.",
    }

    context = {
        **i18n,
        "title": "Blog | Unytics",
        "description": blog_description[lang],
        "canonical_url": canonical_url,
        "og_type": "website",
        "hreflang_en": hreflang_en,
        "hreflang_fr": hreflang_fr,
        "content": content,
        "head_extra": "",
        "nav_links": blog_nav_links(i18n),
    }

    html = render_template(template, context)

    if lang == "en":
        output_path = ROOT / "blog" / "index.html"
    else:
        output_path = ROOT / "blog" / "fr" / "index.html"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print(f"  {output_path.relative_to(ROOT)}")


def build_sitemap(posts: list[dict]) -> None:
    """Build sitemap.xml (and its gzipped copy referenced by sitemap_index.xml)."""
    pages = [("/", "/fr/", "", "1.0"), ("/blog/", "/blog/fr/", "", "0.8")]
    for post in sorted(posts, key=lambda p: p.get("date", ""), reverse=True):
        slug = post["slug"]
        pages.append((f"/blog/{slug}/", f"/blog/fr/{slug}/", post.get("date", ""), "0.7"))
    pages.append((PRIVACY_PATHS["en"], PRIVACY_PATHS["fr"], PRIVACY_DATE, "0.3"))

    urls = []
    for en_path, fr_path, lastmod, priority in pages:
        alternates = (
            f'    <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}{en_path}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="fr" href="{SITE_URL}{fr_path}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{en_path}"/>'
        )
        lastmod_xml = f"    <lastmod>{lastmod}</lastmod>\n" if lastmod else ""
        for path in (en_path, fr_path):
            urls.append(
                f"  <url>\n"
                f"    <loc>{SITE_URL}{path}</loc>\n"
                f"{lastmod_xml}"
                f"    <priority>{priority}</priority>\n"
                f"{alternates}\n"
                f"  </url>"
            )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )

    sitemap_path = ROOT / "sitemap.xml"
    sitemap_path.write_text(xml, encoding="utf-8", newline="\n")
    print(f"  {sitemap_path.relative_to(ROOT)}")

    gz_path = ROOT / "sitemap.xml.gz"
    gz_path.write_bytes(gzip.compress(xml.encode("utf-8"), mtime=0))
    print(f"  {gz_path.relative_to(ROOT)}")

    # Stamp our entry in sitemap_index.xml with the latest post date,
    # leaving the other sitemaps (bigfunctions, bi-components) untouched
    latest = max((p.get("date", "") for p in posts), default="")
    if latest:
        index_path = ROOT / "sitemap_index.xml"
        index_xml = index_path.read_text(encoding="utf-8")
        index_xml = re.sub(
            r"(<loc>https://unytics\.io/sitemap\.xml\.gz</loc>)(\s*<lastmod>[^<]*</lastmod>)?",
            rf"\1\n    <lastmod>{latest}</lastmod>",
            index_xml,
        )
        index_path.write_text(index_xml, encoding="utf-8", newline="\n")
        print(f"  {index_path.relative_to(ROOT)}")


def read_link_entry(md_path: Path) -> dict | None:
    """A blog entry whose frontmatter has a `url` only links to that page (e.g. a presentation).

    No page is built for it, and it needs no translation."""
    metadata, _ = parse_frontmatter(md_path.read_text(encoding="utf-8"))
    if not metadata.get("url"):
        return None
    return {
        "title": metadata.get("title", md_path.stem),
        "description": metadata.get("description", ""),
        "date": metadata.get("date", ""),
        "slug": slugify(md_path.name),
        "url": metadata["url"],
        "kind": metadata.get("kind", ""),
        "md_filename": md_path.name,
    }


def copy_blog_folders() -> None:
    """Copy src/blog/<slug>/ and src/blog/fr/<slug>/ (e.g. an HTML presentation) to blog/<slug>/ and
    blog/fr/<slug>/. Working files are not published: *.md, *.py and the deck/ sources."""
    for src_root, out_root in ((SRC / "blog", ROOT / "blog"), (SRC / "blog" / "fr", ROOT / "blog" / "fr")):
        for folder in sorted(p for p in src_root.iterdir() if p.is_dir() and p.name != "fr"):
            for path in sorted(folder.rglob("*")):
                rel = path.relative_to(folder)
                if path.is_dir() or path.suffix in (".md", ".py") or rel.parts[0] == "deck":
                    continue
                dest = out_root / folder.name / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(path.read_bytes())
                print(f"  {dest.relative_to(ROOT)}")


def build_all() -> None:
    """Build all pages: homepages + blog."""
    template = read_template()

    # Build homepages
    print("Building homepages...")
    for lang in ("en", "fr"):
        build_homepage(lang, template)

    print("Building the privacy policy...")
    for lang in ("en", "fr"):
        build_privacy(lang, template)

    # Discover English blog posts
    en_md_files = sorted(SRC.glob("blog/*.md"))
    if not en_md_files:
        print("No blog posts found in src/blog/*.md")
        return

    # Build blog posts
    print("Building blog posts...")
    en_posts = []
    fr_posts = []

    for md_path in en_md_files:
        link = read_link_entry(md_path)
        if link:
            en_posts.append(link)
            continue

        # Build English version
        post_meta = build_post(md_path, "en", template)
        en_posts.append(post_meta)

        # Build French version (required)
        fr_md_path = SRC / "blog" / "fr" / md_path.name
        if not fr_md_path.exists():
            print(
                f"  ERROR: Missing French translation: {fr_md_path.relative_to(ROOT)}"
            )
            sys.exit(1)

        fr_meta = build_post(fr_md_path, "fr", template)
        fr_posts.append(fr_meta)

    # Link-only entries in either language (no translation required)
    built_names = {p.name for p in en_md_files if not read_link_entry(p)}
    for fr_md_path in sorted(SRC.glob("blog/fr/*.md")):
        if fr_md_path.name in built_names:
            continue
        link = read_link_entry(fr_md_path)
        if link:
            fr_posts.append(link)

    print("Copying blog folders...")
    copy_blog_folders()

    # Build blog indexes
    print("Building blog indexes...")
    build_blog_index(en_posts, "en", template)
    build_blog_index(fr_posts, "fr", template)

    print("Building sitemap...")
    build_sitemap([p for p in en_posts if not p.get("url")])

    print("Done!")


def serve(port: int = 8000) -> None:
    """Start a local HTTP server."""
    import functools

    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(ROOT)
    )
    # Threading server: a browser keeps idle connections open, which would block a single-threaded server
    with http.server.ThreadingHTTPServer(("", port), handler) as httpd:
        print(f"\nServing at http://localhost:{port}")
        print(f"  Homepage EN: http://localhost:{port}/")
        print(f"  Homepage FR: http://localhost:{port}/fr/")
        print(f"  Blog EN:     http://localhost:{port}/blog/")
        print(f"  Blog FR:     http://localhost:{port}/blog/fr/")
        print("\nPress Ctrl+C to stop.\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


def main() -> None:
    args = sys.argv[1:]

    if not args:
        build_all()
    elif args[0] == "serve":
        build_all()
        port = 8000
        if "--port" in args:
            port_idx = args.index("--port") + 1
            if port_idx < len(args):
                port = int(args[port_idx])
        serve(port)
    else:
        print("Usage: uv run build.py [serve [--port PORT]]")
        sys.exit(1)


if __name__ == "__main__":
    main()
