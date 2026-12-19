# SEO Audit & Implementation Report — Taha Amin Portfolio

**Site:** https://tahaamin.org/ (preferred, non-www)  
**Audited:** 19 December 2026  
**Repository:** `tahaamindev/TAHA` — static HTML/CSS/JS, GitHub Pages, custom domain  
**Scope:** Full codebase, live HTTP/DNS behaviour, metadata, structured data, favicons, sitemap, robots, content, performance and accessibility signals.

> No changes were pushed to GitHub and no Google account was accessed. All edits are in the local working tree. Nothing here guarantees a ranking or indexing outcome.

---

## 1. Verified identity facts used

Taken only from existing project files (`PLAN.txt`, `index.html`, `README.md`, `projects.js`):

- Name: **M Taha Amin**, publicly branded as **Taha Amin**
- Roles: student, web developer, AI explorer, visual creator; level: intermediate
- Location: Islamabad, Pakistan
- Education: United City School System (Grade 8, D-13 Islamabad); IMCB G-9/4 matriculation, FBISE, 975/1100; first-year ICS at KIPS College G-9, Islamabad (current); BS Software Engineering at FAST University is a **future goal**, not a completed qualification
- Web skills: HTML, CSS, JavaScript, responsive layouts, UI design, web animations, distinctive web design
- AI/creative: AI tools and agents, AI image creation, cinematic/realistic visual experiments; tools used include Claude, Copilot, ChatGPT, Qwen, Gemini, Manus
- Verified profiles: GitHub `tahaamindev`, LinkedIn `m-taha-amin`, Instagram `m.tahaamin`, TikTok `@tahaamin504`, Facebook `M-Taha-Amin/61593492703992`, WhatsApp `wa.me/923139427015`
- Real project previews: AIMZ, T-Attendie, JK Collection, Music, Toolify, WP Designer Lab, Tersynex Agency

No award, employment, client, testimonial, qualification or achievement was invented. No foreign identity or contact detail was introduced. A repository-wide search found **zero** references to any other person's identity.

---

## 2. Audit findings (before changes)

| # | Issue | Severity | Evidence |
|---|-------|----------|----------|
| 1 | Preferred domain conflict | High | `CNAME` contained `www.tahaamin.org`; canonical, OG, Twitter, robots and sitemap all used `www`. Live: `https://tahaamin.org/` → **301** → `https://www.tahaamin.org/`; `http://www…` → **301** → HTTPS www; `https://www…` → **200**. |
| 2 | Title not optimised or consistent | Medium | `TAHA AMIN \|WEB DESIGNER & DEVELOPER` (missing space, no "portfolio" term); Twitter title had the same spacing defect. |
| 3 | Generic, unfocused meta description | Medium | "Explore Taha Amin's portfolio, projects, web development work, and creative experiments." — no skills, location or distinct value. |
| 4 | No complete favicon set | Medium | Only `favicon.svg` existed; no PNG, ICO, Apple touch icon or web manifest. |
| 5 | Structured data could be more accurate | Medium | `jobTitle: "Developer"` too vague; `knowsAbout` included broad "Artificial Intelligence"; Facebook `sameAs` URL lacked the trailing slash used by visible links; no contact signal; all IDs on www. |
| 6 | Sitemap minimal and on wrong host | Low | Only `<loc>` with www URL; no `lastmod`, `changefreq` or `priority`. |
| 7 | robots.txt sitemap on wrong host | Low | `Sitemap: https://www.tahaamin.org/sitemap.xml`. |
| 8 | Mixed indexing signals on noindex page | Low | `hero.html` had `noindex, follow` **and** a canonical to the homepage; absolute internal links pointed to www. |
| 9 | JavaScript runtime error | Medium | `script.js` Escape handler referenced undefined `projectDialog`/`projectTrigger` (no such element exists), causing a `ReferenceError` when Escape was pressed with no lightbox open. |
| 10 | Incorrect intrinsic image dimensions | Low | All project images were rendered with hard-coded `1365×767` and gallery `2000×1125`, while actual files range from `704×466` to `1365×767` — avoidable layout-shift risk. |
| 11 | DNS/hosting needed verification before domain switch | Important | Verified before editing: apex has four GitHub Pages `A` records; `www` has a CNAME to `tahaamindev.github.io`; HTTPS is already enforced. This means changing the repo `CNAME` to the apex domain will make GitHub auto-redirect `www` → apex. |
| 12 | External link check | Info | All project previews and social URLs returned 200 via `curl -L`, except LinkedIn returned HTTP 999 (bot protection, not proof of a broken profile). Needs manual browser confirmation. |

