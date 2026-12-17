# TAHA AMIN | DEVELOPER

A responsive, static portfolio for Taha Amin, a developer and visual creator in Islamabad. Built with semantic HTML, CSS and vanilla JavaScript and published at <https://www.tahaamin.org/>.

## Preview locally

Open `index.html` in a browser, or serve the folder with any static file server. For example, with Python installed:

```powershell
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Design and scrolling

The homepage keeps the hero in near-black, then alternates matte-silver and charcoal sections. Section headings scroll normally with their content. Subtle, one-time scroll reveals use `IntersectionObserver`, and the floating glass navigation remains readable over both light and dark sections. Motion respects the operating system's reduced-motion preference.

## Project structure

```text
index.html          Homepage, structured data and page metadata
style.css           Design system, responsive layouts and motion
script.js           Navigation, project dialogs, gallery lightbox and interactions
projects.js         Project and gallery content
favicon.svg         TA monogram favicon
apple-touch-icon.png Apple home-screen icon
robots.txt          Crawler access rules and sitemap reference
sitemap.xml         Canonical indexable URL list
images/             Portrait variants, social preview and project images
```

## Update the portfolio

### Add or edit a project

Edit the `window.portfolioProjects` array in `projects.js`. Each entry has a name, category, factual description, preview image path and alt text, technologies, and source repository URL. Add a `preview` property only after confirming a working demo; the live-preview button stays hidden without it. Place any new project screenshots in `images/` and use relative paths.

### Update creative work

Edit `window.portfolioGallery` in `projects.js` to add an image path, category, meaningful alt text and a factual caption. Add the image to `images/`. The image viewer supports keyboard arrows when more than one item is present.

### Replace the portrait or add creative assets

The hero uses responsive WebP files generated from `images/main3.png`: update `images/main3-560.webp` and `images/main3-1122.webp` together if replacing the portrait. The 1200 × 630 `images/social-preview.jpg` is a separate Open Graph and X sharing graphic. The current gallery has one supplied interface study; no sketch or science-project images were included. Add those assets before describing or displaying them.

### Add a CV

The current CV is `cv.pdf`, linked from the hero. Replace it with an up-to-date document at that path when needed. Do not add placeholder qualifications.

### Social links and SEO

Social links are in the contact section of `index.html`. Update them there if needed. The preferred title and matching Open Graph/X title are `TAHA AMIN | DEVELOPER`; the description and canonical URL are also in the homepage `<head>`. Keep the social image at 1200 × 630 and update `sitemap.xml` only when canonical indexable pages are added. `hero.html` is a noindex alternate hero; `testi.html` is a noindex test page.

## GitHub Pages deployment

1. Choose an existing repository or create a new repository on GitHub.
2. Upload or push the website files, preserving the `images/` folder structure.
3. Open the repository’s **Settings**.
4. Select **Pages** in the sidebar.
5. Under **Build and deployment**, choose **Deploy from a branch**.
6. Select the branch containing the site (commonly `main`) and the `/ (root)` folder, then save.
7. Wait for GitHub Pages to finish publishing. Use the URL shown in **Settings > Pages** to confirm the published site.
8. The published portfolio URL is <https://www.tahaamin.org/>; the canonical and social-sharing URLs in `index.html` use this address.

For a project repository, the Pages URL is usually `https://<username>.github.io/<repository>/`. For a user site repository named `<username>.github.io`, the URL is usually `https://<username>.github.io/`. The custom-domain hostname for this portfolio is configured in `CNAME` as `www.tahaamin.org`.

## Verified project references and limitations

The project cards feature T-Attendie, AIMZ, JK Collection, Music, Toolify and Tersynex Agency. Each project has a source repository and a live preview linked in its detail dialog. AIMZ, T-Attendie and JK Collection use GIF previews; Music, Toolify and Tersynex Agency use screenshots. Tersynex Agency is an early-stage independent project started in September 2026.

The supplied portrait is `images/main3.png`; the homepage uses its optimized responsive WebP variants. The supplied project previews are the three GIFs plus `images/music.jpg` and `images/Tersynex.jpg`. The creative section presents Tersynex Agency. No sketch images or science-project photos were present. Travel is presented only as an interest; no destinations or trips are claimed.

