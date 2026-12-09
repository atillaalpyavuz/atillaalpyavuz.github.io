# Atilla Alp Yavuz — research & project portfolio

A responsive static portfolio with a main page and four experience detail pages. Plain HTML, CSS, and a little JavaScript; no frontend dependencies, package installation, or runtime backend. The generated HTML includes all content and works with JavaScript disabled.

## Run locally

With Python 3.10 or newer installed, open a terminal in this folder:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open **http://localhost:8000**. Stop the server with **Ctrl+C**. You can also open `index.html` directly in a browser.

## Edit content

1. Edit `content.json`. It contains the introduction, portrait, profile links, projects, publication, experience details and figure captions, and education.
2. Run `python scripts/build.py` to regenerate `index.html`, `alr.html`, `cvhci.html`, `meteksan.html`, and `ave-bilisim.html`.
3. Refresh your browser.

The JSON is the source of truth; changes made directly to generated HTML files are overwritten by the build. Layout lives in `src/template.html` (main page) and `src/experience.html` (experience pages), styles in `assets/styles.css`, and navigation behavior in `assets/main.js`. The build uses only the Python standard library.

### CV PDF

Replace **`assets/CV_Atilla_Alp_Yavuz.pdf`** with your updated PDF, keeping the same filename. The provided CV is already copied there. If you change its name, update the `cv` field in `content.json` and rebuild. All CV links use that field, display “CV (PDF)”, and open the document in the browser without forcing a download.

### Links and placeholders

Edit `profiles` for GitHub, LinkedIn, and Google Scholar. Email addresses are `email` and `academicEmail`. Publication links live in `paper.links`; project links live in each item's `projects[].links` array.

ALR and CVHCI now link to their local experience detail pages. There are no active placeholder links. If needed, a `null` URL renders an explicit “not yet available” label, without creating a broken link. The official ALR link is stored in the ALR experience's `organizationUrl`; `detail.introLinkText` identifies the bold linked lab name in the introduction.

The hero shows Email, LinkedIn, Google Scholar, GitHub, and CV (PDF) in that order. The Email link uses `mailto:` with the `email` value. Profile order is controlled by the `profiles` array.

### Photos and experience pages

The portrait is `assets/portrait.jpeg`; its path and alt text are in `portrait`. A subtle `brightness(.94) saturate(.8)` filter in `.hero-portrait img` darkens it slightly without modifying the original file. Adjust or remove that CSS filter to change the effect.

Each experience has a `detail` object with its output filename, introduction, contribution sections, links, and figures. The ALR workflow is `assets/alr-supervise-intervene-improve.png`. The CVHCI figures are `assets/cvhci-high-t.png` and `assets/cvhci-low-t.png`. Their headings, captions, alt text, and dimensions live in `experience[].detail.figures`. Figures link to the full-size originals for easier inspection on mobile. The images are copied from the user-supplied files; captions describe their visible content without inventing metric definitions or results.

Paper status and equal-contribution attribution are editable in `paper.status`, `paper.authors`, and `paper.contribution`. They reflect the supplied CV, without assuming acceptance. The exact profile URLs supplied in the request are used in both the hero and contact sections.

## Publish on GitHub Pages

The intended user-site repository is **`atillaalpyavuz/atillaalpyavuz.github.io`**, with the address **`https://atillaalpyavuz.github.io/`** once deployment succeeds. This is the destination configuration, not a claim that deployment has completed.

The `.github/workflows/deploy-pages.yml` workflow builds and deploys the site on pushes to `main` or a manual run. In the repository's **Settings → Pages**, choose **GitHub Actions** as the publishing source. The workflow uses Python only during the build; the deployed site consists entirely of static files.

See the [GitHub Pages setup documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site) and [custom workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## Prepare the static files locally

Run `python scripts/prepare_publish.py` to regenerate the pages and collect the five HTML files and their assets in `dist/`. The script checks that local links resolve to files in the published directory. Upload the contents of `dist/`, preserving relative paths. No build step is needed on the host. Keep `content.json`, `scripts/`, and `src/` in your source repository for future editing. Do not deploy the local `.tools/` or `.qa/` folders; these contain optional development-only validation tools and output.

The previous ChatGPT Sites deployment has been restricted to its owner. Its hosting manifest has been removed from the working tree; GitHub Pages is now the configured publishing workflow. The ignored `outputs/` folder contains previous local deployment archives.

## Design and accessibility

- Responsive layouts, visible keyboard focus, a skip link, semantic landmarks, and a keyboard-operable mobile menu.
- Reduced-motion preferences are respected; all content remains available without JavaScript.
- Professional profiles are clear text links and open in the same tab.
- The hero uses the supplied portrait; experience pages include the supplied research figures and descriptive captions.
- Dates, project summaries, publication status, and recognition are drawn from the supplied CV. Research interests also reflect the explicit brief.
