# Content Integrity & Visual Polish — Execution Plan

## Control record

- Repository: `Abdullah-AL-Ghoul/abdullah-portfolio-redesign`
- Base commit: `c698c00a676835278c2a1439874189fe1271dc48`
- Work branch: `fix/content-and-visual-polish`
- Scope: the independent portfolio repository only.
- Production rule: never push or merge to `main`, never promote or deploy Production, and never change the production domain. Production promotion is blocked until Abdullah explicitly writes `نشر`.
- Commit policy: one focused commit per implementation task. Do not squash unrelated tasks together.
- Evidence policy: retain before/after screenshots, exact test commands, tool versions, measured results, and a concise change log for each task.
- Content policy: read and follow `content_integrity_protocol.md` before modifying any public copy, dates, achievements, claims, testimonials, project descriptions, or skill claims. No inferred facts are publishable.

## Gate 0 — Required inputs and baseline

1. Read the complete `content_integrity_protocol.md`.
2. Read and execute the supplied `portfolio_audit.py`; document its CLI, dependencies, and baseline output.
3. Capture a baseline before making changes:
   - full-page screenshots: dark/light × Arabic/English × 1440px/390px;
   - light-hero screenshots at 1440px, 1920px, and 390px;
   - browser console and network log;
   - portfolio audit, Lighthouse Mobile (three runs; report median), and axe-core results.
4. Verify the worktree/branch head is still based on the pinned base commit and that no unrelated edits are present.
5. If the integrity protocol, audit script, or required original hero artwork is unavailable, record the blocker and do not improvise or replace it.

## Gate 1 — Content and public-claim integrity

### Task C1 — Reserved project-label reference audit
- Search the entire repository case-insensitively for the reserved project label and its standalone abbreviation, including public HTML, metadata, JSON-LD, README, docs, and scripts.
- If a public-site reference exists, remove only that reference and record the exact file and wording removed. Do not repeat the reserved label or abbreviation in this plan or in public-facing copy.
- If no reference exists, make no code change for this task and record the zero-match result without reproducing the searched term.

### Owner decisions recorded (2026-12-21)
- Remove the entire unsupported networking/IT-support experience entry; no responsibilities or evidence are available to substantiate it. Do not recreate or paraphrase it elsewhere.
- Keep the credential gallery; remove only duplicate certificate/event entries from the timeline. Remove the owner-rejected generic journey/networking milestones while preserving real education and verified experience.
- Expected graduation year is 2027 (not 2028). The displayed GPA is approximate and unsupported by an official transcript; hide it until documentary evidence is supplied.
- High-resolution certificate images are required; 200×133 thumbnails are unacceptable. A supplied refresh archive contains 16 WebP certificate page renders at up to 1500px on the long edge. Integrate them as full-resolution modal assets with legible zoom/open and download behavior after reviewing the required content-integrity protocol.
- Four HP LIFE certificate images were inspected directly. Their printed dates are: Data Science — 2026-02-10; Critical Thinking in the Age of AI — 2026-02-11; Artificial Intelligence for Beginners — 2026-02-01; Introduction to Digital Business Skills — 2026-02-17. The first two are existing repository JPGs; the latter two are high-resolution WebP renders in the supplied refresh archive. These exact dates are source-read and await owner confirmation before public copy is changed.
- The owner states evidence for all three recommendations is available and will provide links. Do not alter testimonial text or publish a permission claim until the links and written permissions are reviewed.

### Task C2 — Project-card publication status
- Keep real live domains only for NEXORA (`nexora-luxury.vercel.app`), AL-Azhar IT Hub (`al-azher-it-hub.vercel.app`), and the current portfolio domain (`abdullah-portfolio-redesign.vercel.app`).
- Replace fabricated/internal-looking browser-address strings on non-live project cards with neutral localized text (e.g. “Project preview” / “معاينة المشروع”), or remove the address strip.
- Do not introduce a new live URL or imply deployment where there is none.
- Acceptance: repository-wide search for each of the six synthetic/internal-looking hostname strings supplied in the task returns zero matches in public content and metadata. Do not repeat those strings in documentation.

### Task C3 — Timeline and education corrections
- Remove the unsupported Networking & IT Support experience section completely, including its bilingual dictionary entries and any timeline/chart dependencies. Do not replace it with a rewritten claim.
- Remove duplicate certificate/event entries from the timeline while keeping the certificates in the dedicated certificate gallery.
- Remove the generic journey/networking timeline milestones explicitly rejected by the owner; preserve verified education and actual experience only.
- Change expected graduation year to 2027 in all public copy, structured metadata, and relevant translations where it is currently shown as 2028.
- Remove the approximate GPA from all public sections and structured metadata until an official record is provided. Do not substitute a rounded or estimated value.

### Task C4 — Skill evidence ledger and NEXORA stack
- Inspect NEXORA `package.json` and implementation imports/routes before publishing technology claims.
- Record each displayed skill in an evidence ledger: skill → repository/project → exact file or dependency path.
- Confirmed from NEXORA evidence: Next.js (`next` dependency and App Router routes), TypeScript (TS configuration/development dependency and `.ts/.tsx` sources), Prisma (`prisma`, `@prisma/client`, and `lib/db.ts`), and Stripe (`stripe` dependency, checkout and webhook routes).
- Add only verified technologies to the appropriate skills group; do not overstate versions or production status.
- Hide Gemini API and OpenAI API pending a concrete project/repository/file path and Abdullah's explicit approval.
- Do not delete other unverified skill tiles unilaterally. Put each unsupported tile in the owner-review report and wait for a decision before removal or retention.
- Acceptance: every skill retained after owner review has a written evidence path; Gemini/OpenAI remain absent unless explicitly approved with evidence.

