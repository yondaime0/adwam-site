# qindeel-site

Static pages for Qindeel (privacy policy, terms, data deletion, remote config), served by GitHub Pages from the public repo `yondaime0/qindeel-site`:

- https://yondaime0.github.io/qindeel-site/
- https://yondaime0.github.io/qindeel-site/privacy/
- https://yondaime0.github.io/qindeel-site/terms/
- https://yondaime0.github.io/qindeel-site/delete-data/
- https://yondaime0.github.io/qindeel-site/config.json (Ramadan/Eid corrections the app fetches once a day)

The landing page (`index.html`, `ar/index.html`, `uk/index.html`, `sitemap.xml`) is generated:

    python3 build.py

Edit `src/i18n/<lang>.json` (copy), `assets/site.css`, `assets/app.js` or `build.py`, then rebuild. Do not hand-edit the generated pages. `SITE` in `build.py` holds the base URL; change it when the site moves to its own domain. Screenshots in `assets/img/<lang>/` come from `nur/docs/store/raw/<lang>/` (cwebp, 600 px wide).

`privacy/`, `terms/`, `delete-data/`, `style.css` and `config.json` are hand-written; the Play listing and the app link to them, so keep their URLs.

No trackers. The only script is a small scroll-reveal.
