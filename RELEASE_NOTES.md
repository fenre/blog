# Release notes

All notable changes to this project are documented here. Versions follow the site version in `package.json`.

## 1.8.3 — 2026-12-21

### Changed

- **Myke overganger på fargebåndene.** Båndene bak prosjektene og oppskriftene tones inn og ut med en gradient i stedet for harde kanter (`.section--band::before`).

Build: `npm run build` (unchanged).

## 1.8.2 — 2026-12-21

### Changed

- **Fargede bånd og harde fargekanter.** Prosjektene ligger på et lysegrønt bånd og oppskriftene på et ferskenfarget, over hele bredden; overskriften har båndets farge. Prosjekt- og oppskriftskortene har mørk kant og en hard skygge i kortets farge (prosjektets egen farge; oppskriftene grønn, oransje og fiolett etter tur). Den uskarpe gløden bak heroen er fjernet. Ny klasse `section--band` i `home.njk`.

Build: `npm run build` (unchanged).

## 1.8.1 — 2026-12-21

### Changed

- **Språkvelgeren viser bare flagget.** Teksten («English» / «Norsk») er skjult visuelt, men står fortsatt for skjermlesere, og `title` viser den ved hover.

Build: `npm run build` (unchanged).

## 1.8.0 — 2026-12-21

### Added

- **Knapp for lyst og mørkt tema** i toppen, ved siden av språkvelgeren. Valget huskes i `localStorage` (`theme`); uten valg følger siden systemets innstilling. Et lite skript i `<head>` setter `data-theme` på `<html>` før siden tegnes, så den ikke blinker. Uten JavaScript er knappen skjult og systemets innstilling gjelder.

### Fixed

- **Vannrett rullefelt** på brede skjermer: gløden bak toppen stakk ut til høyre. `overflow-x: clip` på `body`.
- **Toppen på mobil** holder seg på én linje; under 380 px vises bare flagget i språkvelgeren.

Build: `npm run build` (unchanged).

## 1.7.1 — 2026-12-21

### Changed

- **Fargene tilbake.** Utseendet fra 1.6.0 er gjeninnført: fargeglød bak toppen, stort navn, lenkene som knapper, én farge per prosjektkort (overskrift, ikon og hovedknapp), skygger og løft ved hover, også på oppskriftskortene. Den nøkterne teksten fra 1.6.1 beholdes: ingen «Hei, jeg er», ingen undertekster under seksjonene, kort intro. Bildene fra 1.7.0 er tilpasset kortets marg.
- **Grønn som hovedfarge.** Lenker, fokus og glød bak toppen er grønne; katalogkortet er grønt, skills-kortet fiolett.
- **Strammere tekst.** Kortere og mer presis intro og prosjektbeskrivelser på begge språk.

Build: `npm run build` (unchanged).

## 1.7.0 — 2026-12-20

### Added

- **Bilde på hvert prosjektkort.** Skjermbilde av katalogens dashbord, startskjermen til Vault Heist, og en enkel illustrasjon av mappestrukturen i skills-repoet. WebP, 800×500, i `content/assets/projects/`. Feltet `image` i `projects.json`, med alt-tekst på begge språk (`imageAlt`). Kort uten bilde viser ikonet som før.

Build: `npm run build` (unchanged).

## 1.6.1 — 2026-12-20

### Changed

- **Roligere forside.** Mindre navn og ingen «Hei, jeg er», ingen fargeglød bak toppen, kortere og mer nøktern intro. Lenkene til LinkedIn, GitHub, X og RSS er vanlige tekstlenker. Prosjektkortene er nøytrale (grå ikon, ingen farger på knappene, ingen løft ved hover), med kortere beskrivelser. Seksjonene har ingen undertekster. Oppskriftskortene løfter eller zoomer ikke lenger.

Build: `npm run build` (unchanged).

## 1.6.0 — 2026-12-20

### Changed

