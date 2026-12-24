# SEO Audit & Implementation Report — Taha Amin Portfolio

**Site:** https://www.tahaamin.org/ (preferred, www)
**Audited:** 19 December 2026  
**Revised:** 20 December 2026 — canonical host changed back to `www` at the user's request; the earlier interim apex-domain change was reverted.
**Repository:** `tahaamindev/TAHA` — static HTML/CSS/JS, GitHub Pages, custom domain  
**Scope:** Full codebase, live HTTP/DNS behaviour, metadata, structured data, favicons, sitemap, robots, content, performance and accessibility signals.

> No changes were pushed by this work and no Google account was accessed. All edits are in the local working tree. Nothing here guarantees a ranking or indexing outcome.

---

## 0. Update — 24 December 2026 (multi-page rebuild + SEO strengthening)

Sections 1–8 below document the original single-page audit and are kept intact for reference. The site has since been rebuilt as an 18-page static site (exact preserved navbar and hero, V2 multi-page layout). All existing Google and SEO signals were **retained**, not removed, and strengthened:

**Preserved from the original site**
- `google-site-verification` meta tag (`UUZlx-…`) on all 18 pages.
- `www.tahaamin.org` as the sole canonical host (`CNAME`, canonical, OG, Twitter, JSON-LD, `robots.txt`, `sitemap.xml`).
- `robots` + `googlebot` directives incl. `max-image-preview:large`, `max-snippet:-1`, `max-video-preview:-1` (`noindex,follow` on `404.html`).
- Full OG set (`og:type`, `site_name`, `title`, `description`, `url`, `image`, `image:secure_url`, `image:type`, `image:width`, `image:height`, `image:alt`, `locale`), full Twitter card set, favicons/manifest, hero WebP preload with `type="image/webp"`, `fetchpriority`, responsive `srcset`, intrinsic dimensions, skip link, reduced motion and accessible navigation.
- `Person`, `WebSite` and `ProfilePage` structured data with verified `sameAs`, WhatsApp `ContactPoint`, full `knowsAbout`, `@id` links and `inLanguage`.

**Added in the SEO strengthening pass**
- Every page now carries its own complete meta/OG/Twitter set, self-referencing canonical, `hreflang="en"` + `x-default`, per-page `og:image` (accurate dimensions and alt text), and a self-contained JSON-LD `@graph` with `Person`, `WebSite`, `WebPage`, `BreadcrumbList` (all `@id` references resolved), plus `ProfilePage` on the home page and `CreativeWork` (`@id`, `image`, `genre`, `keywords`, `creator`) on each of the 7 case studies.
- `ItemList` of all 7 case studies on `projects.html`.
- `sitemap.xml`: 18 indexable URLs (404 excluded) with `lastmod`, `changefreq`, `priority` and Google image-sitemap extensions (`xmlns:image`) for real page images; `robots.txt` unchanged with `Allow: /` and the www sitemap URL.
- Richer, ~100–150-character descriptions for `contact.html`, `privacy.html` and `resume.html`; one H1 per page; internal-link clusters via related case studies on each case-study page, breadcrumbs and footer navigation.
- Fixed a broken navbar monogram path (`../favicon.svg` → correct relative `favicon.svg`) so the logo image loads on every page.

**Verification:** `python tools/build.py`, `python tools/validate.py` (18 pages, 0 missing links/assets, balanced HTML), `node --check assets/site.js`, headless Chromium check (18/18 pages, 0 console/page/HTTP errors, 0 horizontal overflow), plus a metadata/JSON-LD/sitemap audit (18 canonicals, 17 sitemap URLs, 0 unresolved `@id`s, 0 mismatched OG/Twitter/hreflang values). `tools/build.py` remains the single source of truth for regenerating pages, metadata and the sitemap.

---

## 1. Verified identity facts used

Taken only from existing project files (`PLAN.txt`, `index.html`, `README.md`, `projects.js`):