### Things already correct and preserved
- Static, framework-free architecture; semantic sections; **one H1**; logical H2/H3 hierarchy; skip link; descriptive image alt text; `prefers-reduced-motion` support; keyboard-accessible menus/dialogs/lightbox; mobile navigation; responsive WebP hero with `srcset`, `sizes`, width/height and `fetchpriority="high"`; lazy-loaded below-fold images; no contact form; no fabricated content.
- `hero.html` and `testi.html` were already `noindex` — retained as non-indexable test/alternate artefacts and excluded from the sitemap.
- No CSS, JS or image path is blocked by `robots.txt` (`Allow: /`).

---

## 3. Changes implemented

### 3.1 Preferred domain and redirects
- `CNAME`: `www.tahaamin.org` → **`tahaamin.org`**.
- All canonical, Open Graph, Twitter, JSON-LD, robots and sitemap URLs now use **`https://tahaamin.org/`**.
- DNS was **not** changed — it already supports apex + www. After push, the expected chain is:
  - `http://tahaamin.org/*` → `301` → `https://tahaamin.org/*`
  - `http://www.tahaamin.org/*` → `301` → `https://tahaamin.org/*`
  - `https://www.tahaamin.org/*` → `301` → `https://tahaamin.org/*`
  - `https://tahaamin.org/` → `200`
- Existing GitHub Pages "Enforce HTTPS" remains applicable; re-confirm in Settings after deployment.

### 3.2 Metadata (`index.html`)
| Field | Before | After |
|-------|--------|-------|
| Title | `TAHA AMIN \|WEB DESIGNER & DEVELOPER` | `Taha Amin \| Web Developer Portfolio & AI Explorer` (49 chars) |
| Description | Generic "Explore…" | `Explore Taha Amin's personal portfolio of responsive websites, HTML, CSS and JavaScript projects, AI experiments and creative work from Islamabad.` (146 chars) |
| Canonical | `https://www.tahaamin.org/` | `https://tahaamin.org/` |
| OG/Twitter | www URLs, inconsistent title | Same optimised title/description, apex URLs, 1200×630 preview image, descriptive `og:image:alt` |
| Robots meta | `index, follow, max-*` | Unchanged (already correct) |

### 3.3 Structured data (`index.html`)
Single JSON-LD `@graph` on the apex domain:
- **Person** — `name: Taha Amin`, `alternateName: M Taha Amin`, `jobTitle: Web Developer`, factual description, Islamabad/PK address, verified `image`, `knowsAbout` limited to skills actually present on the site, five verified `sameAs` profiles, plus a `ContactPoint` using the existing public WhatsApp URL (no phone number invented).
- **WebSite** — apex `url`, name "Taha Amin Portfolio", English, publisher linked to Person.
- **ProfilePage** — apex `url`, optimised title/description, `isPartOf` WebSite, `about`/`mainEntity` Person.
- No `SearchAction`, awards, alumni claims, employment or fake statistics were added.

### 3.4 Favicons and app metadata
Generated from the existing `favicon.svg` MTA/silver-T design (no new logo invented):
- `favicon.svg` (unchanged master), `favicon.ico` (16/32/48), `favicon-48x48.png`, `favicon-96x96.png`, `apple-touch-icon.png` (180×180, opaque), `icon-192.png`, `icon-512.png`, `manifest.webmanifest`.
- `index.html` now links all of them; manifest uses `start_url: /`, `scope: /`, `display: standalone`, theme `#0b0b0c`, background `#080808`.
- Existing `images/social-preview.jpg` verified as a valid 1200×630 JPEG and retained.

### 3.5 Crawl files
- `robots.txt`: `Allow: /` retained; sitemap reference switched to apex.
- `sitemap.xml`: only `https://tahaamin.org/`, with `lastmod 2026-12-19`, `changefreq monthly`, `priority 1.0`. Test/noindex pages excluded.

