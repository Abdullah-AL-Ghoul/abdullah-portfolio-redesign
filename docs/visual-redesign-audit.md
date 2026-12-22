# Portfolio Visual Design Notes — Historical Record

**Record date:** 2026-12-20  
**Applicability:** Historical design decisions from an earlier portfolio iteration. This document is not a current QA report and does not certify the current work branch or any deployed site.

## Design decisions recorded

1. A dark graphite theme and a light editorial theme were designed as the two primary visual modes.
2. The current owner-approved positioning for this iteration is Front-End Developer / Computer Science Student, with AI Engineering described as a learning focus. Project-specific full-stack descriptions remain limited to the relevant projects.
3. The hero and profile layout was refined without replacing the existing portfolio with an unrelated template.
4. The visual system uses Sora, Inter, Cairo, and JetBrains Mono as its intended font families. Their current delivery strategy is subject to the separate local-font task.
5. The credential gallery remains a dedicated section with a show-all disclosure; duplicate credential milestones in the timeline are not required.
6. The previous redesign removed Quick Highlights, category filters, and repeated project headings. These removed features must not be reintroduced without owner approval.
7. Arabic RTL and English LTR are both required, as are dark and light themes.

## Current QA status

No current-branch screenshot matrix, Lighthouse result, axe result, browser-console report, or network audit is asserted by this historical document. Those results must be produced from the active work branch and recorded with their actual tool versions, commands, and evidence artifacts.

## Review requirements

- Capture full-page screenshots in both themes and both languages at desktop and mobile widths.
- Inspect the hero image boundary at 1440px, 1920px, and 390px.
- Check the project cards to ensure only deployed projects show real live domains.
- Check credential images at full resolution, with correct mapping, zoom, keyboard operation, focus restoration, and download behavior.
- Test responsive overflow, image loading, bilingual text rendering, contrast, and interactive focus states.
- Report automated accessibility checks together with manual checks; do not claim full WCAG conformance from axe results alone.
- Do not claim a page is live, deployed, or production-ready without verifying its actual deployment state.

## Release boundary

This repository is maintained independently from the previously published portfolio. All review work must remain on the explicitly designated feature branch. Production changes require the owner's separate written authorization.


## Current branch note (2026-12-22)
The current feature branch uses the owner's updated professional positioning (Front-End Developer / Computer Science Student; AI Engineering is a learning focus). This supersedes the earlier hero wording above for the current Preview. The document remains a historical design record, not a QA certification.