- Name: **M Taha Amin**, publicly branded as **Taha Amin**
- Roles: student, web developer, AI explorer, visual creator; level: intermediate
- Location: Islamabad, Pakistan
- Education: United City School System (Grade 8, D-13 Islamabad); IMCB G-9/4 matriculation, FBISE, 975/1100; first-year ICS at KIPS College G-9, Islamabad (current); BS Software Engineering at FAST University is a **future goal**, not a completed qualification
- Web skills: HTML, CSS, JavaScript, responsive layouts, UI design, web animations, distinctive web design
- AI/creative: AI tools and agents, AI image creation, cinematic/realistic visual experiments; tools used include Claude, Copilot, ChatGPT, Qwen, Gemini, Manus
- Verified profiles: GitHub `tahaamindev`, LinkedIn `m-taha-amin`, Instagram `m.tahaamin`, TikTok `@tahaamin504`, Facebook `M-Taha-Amin/61593492703992`, WhatsApp `wa.me/923255581504`
- Real project previews: AIMZ, T-Attendie, JK Collection, Music, Toolify, WP Designer Lab, Tersynex Agency

No award, employment, client, testimonial, qualification or achievement was invented. No foreign identity or contact detail was introduced. A repository-wide search found **zero** references to any other person's identity.

---

## 2. Audit findings and resolution

| # | Issue | Severity | Resolution |
|---|-------|----------|------------|
| 1 | Domain direction needed a final decision | High | Original files used `www`; an interim change switched everything to the apex domain. On 20 December 2026 the user requested `www` as the final canonical host. `CNAME`, canonical, OG, Twitter, JSON-LD, robots and sitemap now all use `https://www.tahaamin.org/`. |
| 2 | Title not optimised or consistent | Medium | `TAHA AMIN \|WEB DESIGNER & DEVELOPER` (missing space, no “portfolio” term) replaced with `Taha Amin \| Web Developer Portfolio & AI Explorer`. |
| 3 | Generic meta description | Medium | Replaced with a 146-character description naming responsive websites, HTML/CSS/JavaScript projects, AI experiments and Islamabad. |
| 4 | Incomplete favicon set | Medium | Added ICO, 48px/96px PNGs, 180px Apple touch icon, 192/512 app icons and a web manifest, all derived from the existing SVG. |
| 5 | Structured data could be more accurate | Medium | `jobTitle` changed to `Web Developer`; vague `knowsAbout` narrowed to verified skills; Facebook URL normalised with trailing slash; a verified WhatsApp `ContactPoint` was added; all IDs now use the www host. |
| 6 | Sitemap minimal | Low | Still one URL, now on the www host, with `lastmod`, `changefreq` and `priority`. |
| 7 | robots.txt sitemap host needed to match final domain | Low | Now `Sitemap: https://www.tahaamin.org/sitemap.xml`. |
| 8 | Mixed indexing signals on `hero.html` | Low | `noindex, follow` retained; conflicting canonical removed; absolute links point to the www host. |
| 9 | JavaScript runtime error | Medium | Removed undefined `projectDialog`/`projectTrigger` Escape branch that threw a `ReferenceError`. |
| 10 | Incorrect intrinsic image dimensions | Low | Every project/gallery image now carries its real width/height. |
| 11 | DNS/hosting verification | Important | Verified twice: apex has four GitHub Pages `A` records; `www` has a CNAME to `tahaamindev.github.io`; HTTPS is enforced. With `www` in `CNAME`, GitHub serves www and redirects apex/HTTP to it. |
| 12 | External link check | Info | All project previews and social URLs returned 200 via `curl -L`, except LinkedIn returned HTTP 999 (bot protection, not proof of a broken profile). Needs manual browser confirmation. |

### Already correct and preserved

Static framework-free architecture; one H1; logical heading sequence; skip link; descriptive image alt text; reduced-motion support; focus-visible styles; keyboard-accessible menu, modal and lightbox; mobile navigation; responsive WebP hero with `srcset`, `sizes`, width/height and `fetchpriority`; lazy-loaded below-fold images; no contact form; no fabricated content. `hero.html` and `testi.html` remain `noindex` and are excluded from the sitemap. `robots.txt` blocks no CSS, JS or image paths.

---

## 3. Changes implemented

### 3.1 Preferred domain

- `CNAME`: `www.tahaamin.org` (final value, restored after the interim apex change).
- Canonical, Open Graph, Twitter, JSON-LD, robots and sitemap URLs: all use `https://www.tahaamin.org/`.
- Verified live behaviour already matches this direction:
  - HTTP/HTTPS apex → `301` → `https://www.tahaamin.org/`
  - HTTP www → `301` → `https://www.tahaamin.org/`
  - `https://www.tahaamin.org/` → `200`
- DNS was not changed.

### 3.2 Metadata (`index.html`)

