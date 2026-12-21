# Abdullah AL-Ghoul — Portfolio Redesign

Independent repository for the redesigned bilingual (Arabic/English) personal portfolio. It is separate from the original portfolio repository and its existing published website.

## Stack and features

- Semantic HTML, CSS, and vanilla JavaScript; no bundler or package-install step.
- Arabic RTL and English LTR content.
- Dark and light themes.
- Responsive layout and progressive web app (PWA) offline shell.
- Optional Vercel serverless endpoints with a Supabase-backed content layer.
- Locally hosted WOFF2 fonts (Sora, Inter, Cairo, and JetBrains Mono).

## Run locally

From the repository root:

```bash
python -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000).

The static content works without environment variables. Serverless API routes require Vercel-compatible local tooling or a Vercel deployment; a plain Python static server does not execute files in `api/`.

## Optional backend configuration

Copy `.env.example` to a private local `.env` file only when configuring the optional Supabase integration. Never commit real environment files or secret keys.

- `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` support public CMS reads subject to Supabase Row Level Security.
- `SUPABASE_SECRET_KEY` is server-side only. Never expose it in browser code or client bundles.
- Contact-message storage and analytics writes require the server-side secret key. Without a configured backend, the static portfolio remains available and backend-dependent features degrade gracefully.
- The Vercel project for this repository has no Supabase environment configured at this review checkpoint; the public CMS endpoint therefore returns its disabled state and the page uses its built-in static content.

Do not reuse environment values or database credentials from the previous portfolio project. Configure a separate backend only after its ownership and isolation requirements are approved.

## Vercel deployment

This repository is linked to its own Vercel project, separate from the previous production site.

- Pushes to `main` are configured for Production deployment.
- Other branches create Preview deployments.
- Current content and visual-polish work remains on `fix/content-and-visual-polish`; it must not be merged or promoted to Production without the owner's explicit release authorization.

No custom domain is configured in this repository's deployment setup.

## Validation status

The site is static and requires no build command or package installation for local preview. This repository currently does not include a `portfolio_audit.py` script or a maintained automated test runner. Do not assume that command exists or report an automated audit as passing until the required audit script and test tooling are supplied and executed.

The `content_integrity_protocol.md` referenced by the current execution plan is also not present in this repository snapshot. Public-facing factual copy changes remain subject to that protocol and the owner's source/approval requirements.

## Repository layout

| Path | Purpose |
| --- | --- |
| `index.html`, `styles.css`, `script.js` | Public portfolio interface |
| `assets/` | Portfolio imagery, fonts, icons, certificates, and CV |
| `cms.js`, `analytics.js` | Optional content integration and first-party analytics client |
| `api/` | Vercel serverless endpoints |
| `supabase/` | Database migrations and seed data for a separately configured backend |
| `docs/` | Design notes, quality review, execution plan, and evidence ledger |
| `sw.js`, `manifest.webmanifest` | PWA metadata and offline shell |
