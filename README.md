# viznuv.github.io

The website of Vishnu Prasad V, Assistant Professor of Management, SPJIMR.
Live at <https://viznuv.github.io/>.

## Changing the site

The HTML pages are generated, so do not edit them directly.

1. Edit `_source/content.py`: papers, awards, conferences, policy text, the index. Change `UPDATED` to today's date.
   The biography, courses, appointments and home page text are in `_source/build.py`.
2. Rebuild (Python 3, nothing to install):

   ```bash
   python3 _source/build.py
   ```

3. Refresh the PDF of the CV and the sharing image (needs Node and Playwright):

   ```bash
   node _source/render.js
   ```

4. Commit. A push to `main` publishes the site.

Topic guides are in `GUIDES`. A paper can also take `pdf="/papers/name.pdf"` and `data="https://..."`;
the buttons and the Google Scholar PDF tag then appear by themselves. Check the publisher's
self-archiving policy before adding a PDF.

The build also writes `sitemap.xml`, `robots.txt`, `llms.txt`, `publications.bib`, and the
structured data and Google Scholar tags in each page.

## Settings at the top of `content.py`

| Setting | What it does |
| --- | --- |
| `PROFILES` | Google Scholar, ORCID, LinkedIn and SPJIMR links. Blank ones are hidden. |
| `GOOGLE_VERIFICATION`, `BING_VERIFICATION` | Ownership codes for the search consoles. |
| `MEDIA` (end of file) | Press, interviews and talks. The section appears once the list has an entry. |
| `INDEXNOW_KEY` | Lets each deployment tell Bing and other engines which pages exist. |
| `SHOW_UNDER_REVIEW` | `False` removes papers under review from the publications page and the CV. |

The typefaces are Libertinus Serif and Libertinus Sans, under the SIL Open Font License (`assets/fonts/OFL.txt`).