| Field | Final value |
|-------|-------------|
| Title | `Taha Amin \| Web Developer Portfolio & AI Explorer` (49 chars) |
| Description | `Explore Taha Amin's personal portfolio of responsive websites, HTML, CSS and JavaScript projects, AI experiments and creative work from Islamabad.` (146 chars) |
| Canonical | `https://www.tahaamin.org/` |
| OG/Twitter | Matching title/description, www URLs, 1200×630 preview image, descriptive image alt text |
| Robots meta | `index, follow, max-*` — unchanged, already correct |

### 3.3 Structured data (`index.html`)

Single JSON-LD `@graph` on the www host:

- **Person** — `name: Taha Amin`, `alternateName: M Taha Amin`, `jobTitle: Web Developer`, factual description, Islamabad/PK address, verified `image`, verified `knowsAbout`, five verified HTTPS `sameAs` profiles, plus a `ContactPoint` using the existing public WhatsApp URL.
- **WebSite** — www `url`, name “Taha Amin Portfolio”, English, publisher linked to Person.
- **ProfilePage** — www `url`, optimised title/description, `isPartOf` WebSite, `about`/`mainEntity` Person.
- No `SearchAction`, awards, alumni claims, employment or fake statistics were added.

### 3.4 Favicons and app metadata

Generated from the existing `favicon.svg` MTA/silver-T design:

`favicon.ico` (16/32/48), `favicon-48x48.png`, `favicon-96x96.png`, `apple-touch-icon.png` (180×180, opaque), `icon-192.png`, `icon-512.png`, `manifest.webmanifest`. `index.html` links all of them. The existing `images/social-preview.jpg` is a valid 1200×630 JPEG and was retained.

### 3.5 Crawl files

- `robots.txt`: `Allow: /`; sitemap reference on the www host.
- `sitemap.xml`: only `https://www.tahaamin.org/`, with `lastmod 2026-12-19`, `changefreq monthly`, `priority 1.0`. Test/noindex pages excluded.

### 3.6 Semantic HTML, links and JS

- `hero.html`: canonical removed (it is `noindex`), absolute links switched to www, distinct title; design untouched.
- `testi.html`: untouched `noindex` test page; not in sitemap.
- `script.js`: removed the undefined `projectDialog` Escape branch; project/gallery images consume per-image intrinsic dimensions.
- `projects.js`: added `imageWidth`/`imageHeight` for every real asset; no URL or project fact changed.
- No breadcrumbs were added: they would be artificial on a one-page site.

### 3.7 Performance / accessibility

Kept the hero WebP preload, responsive `srcset`, `fetchpriority`, lazy images, width/height attributes, reduced-motion rules, focus styles and skip link. Fixed intrinsic dimensions to reduce layout-shift risk. No libraries, build step or design changes introduced. Large GIF previews were left unchanged to preserve visuals. `db.js` (unused `mysql2` helper) is not referenced by the site.

### 3.8 Documentation

`README.md` and this report were updated for the final www domain, icon files, manifest and GitHub Pages steps.

---

## 4. Files modified / created

