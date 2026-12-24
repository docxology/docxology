# Redirect And Canonical Policy

This site is served by GitHub Pages at `https://danielarifriedman.com/`, with `CNAME` set to the apex domain. GitHub Pages does not support arbitrary server-side redirects in this repository, so canonical hygiene is handled with explicit links, canonical tags, and sitemap discipline.

## Canonical Rules

- Use `https://danielarifriedman.com/` for public canonical URLs.
- Keep `www` URLs out of `rel="canonical"`, Open Graph `og:url`, sitemap `loc`, and machine-readable exports.
- Keep redirect-only or compatibility stub pages out of the sitemap when their canonical target is another page.
- Keep source Markdown paths in GitHub links, but use apex URLs for public HTML pages.
- **Full public crawl:** `robots.txt` uses `Allow: /` with no `Disallow` rules. Sitemap lists index-priority URLs only; `llms.txt` documents the full public path inventory.
- **Publication canonicals:** `works/{citation_key}.html` is the primary index target; `papers/{folder}/` pages use `noindex, follow` and canonical to the matching work page.
- **Catalog routes:** `works/years/` and `works/years/{year}.html` browse works by first publication year and link to their permanent work pages. Each curated project has a `software/{owner}--{repository}.html` URL with casefolded owner and repository names. The [project manifest](../../data/software-project-pages-manifest.json) records those routes.
- **Internal query links:** canonical URLs never carry a query string, so every internal link that does (`search.html?q=`, `collections.html?add=`, `research-map.html?node=`, `art.html?q=`, `publications.html?domain=`) carries `rel="nofollow"`. Generators must not emit one followable parameter URL per item.
- **Homepage links:** link the homepage as the site root (`./`, `../`, or `/#section`), never `index.html`, so crawlers do not record `/index.html` as a duplicate. Shared navigation uses `site_nav.home_href()`.
- **Video dates:** VideoObject `uploadDate` carries an explicit time-zone offset (the cached YouTube day is published as `T00:00:00+00:00`).
- The crawl hygiene checks in [seo_invariants.py](../../code/src/seo_invariants.py) run inside `validate_repo.py`.

## Work URLs are a permanent contract

`works/{citation_key}.html` is a **permanent opaque identifier**, not a display string. The
`citation_key` (`Friedman{year}{TitleSlug}{num:03d}`) is also the BibTeX key in
`bibliography.bib`, so external academics may have cited it. This host has no server-side
redirects, so a changed key = a 404 (or a forever-maintained meta-refresh stub).

- **Never re-slug an existing work's key on a title/year edit.** The work's `num` is its
  immutable id; if you must fix a title, keep the URL stable.
- The authoritative `data/work-identifiers.json` reserves each numeric ID and
  permanent key independently of editable title/year fields. Ordinary export fails
  on missing, retired, duplicate, or orphan identities. The frozen-key regression
  independently checks the existing public contract; never rewrite its fixture to
  authorize URL churn.
- New works get a numeric ID above every active and retired reservation. The
  authorized Zenodo and paired-publication intake tools reserve the key once. For
  manual reviewed additions, run `uv run python3 code/orchestrators/export_bibliography.py
  --register-new-identifiers` before ordinary regeneration. Retire a removed record
  explicitly with a reason while keeping its ID and key reserved; never renumber.

## Known Entry Points

- Homepage: `https://danielarifriedman.com/`
- Bibliography: `https://danielarifriedman.com/publications.html`
- Works index: `https://danielarifriedman.com/works/`
- Browse works by their first publication year. [Publication years](https://danielarifriedman.com/works/years/)
- Domains: `https://danielarifriedman.com/domains.html`
- The domain page links to three distinct topical pages. [Art & Synergetics domain](https://danielarifriedman.com/domain-art-synergetics.html) · [Art](https://danielarifriedman.com/art.html) · [William Blake Pathway](https://danielarifriedman.com/blake-pathway.html) · [Synergetics](https://danielarifriedman.com/synergetics.html)
- Software: `https://danielarifriedman.com/software.html`
- Discovery: `https://danielarifriedman.com/discovery.html`
- Citation: `https://danielarifriedman.com/cite-verify.html`
- Evidence: `https://danielarifriedman.com/evidence.html`

## CSP Enforcement Limitation

The site ships its Content-Security-Policy as a `<meta http-equiv="Content-Security-Policy">`
tag because GitHub Pages cannot set custom HTTP response headers for this repository.
Per the CSP specification, a `<meta>`-delivered policy **must ignore** the
`frame-ancestors` directive (and `report-uri`/`sandbox`), so clickjacking protection via
`frame-ancestors 'none'` is **not enforceable on this host** — the meta CSP covers
resource-loading directives only. Shipping the directive in the meta tag would add a
console error on every page without protecting anything, so it is deliberately omitted
(see `code/src/site_nav.py` `META_INVALID_CSP_DIRECTIVES` and
[security-posture.md](../security/security-posture.md) for the history and the
header-capable-host remediation path).

## Metadata validation

The SEO gate parses actual head elements with the same head/template boundaries
as citation metadata. Attribute order, quoting, case, and escaped entities do
not affect identity. Comments, inert templates, script text, and later body
lookalikes and title/raw-text content cannot satisfy head requirements.
Non-head elements or body text close collection conservatively; this focused
parser is not a general HTML5 DOM repair implementation. Duplicate canonical elements and
head robots directives fail validation across public HTML families; canonical
URLs use the apex HTTPS origin without query strings or fragments. Verification
files and local dependency/build trees retain the normal scan exclusions.

The gate also requires non-empty meta descriptions within the 160-character
SERP budget on indexable public pages, valid inline JSON-LD objects or arrays,
and complete Twitter Card/Open Graph image-alt metadata across every indexable
public page family.

These checks protect the published contract; they do not establish search
indexing or ranking. [Google's JavaScript SEO guidance](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
describes the separate crawling, rendering, and indexing stages.

## Maintenance Checklist

- After adding a public page, update or regenerate `sitemap.xml`.
- Add `rel="canonical"` to the page head.
- Add `og:url` and, when useful, a section-specific `og:image`.
- Add the page to `llms.txt` if agents should discover it.
- Add local links from at least one human navigation surface.
- Do not list redirect-only stubs in `sitemap.xml`.
- After major SEO/sitemap changes, run `uv run python3 code/orchestrators/gsc_followup_preflight.py` then follow [gsc-followup.md](gsc-followup.md) in a signed-in browser.