- **Ny forside og nytt design.** Forsiden presenterer Fredrik (navn, kort intro, lenker til LinkedIn, GitHub, X og RSS) og har tre seksjoner: **Prosjekter** (kort for Splunk Use Case Library, Nakatomi Plaza: Vault Heist og Agent Skills, med lenker til side, spill og kildekode), **Blogg** (innlegg som ikke er oppskrifter; viser en melding når det ikke finnes noen) og **Oppskrifter** (rutenett med bilder). Moderne stil med Inter og Source Serif 4, lys og mørk modus etter systemvalg, klebrig toppmeny med ankerlenker og ny bunntekst med merknad om varemerker.
- **Språkvelgeren** viser flagget til språket du bytter til (Storbritannia på norske sider, Norge på engelske), sammen med navnet på språket. Inline SVG, så de ser like ut overalt (emoji-flagg vises ikke på Windows).
- **JSON-LD** på forsiden oppgir utgiveren som `Person` med `sameAs` til LinkedIn, GitHub og X. Ny meta-beskrivelse på begge språk.

### Added

- `content/_data/projects.json`, `content/_includes/partials/icons.njk`, filtrene `recipesOnly`, `articlesOnly`, `isRecipe` og `recipeTags` i `eleventy.config.js`.

Build: `npm run build` (unchanged).

## 1.5.2 — 2026-12-05

### Added

- **Favicon** — `content/favicon.ico` (16×16), det samme ikonet som fsudmann.com hadde på Blogger, hentet tilbake fra Wayback Machine (arkivert 21.3.2025). Kopieres til `/favicon.ico` og lenkes fra `base.njk`.

Build: `npm run build` (unchanged).

## 1.5.1 — 2026-07-14

### Changed

- **`.github/workflows/site.yml`** — consolidated Dependabot updates: `actions/checkout@v6`, `actions/setup-node@v6`, `actions/upload-artifact@v7`, `actions/download-artifact@v8`, `actions/upload-pages-artifact@v5`, `actions/deploy-pages@v5`.
- **`@11ty/eleventy`** — 3.1.5 → 3.1.6 (Node 26 deprecation fix, dependency audit fixes).

Build: `npm run build` (unchanged).

## 1.5.0 — 2026-03-21

### Summary

**Blogger-style look:** gray page background, white cards, classic orange links, Merriweather + Roboto, feed snippets with thumbnails and “Read more”, and a white panel for single posts.

### Added

- **`excerpt` filter** (`eleventy.config.js`) — plain-text snippets for home cards.
- **i18n** — `readMore`, `skipToMain` (Norwegian + English).

### Changed

- **`content/assets/css/main.css`** — full theme: `.theme-blogger`, header bar, `.post-card` / `.post-card--with-thumb`, `.blogger-post`, typography and link colors aligned with classic Blogger (e.g. `#ff6600`).
- **`content/_includes/layouts/base.njk`** — `theme-blogger` body class, Google Fonts (Merriweather, Roboto), skip link using `skipToMain`, header inner wrapper.
- **`content/_includes/layouts/home.njk`** — card layout with optional image, date, snippet, read-more link.
- **`content/_includes/layouts/post.njk`** — `blogger-post` class on the article.

Build: `npm run build` (unchanged).

## 1.4.1 — 2026-03-21

### Added

- **Cursor Agent skill** — [`.cursor/skills/eleventy-github-pages-blog/SKILL.md`](.cursor/skills/eleventy-github-pages-blog/SKILL.md) with [reference.md](.cursor/skills/eleventy-github-pages-blog/reference.md): Eleventy, GitHub Pages, Actions, bilingual content rules, and links to official docs.

### Changed

- **`AGENTS.md`** — points agents at the new skill for Eleventy/Pages work.

## 1.4.0 — 2026-03-21

### Summary

Bilingual site: **Norwegian (default)** and **English**, with a header language control, `hreflang`, and separate RSS feeds.