**Modified:** `CNAME`, `index.html`, `hero.html`, `robots.txt`, `sitemap.xml`, `projects.js`, `script.js`, `README.md`, `SEO_AUDIT_REPORT.md`
**Created:** `favicon.ico`, `favicon-48x48.png`, `favicon-96x96.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `manifest.webmanifest`
**Untouched:** `style.css`, `db.js`, `cv.pdf`, `PLAN.txt`, all files in `images/`, `package.json`, `package-lock.json`, `testi.html`

---

## 5. Tests performed and results

| Test | Result |
|------|--------|
| Live DNS: apex A records + `www` CNAME (`Resolve-DnsName`) | Pass — both point to GitHub Pages |
| Live HTTP headers for apex/www and HTTP/HTTPS (`curl -I`) | Pass — apex and HTTP redirect to HTTPS www; HTTPS www returns 200 |
| Live asset status (`curl`): robots, sitemap, favicon.svg, cv.pdf, social preview, hero.html, testi.html, CSS, JS, project data | Pass — all 200 |
| External link status (`curl -L`): GitHub, Instagram, TikTok, Facebook, all 7 previews | Pass (200); LinkedIn returned 999 bot block |
| Full repository scan for the non-www `https` URL | Pass — zero matches after the final change |
| HTML parse: one title, one description, one canonical, one JSON-LD, no duplicate IDs | Pass |
| Title/description lengths and brand presence | Pass — 49 / 146 chars |
| JSON-LD parse and graph assertions | Pass — types, www IDs, name, 5 HTTPS `sameAs`, no foreign identity |
| JSON-LD domain/range validation against current Schema.org vocabulary | Pass — all properties valid, all `@id` references resolve |
| Sitemap XML parse: single canonical www URL | Pass |
| robots.txt rules and sitemap URL | Pass — CSS/JS/images not blocked |
| Manifest parse, icon files and exact pixel sizes | Pass |
| PNG/ICO dimensions and validity (Pillow) | Pass — 48, 96, 180, 192, 512; ICO 16/32/48 |
| Social preview image validity | Pass — valid 1200×630 JPEG |
| All local `href`/`src`/`srcset` targets exist | Pass — 0 missing |
| Project/gallery intrinsic dimensions vs real files | Pass — 8/8 |
| `node --check script.js` and `projects.js` | Pass — no syntax errors |
| Escape-key simulated-DOM harness | Pass — original bug reproduced; fixed script preserves menu, lightbox and PDF modal behaviour |
| Forbidden-identity scan across all site files | Pass — 0 matches |
| Local HTTP smoke test with `python -m http.server` | Pass — all key URLs returned 200 |

Not performed: Googlebot rendering, real-device Core Web Vitals, visual inspection of the social preview in platform debuggers, browser-based LinkedIn check, and verification of any post-push GitHub Pages rebuild.

---

## 6. Google Search Console — setup instructions

I have not accessed, verified or submitted anything to your Google account.

1. Sign in to [Google Search Console](https://search.google.com/search-console).
2. Add a **Domain** property for `tahaamin.org` (covers all subdomains and both protocols). You may also add a URL-prefix property for `https://www.tahaamin.org/`.
3. Verify ownership with the DNS TXT record Google shows, an HTML verification file in the repository root, or an exact meta tag if you provide it.
4. Submit `sitemap.xml` (or `https://www.tahaamin.org/sitemap.xml`). Expect **Success** and 1 discovered URL.
5. Use **URL Inspection** on `https://www.tahaamin.org/`, then **Test live URL** and **Request indexing** if clean.
6. Inspect the apex domain too; it should be a `301` redirect to the www URL, not an indexed duplicate.
7. Monitor **Pages**, **Search results**, **Core Web Vitals**, **Mobile usability** and **Links** after real traffic accumulates.
8. Keep any verification file in the repository root.

Verification and sitemap submission are yours to perform. Neither I nor these files can make Google index or rank the site.

---

## 7. Remaining manual actions

1. Commit and push the working-tree changes. Nothing is live until GitHub Pages rebuilds.
2. In GitHub **Settings → Pages**, confirm **Custom domain = `www.tahaamin.org`** and **Enforce HTTPS** is enabled. Do not change DNS.
3. After deployment, confirm:
   ```powershell
   curl.exe -I https://www.tahaamin.org/
   curl.exe -I http://tahaamin.org/
   curl.exe -I https://www.tahaamin.org/robots.txt
   curl.exe -I https://www.tahaamin.org/sitemap.xml
   curl.exe -I https://www.tahaamin.org/favicon.ico
   curl.exe -I https://www.tahaamin.org/manifest.webmanifest
   ```
   Expect 200s for all assets and a 301 from the apex/HTTP variants to the HTTPS www URL. If the manifest MIME type is unexpected, rename `manifest.webmanifest` to `manifest.json` and update the `<link rel="manifest">` href.
4. Complete Google Search Console verification and sitemap submission.
5. The site displays no phone number. `PLAN.txt` lists a different phone-number text than the public `wa.me` link; no conflicting number was published.
6. Manually open the LinkedIn profile in a normal browser (automated requests returned HTTP 999).
7. Check social previews with Facebook Sharing Debugger / LinkedIn Post Inspector / X Card Validator after deployment.
8. Run PageSpeed Insights and Lighthouse on the deployed URL. Optional future win: convert the three animated GIF previews to animated WebP with a `<picture>` fallback.
9. Decide whether to keep `hero.html` and `testi.html`; they are `noindex` and not in the sitemap.

---

## 8. Guarantees and limits

- No ranking, indexing, rich-result or traffic outcome is guaranteed.
- Structured data reflects verified facts in the repository; update it if any fact changes.
- The site remains a static, single-page portfolio with one important indexable page.
- Breadcrumbs were deliberately omitted on the single-page site.
