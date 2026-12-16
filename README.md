# khoadangnguyenn.info.vn

Source of Nguyen Dang Khoa's personal site, https://khoadangnguyenn.info.vn: a resume-style homepage, a publications list, a projects list grouped by area, and blog posts. It is a Jekyll site on GitHub Pages, forked from the Academic Pages template and changed enough that the template's own instructions no longer apply. Pushing to `main` publishes it.

## Run it locally

Ruby 3.3 from Homebrew is the one that works on this machine. From the repo root:

```bash
export PATH=/opt/homebrew/opt/ruby@3.3/bin:$PATH
bundle install
bundle exec jekyll serve --port 4000 --watch
```

Open http://localhost:4000/. Jekyll reloads on content and layout edits, but `_config.yml` is read only at start, so restart the server after changing it. `Gemfile.lock` is in `.gitignore`, so `bundle install` regenerates it.

## Where content lives

The homepage is `_pages/about.md` with `layout: home-resume` (`_layouts/home-resume.html`). The short bio under the name is the body of that file, and the tagline is in its front matter. Name, bio, location, email and social handles are under `author:` in `_config.yml`.

Experience, education, skills and honors on the homepage come from `_data/resume.yml`. An honor with a `proof:` field (a path under `images/honors/`) renders as a link that opens the certificate image in a dialog (`assets/js/story.js`); without JavaScript the link opens the image itself. The same facts are typed a second time in the two CV files `files/NguyenDangKhoaCV.pdf` (English) and `files/NguyenDangKhoaCV_JP.pdf` (Japanese), which the two download buttons in the homepage header open. The old `/cv/` page was removed on 2026-12-16 because it repeated the homepage; `/cv/` now redirects to `/`. Nothing in the repo generates the PDFs from `_data/resume.yml`, so a change to experience, education or honors has to be made in both places. The homepage also shows three highlight numbers (`highlights:` in `_data/resume.yml`), skills in groups (`skills:`; a group lists the projects whose `skills:` tag equals its key), and, at the end, the projects marked `featured: 1..3` in `_data/projects.yml` and up to two published papers (`site.publications`, in file-name order; only MARS is published now). The Blog is at `/blog/` (`/year-archive/` redirects to it).

The projects page (`/projects/`, `_pages/projects.md`, rendered by `_includes/area-list.html`) is built from `_data/projects.yml`. The `areas` list defines the groups and their filter buttons; each entry in `items` gives an `area`, `kind` (`repo` or `project`), `start` and `end` months, `summary`, optional `result`, `url` and `thumb`. Inside an area, items sort by `end`, newest first. The `skills` keys on an item must match `key` values in `_data/resume.yml`, which is how the homepage Skills list links to projects.

Publications are files in `_publications/`. The front matter carries `venue`, `authors_short`, `abstract`, `citation` and `skills`; `_publications/2026-07-27-mars.md` is the model to copy. Longer write-ups are in `_portfolio/` (they have pages but are no longer in the top menu, which in `_data/navigation.yml` has Publications, Projects, Blog, News and CV). Blog posts go in `_posts/`; set `math: true` in a post's front matter to load MathJax.

The News page (`/news/`, `_pages/news.html`) lists short updates about Khoa, newest first and grouped by year. Each update is one file in `_news/` and gets its own page (`/news/<file name>/`, layout `_layouts/news-post.html`), like a short post. Front matter: `title`, `date`, `month_only: true` when only the month is known, `summary` (one line in Markdown, shown on the list), optional `images` (list of `src` + `alt`, photos in `images/news/`) and optional `source_url` + `source_label` for the original post (for example on LinkedIn). The body is the full post text. Add an item only when the fact is already on the CV or the site.

The site has three languages: Vietnamese, English (the default) and Japanese. The switch is the VI · EN · 日本語 group in the top bar. It runs in the browser: `_includes/head/custom.html` sets `<html data-lang>` before the first paint from `localStorage` (or from `?lang=vi|en|ja` in the link), and `assets/js/lang.js` handles the buttons. Short strings go through `_includes/t.html`: the English text is the key into `_data/i18n.yml`, which holds `[Vietnamese, Japanese]`; a string with no entry stays English. Dates use `tdate.html` and `trange.html`. Long text (the About paragraphs, each news post) is written in one file in three blocks, separated by `<!--lang:vi-->` and `<!--lang:ja-->`, and printed by `tc.html`. Pages not yet translated (the project pages in `_portfolio/` and the blog posts) stay in English in every language.

