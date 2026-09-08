# Daniel Acuña’s academic website

Jekyll site for [acuna.io](https://acuna.io). The CV, publication archive, PDF, fonts, and PDF viewer are hosted locally by the site.

## Run locally

Requires Ruby 3.2+ (also tested with Ruby 4), Bundler, Node.js 20+, and Python 3.9+.

```sh
BUNDLE_PATH=vendor/bundle bundle install
npm install
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-pdf.txt
npm run dev
```

Open <http://127.0.0.1:4000>. Jekyll watches site files. A companion watcher rebuilds the CV PDF and BibTeX whenever their source data changes. Restart the server after editing `_config.yml`.

## Edit the content

- `_data/cv.json`: appointments, education, teaching, honors, funding, invited talks, patent applications, service, mentoring, and software. Teaching feeds the homepage, Teaching page, and both CV formats. Inactive software remains a historical CV record without an active link.
- `_data/media.json`: verified media article titles, outlets, years, URLs, and optional publication IDs. One shared list feeds the paper pages, publication listings, homepage studies, and both CV formats. See `docs/media-coverage.md` for source notes.
- `_data/publications.json`: the shared publication catalog. Every entry contains title, author list, year, publication type/status, venue, source links, research topics, and BibTeX. Resource links appear in the archive and on each paper page. Original abstracts include source/license fields; absent abstracts are not invented.
- `_data/featured_research.json`: the three homepage contributions, their research questions, findings, limitations, and original figure credits.
- `_data/research_topics.json`: research topic labels.
- `_pages/`: the home, research, publications, CV, teaching, funding, and search pages.
- `_posts/`: archived posts; old routes are preserved and show their original date.
- `docs/content-sources/`: source CV and a record of publication checks and corrections.

When updating a publication, update its `bibtex` field too. Keep preprints labeled and consolidate earlier versions when an article is published. Add a source link instead of inferring publication status. The CV’s `updated` field is the date of the publication review, not the last build time.

## Build and check

```sh
npm run build
```

This generates the checked-in `_pages/papers/` wrappers and individual `assets/citations/*.bib` files, exports the combined BibTeX, generates `assets/pdf/daniel_acuna_CV.pdf`, and builds `_site`. Neither the build nor the live site requires Google Docs or the lab publication API. The sources were imported once and are maintained in this repository.

For browser verification with the dev server running:

```sh
.venv/bin/python -m pip install playwright
.venv/bin/python -m playwright install chromium
npm run check:site
.venv/bin/python scripts/check_papers.py
.venv/bin/python scripts/check_cv_reader.py
.venv/bin/python scripts/check_media.py
.venv/bin/python scripts/check_portrait.py
```

Checks cover routes, local PDF delivery, teaching, publication filters, shareable query parameters, empty states, research topic switching, mobile navigation, narrow-screen overflow, and no-JavaScript access. The portrait check verifies the reveal, pointer response, settling, touch replay, reduced motion, and fallback after WebGL context loss. Screenshots and results go to the ignored `.impeccable/review/` directory.

Useful routes:

- `/` — profile and selected research
- `/publications/` — searchable publication archive
- `/publications/<slug>/` — one paper, resources, and a reusable citation
- `/cv/` — readable CV with section navigation
- `/cv/pdf/` — continuous PDF reader with zoom and selectable text
- `/assets/pdf/daniel_acuna_CV.pdf` — direct PDF download
- `/search/` — pages, publications, and archived posts

## Design

The academic design uses locally hosted Archivo, deep green, pale lime, and lavender. Shared layouts and components live in `_layouts/academic.html` and `_includes/academic/`; styles and behavior live in `assets/css/academic.css` and `assets/js/academic.js`. The user-requested ASCII/dither portrait is in `assets/images/daniel-acuna-ascii.png`, with its exact generation prompt and source provenance alongside it. `assets/js/portrait.js` adds the assembly and pointer effects, with a static fallback. `DESIGN.md` documents the implemented system. The old Minimal Mistakes sources remain for historical reference; active pages use the new layout.

## Hosting

The output is a static site compatible with GitHub Pages. `CNAME` retains `acuna.io`. No deployment is performed by running the local commands. Build `_site` with the commands above and publish that directory through the repository’s hosting workflow when ready. GitHub Pages builds the `master` branch directly. Run `npm run build:papers` after catalog edits and commit its output along with the checked-in PDF; the legacy Pages build does not run Python.

Both the website and PDF use Archivo. Embedded PDF fonts and their derivation are documented in `assets/fonts/pdf/README.md`; fonts retain their OFL license in `assets/fonts/`. PDF.js retains its Apache license beside the bundled viewer files. The existing theme license remains in `LICENSE`.

## Research engagement

Production pages track successful citation copies and publication resource clicks with stable paper IDs. GA4 also measures outbound clicks and file downloads. See `docs/research-measurement.md` for the reporting configuration, baseline, and traffic-quality findings. Local browser checks block Google collection and test the event contract with a stub.
