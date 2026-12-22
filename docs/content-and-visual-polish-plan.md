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

1. Review the newly authored `docs/content_integrity_protocol.md` draft. It is not an original supplied file and must remain pending until the owner explicitly accepts it.
2. Read and execute the newly authored `scripts/portfolio_audit.py`; document its CLI, standard-library-only dependency profile, and baseline output. This is a static source audit, not a browser test.
3. Capture a baseline before making changes:
   - full-page screenshots: dark/light × Arabic/English × 1440px/390px;
   - light-hero screenshots at 1440px, 1920px, and 390px;
   - browser console and network log;
   - portfolio audit, Lighthouse Mobile (three runs; report median), and axe-core results.
4. Verify the worktree/branch head is still based on the pinned base commit and that no unrelated edits are present.
5. If the owner has not accepted the protocol draft, keep content changes requiring that protocol blocked. If the genuine original hero artwork is unavailable, keep V1 blocked; do not improvise or replace it.

## Gate 1 — Content and public-claim integrity

### Task C1 — Reserved project-label reference audit
- Search the entire repository case-insensitively for the reserved project label and its standalone abbreviation, including public HTML, metadata, JSON-LD, README, docs, and scripts.
- If a public-site reference exists, remove only that reference and record the exact file and wording removed. Do not repeat the reserved label or abbreviation in this plan or in public-facing copy.
- If no reference exists, make no code change for this task and record the zero-match result without reproducing the searched term.

### Owner decisions recorded (2026-12-21)
- Remove the entire unsupported networking/IT-support experience entry; no responsibilities or evidence are available to substantiate it. Do not recreate or paraphrase it elsewhere.
- Keep the credential gallery; remove only duplicate certificate/event entries from the timeline. Remove the owner-rejected generic journey/networking milestones while preserving real education and verified experience.
- Keep the three existing recommendations published exactly as approved. Preserve each quote, author name, title, and existing language version verbatim; do not edit, shorten, retitle, or further translate without specific owner approval.
- Expected graduation year is 2027 (not 2028). The displayed GPA is approximate and unsupported by an official transcript; hide it until documentary evidence is supplied.
- High-resolution certificate images are required; 200×133 thumbnails are unacceptable. A supplied refresh archive contains 16 WebP certificate page renders at up to 1500px on the long edge. Integrate them as full-resolution modal assets with legible zoom/open and download behavior after reviewing the required content-integrity protocol.
- Four HP LIFE certificate images were inspected directly. Their printed dates are: Data Science — 2026-02-10; Critical Thinking in the Age of AI — 2026-02-11; Artificial Intelligence for Beginners — 2026-02-01; Introduction to Digital Business Skills — 2026-02-17. The first two are existing repository JPGs; the latter two are high-resolution WebP renders in the supplied refresh archive. These exact dates are source-read and await owner confirmation before public copy is changed.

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
- Update `README.md` for the current static portfolio: project description, local run instructions, and the CLI and limitations of the newly authored static `scripts/portfolio_audit.py`.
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
- Batch 2: decide whether to remove the “Replies within 24 hours” promise; whether to supply evidence and approve Gemini/OpenAI API skill labels; whether to add Playwright + axe to GitHub Actions and a README badge; and whether to acquire a custom domain/domain email.
- No change dependent on a pending owner decision may be published before that decision is received.


## Execution log — 2026-12-22

### Implemented on `fix/content-and-visual-polish`

- Updated the independent Preview branch only; `main` and the earlier portfolio repository were not modified.
- Removed owner-rejected content from the visible timeline/profile data, changed the expected graduation year to 2027, and hid the unsupported approximate GPA.
- Updated the professional title to `Front-End Developer & AI Automation Builder` (Arabic: `مطوّر واجهات أمامية وأبني حلول أتمتة بالذكاء الاصطناعي`) across the hero profile card, document title, meta/OG/Twitter fields, JSON-LD, and bilingual translations. The student label remains in About; expected graduation stays 2027 in Education.
- Removed the synthetic project browser-host labels from the visible project cards and replaced Quick Topic emoji with Lucide icons.
- Added local WOFF2 files for Sora, Inter, Cairo, and JetBrains Mono, with OFL license files; enabled `font-display: swap`, preloaded the two critical heading fonts, removed Google Fonts links, narrowed font CSP to `self`, and added local fonts to the service-worker cache.
- Added an accessible certificate image zoom/fit toggle with Arabic and English labels, `aria-pressed`, reset-on-open, disabled state on failed image loads, Escape close, and focus restoration.
- Updated README run/configuration guidance to reflect the isolated Vercel project and static-site behavior.
- The handoff document targeted for removal is absent from the current branch tree. The historical audit documents contain no preview share tokens or deployment identifiers; their historical status is explicit.

### Verification evidence collected

