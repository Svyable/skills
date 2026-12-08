# GitHub Pages

This directory is a dependency-free static landing site for Svyable Skills. It is suitable for GitHub Pages branch publishing from `main` / `docs`.

After merging, enable Pages in repository **Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save**. The expected public URL is https://svyable.github.io/skills/ once GitHub publishes it. Verify the actual Pages deployment and the public URL; source availability is not a live deployment.

To preview locally from the repository root:

```sh
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/. The page uses no JavaScript, external fonts, dependencies or analytics. CI checks basic HTML structure, local links and the five-stage sequence; browser visual and accessibility audits remain separate.
