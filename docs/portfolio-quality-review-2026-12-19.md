# Portfolio Quality Review — Historical Record (2026-12-19)

## Scope and evidence provenance

This is a historical QA record for an earlier local portfolio revision. Its observations and test results are not evidence for the current work branch, the current Preview, or Production. Re-run the full suite after the current changes before using any result as an acceptance claim.

The earlier local browser run used Chromium, Playwright, and axe-core. Its recorded viewport matrix was:

| View | Viewport | Language / direction | Theme | axe violations | Horizontal overflow |
|---|---:|---|---|---:|---|
| Desktop | 1440×1000 | English / LTR | Dark | 0 | No |
| Desktop | 1440×1000 | English / LTR | Light | 0 | No |
| Desktop | 1440×1000 | Arabic / RTL | Light | 0 | No |
| Mobile | 390×844 | Arabic / RTL | Light | 0 | No |
| Tablet | 768×1024 | Arabic / RTL | Light, reduced motion | 0 | No |

The historical record states that each axe run reported 50 passing rules and zero detected violations (250 rule-passes across five snapshots). It also records that all 16 certificate preview buttons were exercised, Escape closed the dialogs, focus moved to the close control and returned to the invoking button, and 40 page images loaded without a broken-image error.

These historical results are not a current WCAG conformance statement. Axe does not replace manual keyboard, screen-reader, contrast, or usability review.

The historical test harness stubbed the Vercel-only content and tracking endpoints. It did not validate deployed environment variables, Supabase policies, Vercel serverless behavior, real contact delivery, production headers, field Core Web Vitals, or search-engine indexing. Lighthouse was not run in that earlier pass.

## Historical changes recorded

1. Recommendation cards used their visible quotation and author as accessible content instead of an overly generic accessible label.
2. Scroll-reveal effects avoided fading text opacity and used a small translate-in motion.
3. Navigation entrance behavior used translation rather than opacity fading.

## Ongoing quality requirements

### Trust and factual integrity
- Keep education status explicit as a student status; never imply graduation or invent dates, outcomes, client relationships, or employment durations.
- Distinguish shipped functionality from prototypes, concepts, and coursework.
- Verify each credential's issuer, exact title, source date, readable image, and individual verification URL when one exists.
- Do not present a generic issuer landing page as proof of an individual credential.
- Keep contact and CV actions functional, with a clear fallback if the serverless contact endpoint is not configured.

### Performance
- Measure mobile and desktop LCP, INP, and CLS. Target LCP <= 2.5s, INP <= 200ms, and CLS <= 0.1 unless a stricter task-specific threshold applies.
- Identify the actual LCP element before preloading assets.
- Provide responsive image variants and preserve intrinsic dimensions.
- Lazy-load below-the-fold imagery, but not the true above-the-fold LCP image.
- Use local font files where required, with `font-display: swap`; preload only critical fonts.
- Update the service-worker cache list whenever assets change and test stale-client recovery.

### Accessibility and bilingual UX
- Target WCAG 2.2 AA; test text contrast, visible focus, keyboard operation, target sizing, labels, landmarks, dialog semantics, and reduced motion.
- Test Arabic RTL and English LTR with long headings, mixed Latin technology names, email addresses, and code tokens.
- Ensure each modal can be used with a keyboard, closes with Escape, restores focus, and exposes an accessible name and description.
- Re-run automated checks after content or interface changes; axe does not replace manual inspection.

### SEO and discoverability
- Keep one descriptive page title, one primary H1, a unique meta description, canonical URL, and consistent Open Graph/Twitter metadata.
- Validate structured data against visible, verified facts.
- Verify sitemap URLs, robots directives, canonical host, and language mappings against the actual site configuration.
- Use descriptive alt text for informative images; decorative images should have empty alt text.

### Security and privacy
- Review actual response headers, not only configuration files. Keep a restrictive CSP and test all required script, font, image, API, and analytics origins.
- Verify secrets remain server-side and never appear in client bundles, source maps, or public API responses.
- Confirm row-level security, server-side validation, rate limits, honeypot behavior, and graceful fallback where backend services are enabled.
- Explain analytics, contact-form storage, retention, and user rights accurately in the privacy notice.

### Storytelling and maintainability
- Describe projects with a clear problem, personal role, constraints, implementation, verified result, stack, and source/demo links.
- Separate individual contributions from team contributions.
- Add concrete proof points only when substantiated.
- Keep “currently learning” and student status transparent.
- Prefer repeatable CI checks for HTML validation, JavaScript syntax, missing local assets, structured-data parsing, link targets, service-worker precache references, and accessibility smoke tests.

## Current acceptance evidence still required

For the active improvement pass, record a new baseline and final result set, including screenshots, audit-script output, three Lighthouse Mobile runs with the median, axe-core results, browser console/network logs, certificate interaction tests, and the complete dark/light × Arabic/English desktop/mobile matrix. Do not substitute historical values for fresh measurements.

## Reference standards

- Core Web Vitals: https://web.dev/articles/vitals
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Google Search Essentials: https://developers.google.com/search/docs/essentials
- Google SEO Starter Guide: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Google Image SEO: https://developers.google.com/search/docs/appearance/google-images
- OWASP Secure Headers: https://secure-headers-project.owasp.org/response-headers/


## Current branch note (2026-12-22)
This historical report does not certify the active Preview. Fresh browser checks on the active branch have verified the 16 mapped credential preview images, the zoom/fit modal behavior, and keyboard Escape/focus restoration. The requested 390×844 viewport could not be enforced by the available browser runner, and the full audit/Lighthouse/axe suite remains NOT RUN because the required audit script and browser credits are unavailable. See the current execution log in `docs/content-and-visual-polish-plan.md` for the precise evidence and blockers.
