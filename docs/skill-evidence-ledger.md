# Technologies & Skills — Evidence Ledger

**Repository under review:** `Abdullah-AL-Ghoul/abdullah-portfolio-redesign`  
**Scope:** Evidence review of the technologies currently listed in the portfolio skills section after the approved NEXORA additions.  
**Important:** A repository or dependency reference proves that the project includes the technology; it does not, by itself, prove employment history, proficiency level, or every claim about depth of use.

| Skill | Evidence repository / project | Exact evidence path | Status / interpretation |
|---|---|---|---|
| HTML5 | Personal portfolio | `index.html` | Verified as used in this portfolio source. |
| CSS3 | Personal portfolio | `styles.css` | Verified as used in this portfolio source. |
| JavaScript | Personal portfolio | `script.js` | Verified as used in this portfolio source. |
| React | AL-Azhar IT Hub | `package.json`, `src/App.jsx` | Verified dependency and application source. |
| Next.js | NEXORA | `package.json`, `app/layout.tsx`, `app/api/checkout/route.ts` | Verified dependency and App Router code. |
| TypeScript | NEXORA | `package.json`, `tsconfig.json`, `.ts/.tsx` application files | Verified language tooling and source files. |
| Vite | AL-Azhar IT Hub | `package.json` scripts and `vite` dependency | Verified build/dev tooling. |
| Tailwind CSS | AL-Azhar IT Hub | `package.json`, `postcss.config.js` | Verified dependency/configuration in the app project. |
| Python | LinkedIn MCP Server | `pyproject.toml`, `linkedin_mcp_server/__main__.py` | Verified Python project and source package. |
| Node.js | NEXORA | `package.json` scripts, Next.js server routes under `app/api/` | Supported by the Node-based Next.js application; do not claim a specific Node version unless separately pinned by project configuration. |
| REST APIs | NEXORA | `app/api/checkout/route.ts`, `app/api/webhooks/stripe/route.ts` | Verified server API route implementations. |
| Supabase | AL-Azhar IT Hub / FlowCRM | `package.json`, `src/services/supabase.js`, `supabase/functions/` | Verified client/server integration paths. |
| PostgreSQL | NEXORA | `prisma/schema.prisma` datasource provider, `package.json` dependencies `pg` and `@prisma/adapter-pg` | Verified database/driver configuration. |
| Prisma | NEXORA | `package.json`, `prisma/schema.prisma`, `lib/db.ts` | Verified ORM dependency, schema, and client setup. |
| Stripe | NEXORA | `package.json`, `app/api/checkout/route.ts`, `app/api/webhooks/stripe/route.ts` | Verified SDK dependency and checkout/webhook routes. |
| Claude API | FlowCRM | `supabase/functions/_shared/providerAdapter.ts` | Verified Anthropic provider request path and Messages API URL. |
| Prompt Design | FlowCRM | `supabase/functions/_shared/prompts.ts`, `src/features/ai/prompts/promptTemplates.ts` | Verified prompt template source and usage path. |
| AI Workflows | FlowCRM | `src/features/ai/services/flowAIService.ts`, `supabase/functions/_shared/*Engine.ts` | Verified AI workflow/service orchestration code. |
| TCP/IP & Subnetting | No independent technical artifact located in reviewed repositories | Portfolio project copy only is not independent technical evidence | Owner evidence required (diagram, addressing plan, lab file, or repository path). |
| VLAN & Routing | No independent technical artifact located in reviewed repositories | Portfolio project copy only is not independent technical evidence | Owner evidence required (Packet Tracer/GNS3 project or configuration). |
| DHCP / DNS / NAT | No independent technical artifact located in reviewed repositories | Portfolio project copy only is not independent technical evidence | Owner evidence required (lab file/configuration or documented test). |
| MikroTik | No implementation/configuration artifact located in reviewed repositories | None located | Owner evidence required (sanitized configuration, lab, or project path). |
| TP-Link | No implementation/configuration artifact located in reviewed repositories | None located | Owner evidence required (sanitized configuration, lab, or project path). |
| Windows Support | WinPulse Studio DFIR | `core/WinPulseCore.cs`, `lib/SystemTelemetry.ps1`, `lib/ReliabilityAndBench.ps1`, `lib/DeepCleanDFIR.ps1` | Related evidence for Windows diagnostics/maintenance tooling; it does not independently prove a history of providing end-user support. Owner confirmation is required before keeping the broader “Windows Support” label. |
| Java · OOP | No Java source/project artifact located in reviewed repositories | None located | Owner evidence required (course project, source repository, or submitted assignment). |
| C | No C source/project artifact located in reviewed repositories | None located | Owner evidence required (course project, source repository, or submitted assignment). |
| Git | Personal portfolio and project repositories | Repository commit history and versioned source trees | Supported by the maintained Git histories; this is evidence of repository use, not a proficiency rating. |
| GitHub | User-owned repositories | Repository metadata, pull/commit history, and source trees | Verified platform use. |
| Vercel | Personal portfolio | `vercel.json` and the separately configured Vercel project | Verified deployment configuration/use. |
| VS Code | No project-level evidence located | None located | Owner evidence or decision required; editor preference is not normally provable from source code. |

## AI API labels intentionally hidden pending display approval

Code evidence was found, but the portfolio labels remain hidden in accordance with the owner's explicit display restriction. Evidence alone does not authorize re-adding the labels.

| Hidden label | Evidence | Current display decision |
|---|---|---|
| Gemini API | DOCORA: `src/lib/ai/gemini-client.ts` calls the Google Generative Language API; FlowCRM: `supabase/functions/_shared/providerAdapter.ts` | Keep hidden until Abdullah explicitly approves displaying it. |
| OpenAI API | FlowCRM: `supabase/functions/_shared/providerAdapter.ts` contains the OpenAI request endpoint and provider branch. | Keep hidden until Abdullah explicitly approves displaying it. |

## Evidence limitations

- This ledger inventories source-level evidence only. It does not independently establish project ownership contributions, production usage, commercial use, employment, or skill proficiency.
- Skills marked “Owner evidence required” remain in the portfolio temporarily; they have not been deleted or relabeled.
- The user may provide a source repository, sanitized configuration, lab file, coursework artifact, or other direct evidence for each pending item.