## Gate 2 — Visual, assets, and frontend behavior

### Task V1 — Light hero artwork
- Inspect the current image dimensions, bytes, visual quality, and available source artwork.
- Re-export only from the actual original source at WebP quality >= 80; target desktop 120–200 KB and a dedicated ~960px mobile variant <= 70 KB.
- Use `image-set()` or `<picture>` for responsive delivery and add a bottom gradient mask that blends the image into the page.
- If the genuine original is unavailable, stop this task and request it; do not upscale, reconstruct, or generate a substitute.
- Acceptance screenshots: light hero at 1440px, 1920px, and 390px; no visible block artifacts; Mobile LCP <= 2.5s.

### Task V2 — Quick Topic icons
- Replace the three emoji-only symbols with consistent Lucide icons, matching the existing icon system.
- Preserve all Arabic/English labels and topic values verbatim.
- Acceptance: no emoji remain in `index.html`; all three controls remain keyboard accessible and functional.

### Task V3 — Self-host fonts
- Identify exact used font families and weights; source local WOFF2 files for Sora, Inter, Cairo, and JetBrains Mono.
- Add `font-display: swap`; preload only the two fonts needed for the initial viewport.
- Remove Google Fonts origins from `index.html`, CSP in `vercel.json`, and `sw.js` only where present.
- Verify Arabic and English rendering and inspect actual network requests.
- Acceptance: no external font requests; no external origins other than the permitted Supabase/Vercel services; CLS <= 0.05.

## Gate 3 — Repository hygiene and documentation

### Task D1 — Internal handoff/audit documentation
- Delete `docs/design-agent-handoff.md`.
- Remove preview URLs, share tokens, deployment identifiers, and stale deployment/branch claims from `docs/visual-redesign-audit.md` and `docs/portfolio-quality-review-2026-12-19.md`; delete a document only if it has no remaining useful, accurate content.
- Do not delete historical QA lessons that remain accurate; label historical test evidence clearly.

### Task D2 — Unused tier and README
- Remove only confirmed-unused `tier.expert` dictionary entries after checking all references.
- Update `README.md` for the current static portfolio: project description, local run instructions, and the actual `portfolio_audit.py` usage discovered from the supplied script.
- Do not document unverified commands, dependencies, or backend behavior.

## Gate 4 — Final verification and owner review

### Expanded certificate QA
- Verify all 16 certificate assets have source-consistent dimensions, no accidental cropping, and readable text at 100%/200% zoom.
- Test each certificate card: opens the correct full-resolution asset, zoom/reflow behavior is usable, close returns focus, download fetches the intended high-resolution file, and Arabic/English labels remain correct.
- Exercise keyboard-only interaction, touch/mobile interaction, broken-image handling, network failures, and modal Escape/focus behavior.
- Run automated image inventory checks for missing files, duplicate paths, zero-byte assets, aspect-ratio anomalies, and mismatched card-to-certificate mappings.
- Capture before/after samples of landscape and portrait certificates at desktop and mobile sizes. Do not call the derivatives original PDFs; retain the distinction between source PDF evidence and WebP display assets.

1. Run `portfolio_audit.py`; required values: `overflowX=0`, `unnamed=0`, `brokenImgs=0`, and no genuine contrast failures. Manually assess gradient-button contrast.
2. Run Lighthouse Mobile three times and report the median: Performance >= 85, Accessibility = 100, Best Practices >= 95, SEO = 100.
3. Run axe-core: zero serious/critical violations.
4. Capture the complete visual matrix: dark/light × Arabic/English × 1440px/390px; capture the light hero at 1440px/1920px/390px.
5. Record third-party network requests; allowed external origins are limited to the explicitly permitted Supabase/Vercel services.
6. Provide a final report with per-task commits, before/after screenshots, exact measurements (asset bytes, LCP, Lighthouse, axe, audit), the skill evidence ledger, unresolved facts, and owner decisions still required.
7. Keep all work on `fix/content-and-visual-polish`. Preview may be used for review; no merge, `main` push, Production promotion, or Production deployment without Abdullah's exact authorization: `نشر`.

## Owner decisions — status

### Confirmed / applied to the plan
- Networking & IT Support experience: remove the unsupported entry; do not recreate it.
- Timeline: remove duplicate credential events and generic journey/networking milestones; keep all credentials in the dedicated gallery.
- Education: expected graduation year is 2027; hide the approximate GPA pending documentary proof.
- Certificate quality: use the supplied 16 source-mapped WebP page renders (up to 1500px long edge), with readable full-size viewing and download behavior.

### Still awaiting owner input
- Confirm the four source-read HP LIFE dates before those dates are changed in public copy.
- Provide source links and written permission evidence for the three testimonials.
- Batch 2: decide whether to remove the “Replies within 24 hours” promise; whether to supply evidence and approve Gemini/OpenAI API skill labels; whether to add Playwright + axe to GitHub Actions and a README badge; and whether to acquire a custom domain/domain email.
- No change dependent on a pending owner decision may be published before that decision is received.