### Added

- **`content/_data/i18n.json`** — UI strings for Norwegian and English (nav, footer, language switch).
- **`content/en/index.md`** — English home at `/en/`; **`content/en/feed.xml.njk`** — English RSS.
- **`index.en.md`** next to each post — English URLs under `/en/posts/<slug>/`; Norwegian remains at `/posts/<slug>/`.
- **`localeDate`** filter — `nb-NO` / `en-GB` formatting.
- **`collections.postsSortedNo`** / **`postsSortedEn`** — post lists per language.

### Changed

- **`metadata.base.json`** — default `language` / `locale` Norwegian (`nb`); **`descriptionEn`** for English meta where needed.
- **`content/posts/posts.11tydata.js`** — locale-aware permalinks, alternate URLs, `hreflang` helpers, JSON-LD `inLanguage`.
- **`content/_includes/layouts/base.njk`**, **`home.njk`**, **`post.njk`** — language toggle, localized chrome, `html lang="nb"` / `en`.
- **`content/feed.xml.njk`**, **`content/sitemap.xml.njk`**, **`content/llms.txt.njk`** — Norwegian + English entries.
- All **post bodies** — Norwegian in `index.md`, English in `index.en.md` (translated or paired from the former export).

## 1.3.1 — 2026-03-21

### Fixed

- **`.github/workflows/site.yml`** — deploy and artifact upload now run on **`workflow_dispatch`** for `main` as well as on `push`, so “Run workflow” in the Actions tab actually publishes to Pages (previously only the build job ran).

## 1.3.0 — 2026-03-21

### Summary

Maximum hands-off operation: one CI/Pages workflow, Dependabot for npm and Actions, docs for auto-merge.

### Added

- **`.github/dependabot.yml`** — weekly update PRs for **npm** and **GitHub Actions**.
- **`workflow_dispatch`** on the Site workflow — manual “Run workflow” from the Actions tab.

### Changed

- **`.github/workflows/site.yml`** — replaces separate CI + deploy files: every **push** and **pull request** runs `npm ci` and two builds (default + Pages env); **deploy to GitHub Pages** only on **push to `main`**, using a generic artifact between jobs so fork PRs only need `contents: read`. Deploy job keeps `concurrency: pages` with `cancel-in-progress: false`.
- **`README.md`**, **`docs/DEVELOPMENT.md`**, **`docs/GITHUB_PAGES.md`** — document automation, Dependabot, and optional auto-merge.

## 1.2.2 — 2026-03-21

### Summary

GitHub Pages deployment via Actions: correct subpath URLs for project sites, plus documentation.

### Added

- **`.github/workflows/deploy-github-pages.yml`** — on push to `main`, runs `npm ci` / `npm run build` and deploys `_site/` with `SITE_URL` and `PATH_PREFIX` set for `https://<user>.github.io/<repo>/`.
- **`docs/GITHUB_PAGES.md`** — step-by-step Pages setup, env vars, and troubleshooting.

### Changed

- **`content/_data/metadata.json`** → **`metadata.base.json`** + **`metadata.js`** — `siteUrl` can be overridden with env `SITE_URL` (CI); defaults unchanged for local builds.
- **`eleventy.config.js`** — `pathPrefix` from env `PATH_PREFIX`; **`fullSiteUrl`** filter for canonical/RSS/sitemap when the site lives under a subpath.
- **Layouts and templates** — `url` filter on internal links and `/assets/…`; feeds and sitemap use `fullSiteUrl`.
- **`content/posts/posts.11tydata.js`** — JSON-LD and OG image URLs use the same root joining rules as templates.
- **`README.md`**, **`docs/DEVELOPMENT.md`**, **`content/llms.txt.njk`** — point to metadata files and GitHub Pages doc.

## 1.2.1 — 2026-03-21

### Summary

