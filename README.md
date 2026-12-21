# Abdullah Ayman AL-Ghoul — Portfolio Redesign

Independent source repository for the redesigned bilingual (Arabic/English) personal portfolio.

This repository contains the design snapshot from the redesign branch of the original portfolio project. It is intentionally separate from the existing production repository and does not change or redeploy the currently published website.

## Stack

- Semantic HTML, CSS, and vanilla JavaScript (no build step)
- Bilingual Arabic/English interface with RTL/LTR support
- Dark and light themes
- Progressive Web App and offline shell
- Optional Supabase-backed content and Vercel serverless endpoints

## Local preview

No build step or package installation is required:

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## Configuration

See [`.env.example`](.env.example) for the environment-variable names used by the optional serverless integration. Never commit real `.env` files or secret keys.

The static portfolio can run without Supabase configuration. Backend-dependent features remain unavailable until their own services and environment variables are configured.

## Repository layout

| Path | Purpose |
| --- | --- |
| `index.html`, `styles.css`, `script.js` | Public portfolio interface |
| `cms.js`, `analytics.js` | Optional content integration and first-party analytics |
| `api/` | Vercel serverless endpoints |
| `assets/` | Portfolio imagery, icons, certificates, and CV |
| `supabase/` | Database migrations and seed data |
| `docs/` | Redesign audit and handoff notes |
| `sw.js`, `manifest.webmanifest` | PWA metadata and offline shell |

## Deployment status

This repository is not connected to a deployment project by this commit. Configure a separate deployment project only after reviewing the source and environment requirements. The original production site and repository remain independent.