The previous homepage (`layout: home`, `_layouts/home.html`) is kept as a fallback. It also shows the items in `_news/`.

## What is custom

The theme is Academic Pages (a fork of Minimal Mistakes). Everything below was added on top of it, and none of it needs a build step.

- `assets/css/story.css` is the site's own stylesheet, loaded after the theme from `_includes/head/custom.html`. `assets/css/motion.css` holds the animation styles.
- `assets/css/palettes.css` and `_data/palettes.json` are generated by `tools/make_palettes.py`, which also checks text contrast. Edit the palette list in the script, not the CSS. The active palette is `palette:` in `_config.yml`.
- `assets/js/motion.js` draws the local-time clock and the other motion effects; `assets/js/story.js` does scroll reveal, list filters and the certificate dialog.
- Clicking the portrait plays a 3D point cloud of the photo (`assets/js/face-cloud.js`, data in `assets/data/face-cloud.bin`). `tools/face_cloud_bin.py` regenerates the `.bin` from a photo with Depth Anything V2 Small, which needs `torch` and `transformers` and is not part of the Jekyll build.
- `_includes/footer/custom.html` loads MathJax only on pages with `math: true` or `$$`, and Mermaid only on pages that contain a mermaid block.
- The theme's own bundle `assets/js/main.min.js` is built with `npm run build:js` (uglify of jQuery, fitvids, smooth-scroll and `assets/js/_main.js`). Plotly is no longer in it; the old bundle is `_trash_2026-11-26/main.min.js.with-plotly`. Rebuild only if you edit `assets/js/_main.js`.

## How it gets online

Push `main` to `github.com/khoadangnguyenn/Portfolio`. GitHub Pages builds from the root of `main` with the default "pages build and deployment" workflow: the `github-pages` gem, Jekyll 3.10, in `--safe` mode, so plugins outside GitHub's allow-list do not run. There is no custom workflow in the repo.

The custom domain comes from the `CNAME` file. Because the site has its own domain, `baseurl` in `_config.yml` is `""`, and every hard-coded path to an image or file must still be written as `{{ site.baseurl }}/...` so it survives a change of that value.

Before pushing anything that touches `_sass/`, `Gemfile` or `.gitignore`, build a clean clone, because your working copy hides problems that ignored files cover up:

```bash
git clone . ../portfolio-check && cd ../portfolio-check
JEKYLL_ENV=production bundle exec jekyll build --safe
```

## Mistakes already made

On 2026-11-26 the GitHub build failed with "File to import not found or unreadable: vendor/breakpoint/breakpoint". The cause was a `vendor/` line in `.gitignore`, which matches at any depth and so also ignored `_sass/vendor` (breakpoint, susy, font-awesome), which the theme needs. The line is now `/vendor/`, anchored to the root, and the clean-clone build above is what would have caught it.

A `{{` inside a BibTeX block is read by Liquid and breaks the build. Wrap the block in `{% raw %}` and `{% endraw %}`, as `_publications/2026-07-27-mars.md` does.

Changing `baseurl` breaks every image path written without `{{ site.baseurl }}`; search for `src="/` and `url(/` after any such change.

## Rules for content

The ARDEN paper (`_publications/arden.md`) is under anonymous review at AAMAS 2027. The file is in `.gitignore` and has `published: false`, so it is never pushed. For the same reason `robots.txt` blocks `/files/` and `_config.yml` keeps `files` out of the sitemap. Once the decision arrives, at the latest 21 January 2027, remove the `Disallow: /files/` line, the `files` entry under `defaults` in `_config.yml`, and the `published: false` line, and drop it from `.gitignore` if the file should be published.

The MARS manuscript is not on the site. Springer's contract allows the accepted version on a personal page, but only with a note that carries the DOI, and the proceedings are not out yet, so there is no DOI to cite.

Do not put a date of birth or a student ID on the site. The certificate images in `images/honors/` have those blurred and their EXIF data removed; do the same to any new one. Do not write about Hypmotion's internal projects; the work list leaves that work out on purpose.

## The `_trash_*` folders

Directories named `_trash_<date>/` hold files that were taken off the site but may be wanted again. They are in `.gitignore`, so they are neither published nor in git history. Do not delete them.

## Credit

The favicon is the "Milky Way" emoji from [Google Noto Emoji](https://github.com/googlefonts/noto-emoji) (Apache License 2.0).


Built on [Academic Pages](https://github.com/academicpages/academicpages.github.io), a fork of Minimal Mistakes, under the MIT licence (see `LICENSE`).