### 3.6 Semantic HTML, links and JS
- `hero.html`: canonical removed (it is `noindex`), absolute links switched to apex, distinct non-duplicating title; design untouched.
- `testi.html`: left as a `noindex` test page, not in sitemap; design untouched.
- `script.js`: removed the undefined `projectDialog` Escape branch that threw a runtime error; project/gallery images now consume per-image intrinsic dimensions.
- `projects.js`: added `imageWidth`/`imageHeight` for every real asset (no URLs, descriptions or project facts changed).
- One H1, logical headings, descriptive alt text, nav/footer internal links and hash URLs were already in place and preserved. No breadcrumbs were added — they would be artificial on a single-page site.

### 3.7 Performance / accessibility (non-destructive)
- Kept hero WebP preload, responsive `srcset`, `fetchpriority`, lazy-loaded below-fold images, width/height attributes, reduced-motion handling, focus styles and skip link.
- Fixed intrinsic dimensions to reduce cumulative layout shift risk.
- No libraries, build step or design changes introduced. Large animated GIF previews were left unchanged to preserve the exact visual result; see manual follow-ups for an optional WebP upgrade.
- `db.js` (an unused `mysql2` helper) was left untouched; it is not loaded by the site and does not affect the static deployment.

### 3.8 Documentation
- `README.md` updated for the apex domain, new icon files, manifest, audit report and GitHub Pages domain steps.

---

## 4. Files modified / created

**Modified:** `CNAME`, `index.html`, `hero.html`, `robots.txt`, `sitemap.xml`, `projects.js`, `script.js`, `README.md`  
**Created:** `favicon.ico`, `favicon-48x48.png`, `favicon-96x96.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `manifest.webmanifest`, `SEO_AUDIT_REPORT.md`  
**Untouched:** `style.css`, `db.js`, `cv.pdf`, `hero..`/`PLAN.txt` content, all files in `images/`, `package.json`, `package-lock.json`, `testi.html`

---

## 5. Tests performed and results

All checks below were executed locally unless stated otherwise.

| Test | Result |
|------|--------|
| Live DNS: apex A records + `www` CNAME (`Resolve-DnsName`) | Pass — both point to GitHub Pages |
| Live HTTP headers for http/https × apex/www (`curl -I`) | Pass — documented pre-change chain above |
| Live asset status (`curl`): robots, sitemap, favicon.svg, cv.pdf, social preview, hero.html, testi.html, CSS, JS, project data | Pass — all 200 |
| External link status (`curl -L`): GitHub, Instagram, TikTok, Facebook, all 7 previews | Pass (200); LinkedIn returned 999 bot block |
| HTML parse: exactly one H1, one description, one canonical, one JSON-LD | Pass |
| Title/description lengths and brand presence | Pass — 49 / 146 chars |
| JSON-LD parse and graph assertions (types, apex IDs, name, 5 HTTPS `sameAs`, no foreign identity) | Pass |
| Sitemap XML parse: single canonical apex URL | Pass |
| robots.txt rules and sitemap URL | Pass — CSS/JS/images not blocked |
| Manifest parse, icon files and exact pixel sizes | Pass |
| PNG/ICO dimensions and validity (Pillow) | Pass — 48, 96, 180, 192, 512; ICO 16/32/48 |
| Social preview image validity | Pass — valid 1200×630 JPEG |
| All local `href`/`src`/`srcset` targets exist | Pass — 0 missing |
| Project/gallery intrinsic dimensions vs real files (Node + Pillow) | Pass — 8/8 |
| `node --check script.js` and `projects.js` | Pass — no syntax errors |
| Undefined `projectDialog` reference removed | Pass |
| Forbidden-identity scan across all site files | Pass — 0 matches |
| Local HTTP smoke test via `http.server` on 127.0.0.1:8765 for `/`, `/index.html`, `/robots.txt`, `/sitemap.xml`, `/favicon.ico`, `/favicon.svg`, PNG icons, manifest, CSS, JS, CV | Pass — all 200 with non-empty bodies |

Not performed (no authorised access/tooling): rendering in Googlebot, real-device Core Web Vitals, visual inspection of the social preview in social-platform debuggers, browser-based LinkedIn check, deployed-state verification after push.

---

## 6. Google Search Console — setup instructions (do yourself)

I have not accessed, verified or submitted anything to your Google account.

1. **Sign in** to [Google Search Console](https://search.google.com/search-console) with the Google account you want to own the site.
2. **Add a property.** Prefer the **Domain** property `tahaamin.org` — it covers all subdomains and both HTTP/HTTPS. You may also add a URL-prefix property `https://tahaamin.org/` for finer URL-level reports.
3. **Verify ownership.** For a Domain property, add the TXT record Google shows to your DNS zone (the same place the GitHub Pages A/CNAME records live) and click **Verify**. Alternatives: upload Google's HTML verification file to the repository root and push it, or add Google's exact meta tag to `<head>` (send me the tag and I can insert it), or use an existing Google Analytics/GTAG installation (none exists today). Do not paste any code here from an untrusted source.
4. **Submit the sitemap.** In the left menu open **Sitemaps**, enter `sitemap.xml` (or `https://tahaamin.org/sitemap.xml`) and click **Submit**. Expect status **Success** and 1 discovered URL. Re-submit after future content changes.
5. **Inspect the homepage.** Open **URL Inspection**, paste `https://tahaamin.org/`, wait for the result, then **Test live URL**. Review: indexability, mobile usability, page resources (CSS/JS/images load), and structured data detection (Person/WebSite/ProfilePage). Click **Request indexing** if the live test is clean.
6. **Check variants.** Inspect `https://www.tahaamin.org/` after deployment — it should be a 301 redirect to the apex URL, not an indexed duplicate.
7. **Monitor.** Review **Pages** (excluded/indexed), **Search results** (queries such as "Taha Amin", "Taha Amin portfolio", "Taha Amin developer"), **Core Web Vitals**, **Mobile usability**, and **Links** after a few weeks of real traffic.
8. **Keep verification artifacts.** If you use the HTML-file method, leave the verification file in the repository root; removing it can break future re-verification.