Repository hygiene for GitHub: ignore build output and dependencies so pushes stay small and reproducible.

### Added

- **`.gitignore`** — excludes `node_modules/`, `_site/`, Python venv/cache (export script), and common local/OS files.

### Changed

- **`docs/DEVELOPMENT.md`** — repository layout table documents `.gitignore`.

## 1.2.0 — 2026-03-21

### Summary

Improved machine-readable and AI-facing discovery: structured data, feeds, sitemap, and `llms.txt`.

### Added

- **`content/_data/metadata.json`** — canonical `siteUrl`, site title, description, author, locale (edit when deploying to a new host).
- **`/feed.xml`** — RSS 2.0 with full post HTML in `content:encoded`.
- **`/sitemap.xml`** — URLs for home, feed, `llms.txt`, and all posts with `lastmod`.
- **`/robots.txt`** — allows crawling and points to the sitemap (generated from `metadata.siteUrl`).
- **`/llms.txt`** — short site summary and links to RSS, sitemap, and index (generated).
- **Head metadata** on all pages: canonical URL, `meta description`, Open Graph, Twitter cards, `article:published_time` on posts.
- **JSON-LD**: `WebSite` on the home page; `BlogPosting` on posts (headline, dates, author, publisher, image, keywords from categories).
- **Microformats** (h-feed / h-entry) on the home list and posts for parsers that use them.
- **Eleventy filters**: `stripTrailingSlash`, `hasTag`, `isoDate`, `jsonLdSafe`, `xmlEscape`, `rssDate`.

### Changed

- **Layouts** (`base.njk`, `post.njk`, `home.njk`) — richer `<head>`, semantic/main landmark, nav links to RSS and `llms.txt`.
- **`content/posts/posts.11tydata.js`** — computed `metaDescription`, OG image path, `blogPostingJsonLd`.
- **`content/index.md`** — home `description` for meta tags.

## 1.1.0 — 2026-03-21

### Summary

Enforced automated release hygiene: agents must bump version and update notes; added project rules and agent checklist.

### Added

- **[AGENTS.md](AGENTS.md)** — release checklist (semver, `RELEASE_NOTES.md`, `docs/DEVELOPMENT.md` when setup changes).
- **[.cursor/rules/release-and-documentation.mdc](.cursor/rules/release-and-documentation.mdc)** — always-on Cursor rule for the same behaviour.

### Changed

- **[docs/DEVELOPMENT.md](docs/DEVELOPMENT.md)** — “Release process” section points to `AGENTS.md`.
- **[README.md](README.md)** — links `AGENTS.md`.

## 1.0.0 — 2026-03-21

### Summary

Initial documented release: static site generated with **Eleventy 3**, content sourced from a **Blogger** export (`www.fsudmann.com`) via a Python feed-based importer.

### Added

- **Eleventy** (`eleventy.config.js`): build to `_site/`, Nunjucks layouts under `content/_includes/layouts/`, home page listing posts (`postsSorted`), date filters (`readableDate`, `htmlDateString`), passthrough for post images and `content/assets/`.
- **Content model:** `content/posts/<slug>/index.md` plus `images/` per post; front matter with title, date, source URL, categories.
- **Styling:** `content/assets/css/main.css` (readable defaults, light/dark aware).
- **Blogger export script:** `scripts/export_blogger_fsudmann.py` + `requirements.txt` (requests, beautifulsoup4, html2text).
- **Documentation:** `README.md`, `docs/DEVELOPMENT.md`, `RELEASE_NOTES.md`.
- **Git ignores:** `.venv/`, `node_modules/`, `_site/`.

### Dependencies (high level)

- **Node:** `@11ty/eleventy` ^3.1.x (see `package.json` / lockfile for exact resolution).
- **Python (export only):** see `requirements.txt`.

### How to build this release

```bash
npm ci
npm run build
```

Optional: refresh posts from Blogger (see `docs/DEVELOPMENT.md`).