- Latest known Preview deployment for commit `d49e35b782621f0d578b5fb1aa035b52e1f3fcc6` reached Vercel state `READY`; the page returned HTTP 200.
- English public metadata and page title now identify Front-End Developer; the old Full-Stack Developer owner-title wording is absent from the fetched HTML. Graduation year 2027 is present and the approximate GPA is absent.
- The public page has 16 distinct certificate preview buttons, each mapped to one of the 16 supplied WebP assets. All 16 assets loaded successfully in the browser check; dimensions range from 1060–1500px on the long edge. No genuine failed image loads were detected; four collapsed/lazy project thumbnails were incomplete until requested.
- Certificate modal test: the Google Crash Course on Python image loaded at 1500×1159; zoom displayed its intrinsic 1500×1159 dimensions, fit mode restored the modal layout, Escape closed the dialog, and focus returned to the exact invoking preview button.
- Arabic certificate modal test: the Advanced HTML portrait image loaded at 1060×1500; Arabic labels and RTL dialog direction were present; zoom toggled and Escape restored focus.
- English font check: Sora and Inter loaded; Arabic font check: Cairo loaded. Google Fonts origins were absent from fetched HTML and the browser resource report. The only non-same-origin browser resource observed was `https://vercel.live`, injected by the Preview environment.
- The browser tool did not honor the requested 390×844 viewport and reported 1920px; Browser Use also returned an insufficient-credits error. Therefore mobile-width layout verification is NOT RUN, not PASS.

### Remaining blockers / not run

- `content_integrity_protocol.md` and `portfolio_audit.py` are not present in the repository or the retrieved Library results. Gate 0 remains BLOCKED until the owner supplies them; no unsupported claims or unapproved testimonial edits were made.
- The genuine original hero artwork is not present in the available working files. V1 remains BLOCKED; no upscale, generated replacement, or substitute was used.
- The Google AI Professional Certificate top-level card currently points to a 360×240 image. Other top-level certificate images are at least 848px on their long edge. The supplied 16 high-resolution WebP files are source-mapped course credential renders, not a replacement for the Google AI Professional Certificate. Request its matching high-resolution original/PDF before changing that card.
- Four HP LIFE dates remain source-read but await owner confirmation before changing public copy.
- `portfolio_audit.py`, Lighthouse three-run median, axe-core, full mobile screenshot matrix, 390px overflow, and real-device network inspection remain NOT RUN.
- Production promotion remains prohibited until the owner explicitly writes `نشر`.


## Prerequisite-file resolution — 2026-12-22

- The owner ran a recursive PowerShell search from the local project folder and received no results for either required filename.
- The corresponding paths were also checked on the work branch and neither file existed there.
- Added `docs/content_integrity_protocol.md` as a **new project-specific draft**, clearly marked as not recovered, not owner-supplied, and pending explicit owner review.
- Added `scripts/portfolio_audit.py` as a **new standard-library static audit**. It checks selected HTML semantics, IDs, local references, asset literals in JavaScript/service-worker/manifest files, selected external resource origins, project browser labels, selected public-content guardrails, and basic CSP directives.
- Updated README usage and the status of both new files. The audit reports `overflowX=NOT_RUN`; it does not replace Lighthouse, axe-core, browser interaction tests, visual review, responsive screenshots, or actual network inspection.
- **Gate 0 is not cleared by creating these files.** The owner must review and explicitly accept the protocol draft, and the static audit must be executed against the checked-out branch with its output recorded before claiming that baseline audit is complete.


### Follow-up review — 2026-12-22

- Added Avatar Information Technology as a separate professional-training entry in the Experience & Education timeline, in English and Arabic. The entry records the source-supported combined period (26 July–10 October 2026), 90 documented hours, and the three documented program areas. It is explicitly labeled as training, not employment.
- Visual audit of the deployed Preview found that the Light theme was painting the same low-byte-size background image both on the fixed page canvas (`body::before`) and on the hero. Removed the duplicate global image layer and retained a clean light page canvas; the hero remains the only consumer of the selected light artwork.
- Current Light hero artwork is 2048×1365 at approximately 12.3 KB. Its source/original is not established in this checkout. Do not upscale or replace it with an unverified archive derivative. Request the original high-quality artwork before any re-export.
- Dark hero artwork is 1920×1281 (~94 KB), with a 960×641 mobile asset (~28.7 KB); both load in the inspected Preview.
- Browser inspection successfully opened the protected Preview and switched both theme settings. The browser environment forced a 1920×993 viewport, so a precise 1440px desktop screenshot and a 390px mobile screenshot remain unverified. Lighthouse and axe-core were not run.
- Site content review found the Avatar 90-hour training breakdown already in the credential details; the new timeline item makes the training visible in the experience section without duplicating it as a job.
- Do not add further achievements, roles, awards, leadership, client work, or performance metrics until the owner identifies the exact item and supplies/approves its evidence.