> Verification and sitemap submission are yours to perform. Neither I nor these files can make Google index or rank the site.

---

## 7. Remaining manual actions

1. **Commit and push** the working-tree changes. Nothing is live until GitHub Pages rebuilds.
2. In GitHub **Settings → Pages**, confirm **Custom domain = `tahaamin.org`** and **Enforce HTTPS** is enabled. Do not change DNS — current records already support both apex and `www`.
3. After deployment (allow up to 24 hours for DNS/GitHub propagation), re-run the redirect/status checks:
   ```powershell
   curl.exe -I https://tahaamin.org/
   curl.exe -I http://tahaamin.org/
   curl.exe -I https://www.tahaamin.org/
   curl.exe -I https://tahaamin.org/robots.txt
   curl.exe -I https://tahaamin.org/sitemap.xml
   curl.exe -I https://tahaamin.org/favicon.ico
   curl.exe -I https://tahaamin.org/manifest.webmanifest
   ```
   Expect one-hop 301s to `https://tahaamin.org/` and 200s for all assets. If the manifest is served with an unexpected MIME type, rename `manifest.webmanifest` to `manifest.json` and update the `<link rel="manifest">` href.
4. Complete Google Search Console verification and sitemap submission (section 6).
5. **Optional**, if you want it displayed anywhere: confirm the correct public phone number. `PLAN.txt` lists `+92 325 558 1504` as text but also specifies `https://wa.me/923139427015` as the public link. The site intentionally shows **no phone number** and keeps the existing `wa.me` link unchanged — no conflicting number was published.
6. Manually open the LinkedIn profile in a normal browser (automated requests returned HTTP 999).
7. Check social previews with the Facebook Sharing Debugger / LinkedIn Post Inspector / X Card Validator after deployment; re-scrape if an old cached preview appears. I could not visually inspect the image in this environment, only validate its format and dimensions.
8. Run [PageSpeed Insights](https://pagespeed.web.dev/) and Lighthouse on the deployed URL for lab and field Core Web Vitals. Optional future speed win: convert the three animated GIF previews (342–513 KB each) to animated WebP with a `<picture>` fallback; this was intentionally not done to avoid altering the existing visuals.
9. Decide whether to keep `hero.html` and `testi.html`. They are `noindex` and not in the sitemap; I preserved them. Deleting unused test pages would further reduce crawl surface.
10. Re-run the local validation script after any future content edits (or repeat the checks in section 5).

---

## 8. Guarantees and limits

- No ranking, indexing, rich-result or traffic outcome is guaranteed by this work.
- Structured data is accurate to the verified facts available in the repository; if any fact (location, education status, profiles) changes, update `index.html` and this report.
- The site remains a static, single-page portfolio: **one** important indexable page. Creating extra thin pages would risk duplicate content, so none were added.
- Breadcrumbs were deliberately omitted: with a one-page site and hash-based sections, they would add noise rather than useful navigation.
