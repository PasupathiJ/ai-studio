# AI Studio Platform
## Master product requirements, design & architecture

**Version 1.0 — Proposed baseline | 13 December 2026**

Personal Studio · Venture Studio · Trade OS

**Product vision.** Build a private, project-centric AI operating environment that transforms ideas into traceable intellectual assets, helps evaluate business opportunities from evidence through implementation, and reinforces trading discipline through precommitted rules and accountable decision-making.

| Product | Core job | Principal deliverable |
| --- | --- | --- |
| Personal Studio | Think, research, design, learn, create and publish | Verified knowledge package and reusable artifacts |
| Venture Studio | Assess a problem in a defined geography and develop a viable product or service | Evidence-backed venture dossier and investment/board materials |
| Trade OS | Follow a defined trading process before, during and after trades | Validated trade plan, deviation alerts, journal and process score |

**Architecture baseline:** Mac Studio, Next.js, FastAPI, Hermes, LangGraph, Agent Skills, MCP, PostgreSQL and GitHub/Linear. Own the UX and data; agent runtimes are replaceable. OpenClaw is optional. Start with a modular monolith, not three independent platforms.

**Release strategy:** Personal Studio first (one complete vertical slice), Trade OS as the first domain application after the foundation, then Venture Studio. Full media/publishing and advanced domain features can follow incrementally. Trade OS begins read-only and advisory; no live execution or autonomous public publishing is in scope for v1.

**Document status:** requirements are proposed, not implemented. Priorities: M = must for the indicated release; S = should; L = later. Acceptance criteria are testable targets, not achieved results. Technology versions, user-approved trading policies, jurisdiction-specific business assumptions and deployment capacity must be validated before implementation.

## Reading map

| Sections | Subject |
| --- | --- |
| 01–03 | Product scope, interaction design, shared foundation |
| 04–07 | Personal Studio research, artifacts, media and publishing |
| 08–11 | Venture Studio discovery, viability, solution and launch dossier |
| 12–16 | Trade OS constitution, validation, monitoring, reconciliation and safety |
| 17–20 | Architecture, deployment, data model and interfaces |
| 21–24 | Technology stack, security, quality and engineering roadmap |
| 25–26 | Decisions, open questions and references |

<!-- pagebreak -->
# 01 / Product strategy & scope

## Product outcomes and boundaries

| Objective | Measure / proposed initial target |
| --- | --- |
| Reuse intellectual work | One approved knowledge package supports report and deck without re-research; >=95% of factual claims in external artifacts have evidence or explicit assumption tags. |
| Preserve project continuity | Reopen project and resume an interrupted run after service restart without losing evidence or approvals. |
| Improve venture decisions | Every scored opportunity has sources, explicit assumptions, sensitivity ranges and a documented proceed/pivot/stop decision. |
| Improve trading discipline | Track plan coverage, policy adherence and deviation resolution separately from profit and loss. Establish a baseline from the first 20 completed plans before setting improvement goals. |
| Control cost and risk | Per-run budgets, stop/cancel controls and approval for external side effects; no autonomous real-money execution. |

## Target users and roles

Single owner initially; roles are logical permissions even if held by one person. Owner configures policies and approves external actions; researcher/creator can generate drafts; reviewer approves artifacts; trade supervisor can review alerts and record decisions; administrator manages credentials and infrastructure. Future collaborators require tenant isolation and role-based authorization before access.

## Release boundaries

| Release | In scope | Explicit exclusions |
| --- | --- | --- |
| R0 / foundation | Projects, chat, agent adapter, run events, evidence, artifact versions | Employer systems, multi-tenant SaaS, native iOS |
| R1 / Personal core | Brainstorm, research, report, deck, architecture, learning | Unrestricted computer use; autonomous publishing |
| R2 / Trade OS | Constitution, plan validation, read-only broker ingestion, journal and alerts | Order placement/modification/cancellation; signal generation |
| R3 / Venture | Geography research, market and competition, solution, economics, product dossier | Autonomous spending, contracts, outreach or investment decisions |
| R4 / media + publishing | Podcast, video, newsletter, publishing drafts and approved distribution | Scraping around platform restrictions; synthetic impersonation |
| R5 / extensions | Advanced workflows and collaboration, separately approved paper simulation | Live trading requires a new safety design and explicit scope decision |

**Non-goals:** replace a financial advisor, broker, market-data terminal, legal professional or accounting system; guarantee business profitability or trading returns; automate public-facing actions without consent. Linear is for engineering issues, not the application’s project or trade database.

<!-- pagebreak -->
# 02 / UX & interaction design

## Information architecture

Navigation: Home → Personal / Venture / Trade → Projects → Workspace. Global pages: knowledge library, artifacts, runs, approvals, schedules, skill registry, settings. Trade OS has a distinct account-scoped workspace, and its data never enters content-publishing contexts by default.

| View | Primary components and behavior |
| --- | --- |
| Home | Active projects, pending approvals, failed runs, budgets; Trade OS risk status appears only in authenticated trade context. |
| Project workspace | Left: project tree and history. Center: chat, structured editor, workflow timeline. Right: sources, preview, cost and approval. |
| Research | Question, scope, sources, claim ledger, contradiction view and editable synthesis. |
| Venture | Stage-gated opportunity board, evidence, competitor matrix, model assumptions, gate memo and deliverable checklist. |
| Trade OS | Morning checklist, plan ticket, rule results, open positions/orders, alerts, reconciliation and journal. |
| Media | Script/storyboard, asset browser, audio/video preview, render jobs, captions and review. |
| Approval inbox | Exact action, version/hash, destination, cost, policy results, expiration, approve/reject/revise. |
| Settings | Provider profiles, budget, consent, notification channels, integrations, credentials status, backup. |

## Interaction requirements

| ID | Requirement / acceptance criterion | Priority |
| --- | --- | --- |
| UX-01 | Responsive PWA, keyboard navigation and readable mobile views; complete chat and approval on phone browser. | M/R0 |
| UX-02 | Streaming response and tool progress with reconnect; refresh restores run state without duplicate job creation. | M/R0 |
| UX-03 | Select artifact version, compare changes, edit source, download and regenerate; original remains available. | M/R1 |
| UX-04 | Display source freshness, claim support, uncertainty and generated vs. verified labels; clicking a citation opens its record. | M/R1 |
| UX-05 | Every long job shows queued/running/paused/failed/completed status and cancel control; canceled jobs cannot publish. | M/R0 |
| UX-06 | Trade alert severity, event time, data status, rule and remediation are visible without relying on color alone. | M/R2 |
| UX-07 | Workflow visual editor with node validation and dry run; generated graph version is pinned to each run. | L/R5 |

Design system: neutral professional palette, high contrast, consistent spacing, accessible labels and focus states. Treat generated HTML as untrusted: preview in isolated iframe without access to app cookies or local services.

<!-- pagebreak -->
# 03 / Shared platform requirements

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| PL-01 | Create/archive projects with goal, domain, scope, tags and owner; archived projects are read-only until restored. | M/R0 |
| PL-02 | Persistent conversation and project state independent of Hermes; switch adapter without losing history. | M/R0 |
| PL-03 | Intent router chooses exploration vs. versioned workflow; user can override route before start. | M/R0 |
| PL-04 | Register Agent Skills with ID, version, description, tool permissions and source commit; unreviewed skills cannot execute. | M/R1 |
| PL-05 | Run registry persists inputs, graph version, model, skill versions, attempts, budgets and output IDs. | M/R0 |
| PL-06 | LangGraph durable checkpoints and human interrupts; resume a paused graph only with the intended approval. | M/R1 |
| PL-07 | Store artifact bytes separately from metadata; immutable version, SHA-256, source IDs and preview/download. | M/R0 |
| PL-08 | Project knowledge search with source provenance; scoped full-text retrieval first, embeddings later. | M/R1 |
| PL-09 | Tool adapter supports typed schema, timeout, bounded retry, permissions, audit, redacted errors. | M/R0 |
| PL-10 | Approval token binds exact action payload and content hash; any change invalidates approval. | M/R1 |
| PL-11 | Budget controls for tokens, time, calls, storage and parallel jobs; excessive jobs stop or await explicit budget extension. | M/R1 |
| PL-12 | Export project manifest and artifacts; import validates checksums and does not execute embedded scripts. | S/R1 |
| PL-13 | Central schedules own timezone, next run and dedupe key; missed runs are surfaced rather than silently replayed. | S/R4 |
| PL-14 | Agent can propose new skill versions, but only reviewed, tested versions can be promoted; rollback available. | S/R4 |
| PL-15 | Domain policies enforce project/account scope server-side; no shared trade credentials or content write privileges in generic agent context. | M/R2 |

## Shared skill contract

Skill manifest: name, description, version, domain, input/output schemas, required capabilities, estimated resource class, approval class, references, tests and entry point (if executable). Use portable SKILL.md plus a platform manifest. Execution permissions are stored in trusted configuration, never inferred from skill prose. A tool may be native Python, a Node CLI or an MCP service; the orchestrator consumes the same typed capability interface.

<!-- pagebreak -->
# 04 / Personal Studio — thinking & research

**Job to be done:** take a question, problem, existing document or topic and produce an evidence-backed, reusable package. Provide executive, technical and beginner modes. Let the owner explicitly choose whether the work is exploratory, private or intended for publication.

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| PS-01 | Capture idea/problem, audience, objective, constraints and success criteria; allow edit and approve scope. | M/R1 |
| PS-02 | Generate divergent alternatives, assumptions, decision criteria and trade-offs; preserve rejected alternatives. | M/R1 |
| PS-03 | Produce research plan with subquestions, time window, source priorities, geography and budget; user can approve/edit. | M/R1 |
| PS-04 | Search public web and uploaded documents, normalize URLs, dedupe and record retrieval dates; failed sources are visible. | M/R1 |
| PS-05 | Extract text, tables and relevant passages; preserve source location and access limitations. | M/R1 |
| PS-06 | Create a claim ledger linking facts to evidence, distinguishing inference, opinion and assumption; unsupported material claims flagged. | M/R1 |
| PS-07 | Cross-check contradictions and source recency; mark unresolved conflicting evidence rather than inventing resolution. | M/R1 |
| PS-08 | Produce editable synthesis, bibliography and evidence coverage report; regenerate selected sections only. | M/R1 |
| PS-09 | Track recurring topics and RSS feeds; dedupe across editions and show what changed since prior edition. | S/R4 |
| PS-10 | Save user notes, reading highlights and prior approved knowledge packages with retrieval permissions and tags. | S/R1 |

## Workflow: question → verified knowledge

Intake → outline research plan → approval → parallel retrieval → normalize/extract → claims & contradictions → synthesis → verification → approval → versioned knowledge package. If retrieval fails, preserve partial findings and ask for scope or source change. If evidence changes, mark dependent artifacts stale rather than overwrite automatically.

## Required deliverable

A knowledge package includes project ID, brief, audience, scope, claim IDs, source references, assumptions, unresolved questions, glossary, decisions, data tables and visual assets. Approved packages are immutable snapshots. All document, venture and media generation stages consume a specified version; private notes and broker data are not exported implicitly.

<!-- pagebreak -->
# 05 / Personal Studio — architecture, documents & learning

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| PS-11 | Generate solution design from requirements: context, components, integrations, data, security, NFRs, alternatives and ADRs; link claims and requirement IDs. | M/R1 |
| PS-12 | Generate editable Mermaid/D2 and C4 source with SVG/PNG previews; syntax/render errors block approval. | M/R1 |
| PS-13 | Create DOCX/PDF/HTML reports from a common structured outline and selected template; citations render and files open. | M/R1 |
| PS-14 | Create editable PPTX with narrative, diagrams, speaker notes and sources; render review flags overflow or clipping. | M/R1 |
| PS-15 | Generate browser presentations (Slidev or HTML), navigable and previewed in a sandbox; include offline export where practical. | S/R1 |
| PS-16 | Create concept explanations at beginner, engineering or executive depth; include analogy, examples and limitations. | S/R1 |
| PS-17 | Generate tutorials, executable samples and exercises; run code in isolated test environment and clearly flag untested code. | S/R1 |
| PS-18 | Build interactive visual simulations using validated inputs, accessible labels and no unrestricted network access. | L/R5 |
| PS-19 | Support user-owned templates for design system, fonts, audience, branding and citation format; pin template version. | S/R1 |
| PS-20 | Export traceability matrix for requirements, diagrams and architecture decisions; stale dependencies visible. | S/R1 |

## Reference workflow: topic to architecture review

Research package → requirements baseline → alternative designs → ADRs → C4 and sequence diagrams → reviewable design document → executive narrative → editable deck and HTML walkthrough → render QA → user approval. Design is editable as text/code, not only raster images.

**Acceptance scenario:** research an unfamiliar enterprise AI protocol, approve evidence, create a report and ten-slide deck, modify one architecture decision and regenerate only affected assets. Reopen after restart and confirm the old and new versions, citations and approvals are intact.

## Quality gates

Content: no fabricated citations; distinguish measured results from proposals. Visual: render each slide/page, validate typography, clipped labels, dimensions and readability. Code: syntax check and scoped tests. Accessibility: alternate text or descriptive captions, logical heading order and usable contrast. Export includes provenance and version manifest.

<!-- pagebreak -->
# 06 / Personal Studio — media production

Media is a production workflow, not a single generative model call. Prioritize technical explainers and authentic expert contributions. Use local programmatic rendering first; optional generative footage is a separate cost/rights-controlled job.

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| PS-21 | Transform approved knowledge into a solo or two-host podcast script with distinct voices, intended duration and source links. | M/R4 |
| PS-22 | Generate narration locally or via approved provider; support pronunciation dictionary, line-level rerender and consented voice profiles. | M/R4 |
| PS-23 | Mix audio, normalize loudness, add licensed intro/outro and export MP3 plus transcript and show notes; inspect duration/peaks. | M/R4 |
| PS-24 | Generate YouTube script, storyboard, scene durations, visual assets, title, description, chapters and thumbnail brief. | M/R4 |
| PS-25 | Render programmatic 1080p explainer using HTML animation or Manim, synchronize narration and captions; output MP4/SRT. | M/R4 |
| PS-26 | Ingest user screen recordings or presenter clips; produce reviewed edits without modifying originals. | S/R4 |
| PS-27 | Create vertical Shorts from approved segments, adapt framing and captions; preview each independently. | S/R4 |
| PS-28 | Optional image/video generation with explicit provider, asset-license record, cost limit and synthetic-content labels. | L/R5 |
| PS-29 | Media project timeline tracks source script, voice, scene and render versions; edits invalidate only downstream assets. | S/R4 |
| PS-30 | Export publishing package with thumbnails, metadata, captions, transcripts and attribution; no publication during render. | M/R4 |

## Production sequence

Knowledge package → audience & angle → script approval → speech synthesis → timed storyboard → scene rendering → FFmpeg assembly → caption alignment → technical/editorial QA → preview → export. Use checkpointed scene jobs and content-hash caches. Failed scene can be retried independently. Never synthesize a real person's voice without documented rights and consent.

**Media acceptance:** one reviewed five-minute technical explainer and a two-host audio episode share the same approved evidence; each has playable output, transcript, correctly synchronized captions where applicable, source notes and no unsupported factual claims introduced in adaptation.

<!-- pagebreak -->
# 07 / Personal Studio — editorial, publishing & analytics

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| PS-31 | Produce articles, newsletter issues, social drafts and tutorials from one knowledge snapshot; channel-specific voice and length. | M/R4 |
| PS-32 | Newsletter workflow includes topic selection, source dates, original analysis, HTML/plain-text preview and unsubscribe-compatible platform delivery. | M/R4 |
| PS-33 | Create Ghost draft via scoped Admin API; record remote ID and link; approval required to publish/send. | M/R4 |
| PS-34 | Export Medium-compatible article with canonical original URL and attribution; manual import/review/publish is default. | M/R4 |
| PS-35 | Upload YouTube video as private where supported; verify remote ID, caption/metadata status; separate approval for public visibility. | S/R4 |
| PS-36 | Prepare podcast RSS metadata, episode art and enclosure; publish to chosen host only after approval and feed validation. | S/R4 |
| PS-37 | Publishing calendar with channel, timezone, approved version, scheduled time and cancellation; duplicate sends prevented by idempotency key. | S/R4 |
| PS-38 | Track public URL, channel state, response/error, last sync and external edits; ambiguous status reconciled before retry. | M/R4 |
| PS-39 | Retrieve authorized engagement metrics and feedback; compare against content goals without guaranteeing monetization or reach. | S/R4 |
| PS-40 | Privacy, copyright, disclosure, attribution and employer-confidentiality checklist blocks public action when incomplete. | M/R4 |

## Distribution model

Ghost is the owned blog/newsletter candidate. Medium is a distribution channel via manual import (no assumed new publishing token); YouTube uses authorized API upload; podcast directories ingest an RSS feed after initial registration. LinkedIn/DEV/Hashnode adapters are optional and subject to current access and policy. Subscriber data stays in the newsletter platform unless explicitly needed; consent, unsubscribe and applicable laws are handled by the publishing setup.

A shared publishing registry stores destination, artifact hash, approval ID, remote draft ID, visibility, canonical URL and policy snapshot. Private production remains isolated from public services. Review platform policies and AI disclosure requirements before launch; do not bypass access restrictions or claim automated posting is supported where it is not.

<!-- pagebreak -->
# 08 / Venture Studio — opportunity discovery

**Purpose:** start with a problem statement in a specific geography, develop defensible understanding, identify solution options and evaluate whether a business should be pursued. The outcome may be proceed, pivot, research more or stop. Venture Studio is a consumer of Personal Studio research, architecture and artifact capabilities, not a second agent platform.

## Venture stage gates

G0: scope approved → G1: problem evidence sufficient → G2: market/competition validated → G3: solution and economics reviewed → G4: MVP and validation plan approved → G5: investment/board package approved. Each gate records assumptions, reviewer decision, reason, source snapshot and next actions. No forced pass; owner can return to an earlier stage.

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| VS-01 | Capture problem, geography, customer type, industry, budget, time horizon and founder constraints; create venture project. | M/R3 |
| VS-02 | Identify stakeholders, jobs-to-be-done, pain severity, frequency and current alternatives; separate evidence from hypothesized pain. | M/R3 |
| VS-03 | Research geography-specific market, customer behavior, regulations and local infrastructure; cite primary sources and dates. | M/R3 |
| VS-04 | Create customer personas and segments with explicit assumptions; no fabricated interviews or customer quotations. | M/R3 |
| VS-05 | Generate discovery interview questions and experiment plans; store actual user-supplied interview notes and consent status. | M/R3 |
| VS-06 | Capture primary/secondary evidence, methodology, reliability, contradictions and gaps; assess evidence sufficiency at G1. | M/R3 |
| VS-07 | Maintain opportunity portfolio with decision status, confidence, assumptions, evidence freshness and comparable score breakdown. | S/R3 |
| VS-08 | Produce problem brief with affected segment, measurable problem hypothesis and alternative non-product interventions. | M/R3 |

**Example input:** “Assess an AI-assisted claims operations product for mid-sized insurers in a specified US state.” The system must research the defined scope, not silently generalize national statistics or make unsupported customer claims.

<!-- pagebreak -->
# 09 / Venture Studio — market, competition & differentiation

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| VS-09 | Estimate TAM/SAM/SOM with geography, customer segment, period, currency, source and formula. Compare top-down and bottom-up when data exists. | M/R3 |
| VS-10 | Define competitor set including direct, indirect and status quo; document coverage, date and search terms. | M/R3 |
| VS-11 | Compare features, target segments, pricing, distribution, strengths, weaknesses and proof points; mark unknowns, not guessed prices. | M/R3 |
| VS-12 | Produce SWOT and relevant PESTLE/Porter analysis tied to evidence; separate internal capabilities from external forces. | M/R3 |
| VS-13 | Identify USP hypotheses and defensibility; map each to customer pain, competitor gap and testable differentiation. | M/R3 |
| VS-14 | Score opportunities on problem severity, accessibility, willingness to pay, feasibility, competition and risk; user owns weights. | S/R3 |
| VS-15 | Evaluate go-to-market channels, buyer decision process, sales cycle and adoption barriers with assumptions. | M/R3 |
| VS-16 | Assess applicable regulation, privacy, IP, procurement and operational constraints; flag legal questions for qualified review. | M/R3 |

## Market model design

TAM = eligible total market units × annual value per unit. SAM = eligible reachable segment × annual value. SOM = realistic obtainable accounts × annual value, constrained by channel capacity, conversion, delivery capacity and time. Avoid multiplying incompatible survey estimates or counting the same customers twice. Use low/base/high ranges; identify sensitivity to adoption, price, retention and customer count. Record currency and FX date for cross-country comparisons.

## Competitive evidence matrix

Each observation is a row: competitor ID, geography, segment, capability, source URL, retrieval date, evidence quote/location, confidence and reviewer status. A snapshot supports an investor deck; later evidence produces a new version. If only global data exists, disclose the proxy and avoid treating it as local evidence.

## Decision at G2

Market model reconciles formulas and units; competitor evidence is reviewable; USP is framed as a hypothesis with a validation plan. A weighted score is a decision aid, not objective truth. Display evidence gaps beside the score and preserve alternative weights.

<!-- pagebreak -->
# 10 / Venture Studio — solution & commercial viability

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| VS-17 | Generate multiple solution concepts, including manual/service alternatives; compare cost, benefit, speed, risk and feasibility. | M/R3 |
| VS-18 | Define product vision, personas, jobs, value proposition, customer journey, feature scope and non-goals. | M/R3 |
| VS-19 | Develop business model options (subscription, usage, services, licensing) with explicit pricing assumptions and test plan. | M/R3 |
| VS-20 | Build editable unit economics: revenue, COGS, gross margin, CAC, retention, LTV assumptions, payback and operating costs. | M/R3 |
| VS-21 | Produce monthly cash-flow and runway scenarios; model startup cost, hiring, infrastructure, marketing, revenue timing and downside case. | M/R3 |
| VS-22 | Produce risk register with probability/impact rationale, mitigations, owner, trigger and residual risk; allow stop criteria. | M/R3 |
| VS-23 | Plan validation experiments with hypothesis, method, sample, success threshold, cost, duration and decision rule. | M/R3 |
| VS-24 | Generate commercial roadmap and acquisition experiments; track actual vs. modeled metrics without autonomous spend or outreach. | S/R3 |

## Financial model contract

Use deterministic calculations (Python Decimal or a spreadsheet model), versioned inputs and test fixtures. Monthly revenue = paying accounts × realized price (adjust for discounts and usage). Gross margin = (revenue − direct COGS) / revenue when revenue > 0. Simple CAC = acquisition spend / new customers; show undefined when zero. LTV estimates disclose retention model, time horizon and margins; do not extrapolate infinite value from absent churn data. Closing cash = opening cash + receipts − disbursements. Runway is scenario-based and must flag the month cash turns negative. Distinguish cash and accrual metrics. No fabricated customer counts, commitments or actuals.

G3 acceptance: one editable, auditable scenario model, sensitivity table, cost and revenue assumptions with sources, risk register, solution trade-off matrix and decision memo. Owner reviews plausibility before funding or development commitments. The tool provides planning analysis, not a guarantee of returns or legal/tax advice.

<!-- pagebreak -->
# 11 / Venture Studio — product design & investment dossier

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| VS-25 | Generate PRD with requirement IDs, priority, acceptance criteria, personas, exclusions, NFRs and success metrics. | M/R3 |
| VS-26 | Generate solution architecture, system context, component/data flows, deployment, security and ADRs; map to requirements. | M/R3 |
| VS-27 | Produce user journeys and wireframes, API/data contracts, prototypes or code skeletons; untested assets explicitly labeled. | S/R3 |
| VS-28 | Generate implementation plan with dependencies, release gates, effort assumptions, cost ranges and risk mitigation. | M/R3 |
| VS-29 | Convert approved roadmap to Linear-ready backlog with issue titles, parent milestone, acceptance criteria and dependencies; no issue creation without approval. | M/R3 |
| VS-30 | Generate investor pitch (problem, solution, market, traction, economics, moat, team, ask, use of funds); unverified traction clearly labeled. | M/R3 |
| VS-31 | Generate board presentation and decision memo including alternatives, risks, metrics, required approvals and next milestones. | M/R3 |
| VS-32 | Produce supporting dossier: market sources, competitor matrix, model workbook/data, assumptions, architecture and validation plan. | M/R3 |
| VS-33 | Track post-launch experiments and product metrics; refresh gate recommendations on new evidence, preserve historical decisions. | L/R5 |

## Venture UX and outputs

Opportunity dashboard shows stage, gate status, top assumptions, competing solutions, model sensitivity, next experiment and source recency. A deliverables panel previews PRD, design, architecture, implementation plan, pitch deck, board deck and downloadable analysis package. Review tabs link statements back to the market and evidence ledger. The owner decides whether to pursue the opportunity, not the agent.

**End-to-end acceptance:** input a real problem and geography; approve discovery scope; produce an evidence-backed market estimate, competitor matrix, SWOT, USP and validation plan; choose one solution; create economics scenarios, PRD, architecture, implementation backlog, investor pitch and board presentation. Change one key market assumption and observe which outputs become stale. A rejected gate must not create Linear issues or public artifacts.

<!-- pagebreak -->
# 12 / Trade OS — mission & trading constitution

**Mission:** eliminate avoidable process deviations, not generate more trade ideas. The user remains the trader. Trade OS serves as a coach and supervisor, applying user-authored rules consistently, monitoring deviations and producing a journal. It does not infer a strategy from profit/loss or change limits to accommodate a trade.

## Authority levels

| Level | Scope |
| --- | --- |
| 0 | Manual plan, journal and historical replay. |
| 1 | Read-only broker ingestion and account reconciliation. |
| 2 | Pre-trade coach: validate plan, explain rule results, flag missing information. |
| 3 | Supervisor: monitor actual positions/orders, alerts, risk and discipline score; no broker write. |
| 4 | Separately scoped paper-only assisted execution, with explicit order approval and new controls. Not v1. |
| 5 | Any live order action or autonomous trading requires new product/safety approval; not designed as an active v1 feature. |

## Trading Constitution and playbooks

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| TR-01 | Configure signed, versioned constitution with risk caps, permitted instruments, concentration, margin buffer, drawdown and mandatory exit/management rules. No active policy until approved. | M/R2 |
| TR-02 | Configure strategy playbooks (growth/momentum, episodic pivots, wheel, LEAPS/PMCC, spreads, futures if enabled); each has entry, invalidation, sizing, management and exit criteria. | M/R2 |
| TR-03 | Define account-specific policies, time windows, scheduled-event restrictions, data freshness and emergency escalation. | M/R2 |
| TR-04 | Version rules with effective date, approver, reason and tests; historical decisions use their original rule version. | M/R2 |
| TR-05 | Hard violations cannot be overridden in a validation run; soft exceptions require explicit reason and log. Policy changes are prospective, never backdated. | M/R2 |
| TR-06 | Daily session checklist: review exposure, upcoming events, open stops, risk budget and system connectivity; incomplete checklist flagged. | M/R2 |

No actual risk limits are assumed. Existing user playbooks can be imported as drafts; require review of every parameter before activation. Example strategies are supported by configuration only and do not constitute investment recommendations.

<!-- pagebreak -->
# 13 / Trade OS — pre-trade control & sizing

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| TR-07 | Create a user-initiated plan with account, contract ID, strategy, direction, intended entry, quantity, stop/invalidation, target, time horizon, thesis and management triggers. | M/R2 |
| TR-08 | Fetch account equity, current positions, margin and price freshness; unavailable or stale mandatory fields return UNKNOWN, never PASS. | M/R2 |
| TR-09 | Deterministic risk engine evaluates planned loss, aggregate open risk, exposure, concentration and margin policy; returns rule-by-rule results and evidence timestamp. | M/R2 |
| TR-10 | Calculate maximum quantity subject to user-approved limits, multiplier, fees, slippage allowance, lot size and portfolio capacity; round down and show inputs. | M/R2 |
| TR-11 | Evaluate options and futures with contract multiplier, assignment/expiry, spread legs, scenario loss, liquidity and margin uncertainty; unsupported strategies return UNKNOWN. | M/R2 |
| TR-12 | Show plan validation result PASS/WARN/FAIL/UNKNOWN and required remediation; no green approval for missing mandatory data or hard violation. | M/R2 |
| TR-13 | User acknowledges compliant plan or soft exception before marking intended execution. Record timestamp and frozen plan/policy version. | M/R2 |
| TR-14 | Detect observed orders/fills without valid matching plan, mismatched quantity, entry drift and missing protection; alert and journal. | M/R2 |

## Deterministic sizing design (illustrative formulas)

For a simple linear instrument: per-unit planned risk = |entry − stop| × contract multiplier + per-unit fee/slippage reserve. Maximum quantity = floor(available risk budget / per-unit planned risk), then round down to valid lot increment and cap by exposure, liquidity and margin constraints. If stop distance or mandatory data is zero/invalid, return UNKNOWN or FAIL. Planned stop risk is not maximum loss; gaps, slippage and liquidity can produce greater losses.

Options: debit/credit spread theoretical maximum loss is derived only for supported, correctly matched legs and expiration; include fees and assignment/early-exercise risks separately. Uncovered options have no assumed finite stop-based maximum loss; model scenario exposure and broker margin. Portfolio margin is broker-calculated and can change; never substitute a homemade estimate for broker requirements. No LLM computes or approves numeric risk decisions.

<!-- pagebreak -->
# 14 / Trade OS — position management & supervision

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| TR-15 | Monitor account snapshots, positions, open orders and executions through read-only IBKR adapter; timestamp and identify source/data entitlement. | M/R2 |
| TR-16 | Match fills to plan using broker/account/contract/order references and quantity; unmatched or ambiguous fills enter reconciliation queue. | M/R2 |
| TR-17 | Compare actual size, direction, stop coverage, risk and management triggers to approved plan and active policy; alert on deviations. | M/R2 |
| TR-18 | Track target/stop, trailing or time-based review, expiry/assignment, earnings and user-defined exit rules; no autonomous amendments. | M/R2 |
| TR-19 | Support multi-leg and partial fills; identify incomplete hedges or unmatched legs; mark unsupported exposure unknown. | M/R2 |
| TR-20 | Portfolio monitor displays risk utilization, exposures, margin/headroom, drawdown, concentrations and data quality; only validated calculations. | M/R2 |
| TR-21 | Severity-based alerts with dedupe, cooldown, acknowledgement, reason, escalation and resolution; no automatic trades. | M/R2 |
| TR-22 | Disconnection or stale broker/market data changes status to DEGRADED/UNKNOWN, stops new validation approval and notifies user. | M/R2 |
| TR-23 | User records decision to hold, reduce, exit or revise; subsequent broker observations reconcile actual action. | M/R2 |
| TR-24 | At market/session close, reconcile known positions, pending actions, executions and review obligations. | M/R2 |

## Daily operating loop

Before session: broker connection → sync → constitution checks → daily checklist → review open risk. Before trade: user supplies idea → plan → deterministic checks → coach explanation → user acknowledgement. During trade: observe orders/fills → compare to plan → alert → user acts in broker independently → reconcile. After session: reconcile → journal → review deviations → next-day preparation.

Use broker-reported protective order state where available, not merely a stop recorded in a plan. The read-only system cannot prevent manually placed trades or enforce a stop at the broker. “Block” means refusal to mark a plan compliant inside Trade OS; never promise a broker-level block. Critical alerts must direct the owner to verify the broker and follow their own contingency plan.

<!-- pagebreak -->
# 15 / Trade OS — journal, process score & learning

| ID | Requirement and acceptance criterion | Priority |
| --- | --- | --- |
| TR-25 | Record plan, execution, actual fees, realized/unrealized P&L, exit reason and post-trade reflection; reconcile with broker data. | M/R2 |
| TR-26 | Categorize deviations (unplanned trade, oversize, stop missing/changed, premature exit, late exit, rule breach, data issue); retain evidence and resolution. | M/R2 |
| TR-27 | Calculate separate process adherence score from eligible rule observations, not P&L; display numerator, denominator and unknown coverage. | M/R2 |
| TR-28 | Compute R-multiple using defined initial planned risk and net realized P&L when available; undefined for absent/zero baseline. | S/R2 |
| TR-29 | Weekly review by strategy, rule, session and deviation category; distinguish process quality from outcomes and incomplete data. | M/R2 |
| TR-30 | Coach proposes specific behavior improvements and checklist adjustments; user accepts or rejects; no silent policy changes. | M/R2 |
| TR-31 | Export CSV/Markdown journal and review summary; sensitive account identifiers redacted unless explicitly requested. | S/R2 |
| TR-32 | Historical replay and synthetic fixtures evaluate rules reproducibly, including duplicates, out-of-order events, fills and stale data. | M/R2 |

## Metrics definitions

Plan coverage = number of matched in-scope initiated trades with a pre-existing acknowledged plan / all in-scope initiated trades. Rule adherence = weighted compliant eligible checks / weighted eligible known checks; publish unknown-check rate separately, and do not report an overall PASS when any mandatory check is unknown. Exception rate = accepted soft exceptions / eligible checked plans. Alert closure latency = resolution timestamp − alert timestamp. Realized R = net realized P&L / frozen initial planned risk; disclose fees, currency and aggregation method. A profitable rule violation remains a violation. A losing compliant trade remains compliant.

Use a transparent versioned scoring rubric; user selects weights before the period, no retrospective weight tuning. The review displays sample size, missing records and account/strategy filters. Provide coaching prompts (“What changed from the plan?”), not buy/sell signals or predictions.

<!-- pagebreak -->
# 16 / Trade OS — broker adapter & safety design

## Domain isolation and event flow

IBKR TWS / IB Gateway (read-only) → dedicated broker adapter → immutable raw event log → normalization/dedupe → position/order ledger → deterministic policy engine → alert/journal service → Trade OS UI. Hermes receives only minimum scoped summaries and explains rule outcomes; it cannot access broker credentials, submit orders or alter policy.

| Control | Required behavior |
| --- | --- |
| Broker connectivity | Use official TWS API; verify read-only mode and account/environment before subscribing. Treat paper and live account identifiers as separate namespaces. |
| Data entitlement | Market data may be delayed or unavailable; record timestamp, feed type, currency and source; respect API pacing and licensing. |
| Replay | Dedupe by broker event identifiers plus account/environment; handle reconnect and out-of-order updates, reconcile from snapshots before declaring healthy. |
| Financial arithmetic | Decimal quantities and currency values, contract identifiers and multipliers; time normalized UTC with exchange timezone. |
| Margin | Broker is authoritative; store snapshot time; never certify trade safety on stale or missing margin values. |
| Alerts | Explicit stale/disconnected badge; acknowledgement is not resolution; distinguish alert delivery failure. |
| Audit | Append policy evaluation and user decisions; no deletion or editing of old events without correction record. |
| Secret boundary | Broker adapter credentials scoped to local process, no MCP write tool, no general shell access, no content or publishing cross-access. |

**Release acceptance:** paper-account or synthetic data exercises cover partial fills, duplicate/out-of-order messages, stale quotes, network outage, account mismatch, missing stop, unknown options exposure and rule violation. Verify at code and broker configuration level that no order submission/modification/cancellation path exists. Compare imported positions and fills to broker statements; reconcile all known discrepancies before enabling supervision on a live account in read-only mode.

Future assisted paper execution is an independent design review: explicit order preview/approval, order-idempotency, broker reconciliation, hard limits, kill switch and separate credentials. Paper behavior does not establish real-market execution behavior. Live execution is excluded from this specification’s authorized scope.

<!-- pagebreak -->
# 17 / Logical architecture & runtime boundaries

## Architecture diagram (logical)

```text
  Linear / GitHub / CI / coding agents  [engineering plane]
                          |
  Browser / PWA -- REST + SSE -- FastAPI application
                          |
       Projects | Auth | Router | Runs | Approvals | Audit
                /                         \
        Hermes adapter                LangGraph workflows
        (exploration)                 (durable state owner)
                \                         /
          Skill registry + typed capability gateway
          /             |              |             \
    Personal tools   Venture tools   Trade rules   Publishers
    research/render  models/PRDs     broker read   scoped API
          \             |              |             /
     Postgres + artifact store | isolated workers | job queue
                Private production trust boundary
                               |
                   Approved public destinations
```

## Component responsibility

| Component | Responsibility / boundary |
| --- | --- |
| FastAPI | Owns user authorization, project IDs, run registry, policy checks and event API. No long jobs in request handler. |
| Hermes | Autonomous exploratory reasoning and user preferences; adapter exposes normalized events; memory is not authoritative project state. |
| LangGraph | Versioned workflow graph, checkpointing, approval interrupts and resume; single owner of workflow transitions. |
| Capability gateway | Typed schemas, identity, permissions, budgets, audit, retries and source/version records; MCP only when useful. |
| Workers | Execute bounded rendering/retrieval jobs; separate native Mac acceleration from untrusted sandbox. |
| Trade domain | Isolated broker reader, deterministic rule service and event ledger. No agent-driven numeric overrides or write credentials. |
| Publisher | Separate least-privilege service, validates exact approval and reconciles remote state. |

A single deployment/repository can contain modules with distinct processes and security boundaries. Start with explicit Python services/modules rather than introducing distributed microservices or a service mesh. One workflow owner and one scheduler owner per job prevents duplicate execution.

<!-- pagebreak -->
# 18 / Deployment & operating model

| Location | Workload | Initial operating choice |
| --- | --- | --- |
| Mac Studio native | Hermes, MLX/Ollama, FFmpeg, media renderer, optionally IB Gateway | Isolated accounts/processes, localhost bindings, resource caps |
| Mac Docker Compose | PostgreSQL, API, web, Redis when needed, crawler/search, sandbox workers | Internal network; named volumes; health checks |
| Local SSD | Private project artifacts, approved skill versions, models, backups staging | Encrypted disk, checksums, space quotas, separate source repository |
| Cloud model/search | High-quality reasoning, web search and optional GPU | Scoped keys, approved data transfer, budget and provider allowlist |
| Public cloud | Ghost, podcast host, CDN/object storage | Approved assets only; no access to private agent or broker services |
| Engineering SaaS | Linear, GitHub, CI | Private code; no production data or credentials in issues/CI |

## Sizing (planning estimates, not measured)

Existing Mac Studio is the primary host; exact chip/RAM/SSD unknown. 32 GB is a workable cloud-model prototype; 64 GB preferred if running local models and render jobs together. Use external SSD capacity in the 2–4 TB range if storing substantial media, with separate backup. Start with one render job and two I/O jobs; enforce configurable concurrency and reserve resources for the broker reader. Do not run heavy video jobs during critical trading supervision if latency suffers. Optional rented GPU only for generative video.

## Operations

Use launchd or process supervisor for native services, Compose restart/health policies for containers, and a central scheduler for recurring workflows. Deploy dev/test/prod profiles with separate databases, keys and account IDs; paper data never mixes with live. Back up database plus artifact manifest atomically enough to restore consistent references, test restore to clean environment. Remote access via Tailscale or authenticated Cloudflare Access to app only; do not expose broker, agent, model server, DB or worker ports. Mac sleep/network interruption is a known availability risk; show monitor health and never imply continuous protection.

**Budget approach:** reuse hardware; cap LLM/search and GPU spend per project; public hosting/email/media storage separate. Initial indicative platform budget $30–150/month excluding coding subscriptions, paid data, GPU-heavy workloads and hardware; validate actual pricing and usage before committing.

<!-- pagebreak -->
# 19 / Data design & ownership

PostgreSQL is authoritative for application metadata and domain records. Artifact bytes are immutable in local storage (object-store adapter later). Schema namespaces separate core, personal, venture, trade and publishing. Use UUIDs, UTC timestamps, foreign keys, optimistic version and scoped access. Sensitive raw broker data stays in Trade OS.

| Entity / aggregate | Key fields and relationships |
| --- | --- |
| Workspace / Project | owner, domain, goal, scope, status; project is parent of conversations, runs, knowledge and artifacts |
| Conversation / Message | project, runtime/session mapping, role, content reference, created_at |
| Skill / SkillVersion | manifest, repository/commit, permissions, approved hash, review status |
| WorkflowVersion / Run / Step | graph version, inputs, thread ID, status, attempt, budget, checkpoints, trace IDs |
| Source / Evidence / Claim | source URL/file, retrieved_at, location, hash; claims link evidence many-to-many; verification state |
| KnowledgePackage / Artifact | immutable snapshot, parent lineage, template, hash, MIME, storage URI, status |
| Approval / AuditEvent | action type, payload hash, actor, scope, expiry, outcome, timestamp; append events |
| Venture / GateDecision | geography, segment, gate, reviewer, snapshot, disposition and rationale |
| Competitor / MarketEstimate / Assumption | source links, period, units, currency, range, confidence, model version |
| Experiment / Scenario / Deliverable | hypothesis, threshold, results, financial inputs, associated package/requirement IDs |
| Account / Instrument / BrokerEvent | broker, environment, masked ID, conId/contract specs, source event ID, received_at/event_at |
| Constitution / Playbook / RuleVersion | scope, typed parameters, severity, effective dates, approver and test references |
| TradePlan / RuleEvaluation | account, strategy version, contract/legs, planned risk, data snapshot, outcomes and reason |
| OrderObservation / Fill / Position | broker identity, quantity, price, currency, status, links to plan, reconciliation state |
| Alert / Journal / Review | rule/event links, ack/resolution, P&L, reflection, score and denominator |
| Publication / Schedule / CostRecord | destination, remote ID, approval, hash, status; timezone, dedupe, actual usage |

Data migrations via Alembic; unique constraints on idempotency keys and source-event keys; index project/time and account/contract/time. Full-text search first; vector index only on authorized content. Delete/archive policy preserves audit and financial records subject to owner-approved retention; export and backup restore tests required.

<!-- pagebreak -->
# 20 / API, events & workflow contracts

Illustrative REST contracts (versioned /v1); request and response schemas generated from Pydantic/OpenAPI, not frozen implementation endpoints.

| Endpoint | Contract and authorization |
| --- | --- |
| POST /projects; GET /projects/{id} | Domain, goal, scope; project ACL required |
| POST /projects/{id}/runs | Workflow version, input refs, budget, idempotency key; returns run ID |
| GET /runs/{id}/events | SSE stream with sequence cursor, reconnect replay and redacted payload |
| POST /runs/{id}/cancel | Idempotent cancellation request, explicit final state |
| POST /approvals/{id}/decide | Decision, exact payload hash, version, reason; stale approvals rejected |
| GET /artifacts/{id}/versions | Metadata and authorized preview/download; no raw filesystem path |
| POST /ventures/{id}/gate-decisions | Stage, snapshot, rationale, decision; invalid transition rejected |
| POST /trade/plans/{id}/validate | Frozen policy + snapshot references; returns typed check results; no broker mutation |
| GET /trade/accounts/{id}/status | Account-scoped broker health, as-of time, freshness, positions/alerts |
| POST /trade/alerts/{id}/ack | User acknowledgement, not resolution |
| POST /publications/{id}/dispatch | Exact approved asset/destination, idempotency and remote-state check |

## Event and lifecycle conventions

Envelope: event_id, project_id, run_id (when applicable), sequence, timestamp UTC, type, schema_version, correlation_id, actor, payload. Event types: run.started, step.progress, artifact.created, approval.requested, run.paused, run.completed, run.failed, broker.snapshot, rule.evaluated, alert.raised, publication.reconciled. Broker events are not broadcast outside Trade OS.

Run states: DRAFT → QUEUED → RUNNING → WAITING_APPROVAL → RUNNING → SUCCEEDED; terminal FAILED/CANCELED; retry creates an attempt tied to same run. Approval is not a job completion. External side effect after timeout is UNKNOWN_REMOTE until reconciled. Use durable outbox, stable idempotency key and remote ID; never assume exactly-once transport. Replay-safe nodes perform approvals before side effects. Agent runtime adapters normalize start/stream/cancel/session capability, degrade explicitly when provider does not support a feature.

<!-- pagebreak -->
# 21 / Technology stack — platform & domain

| Layer | Selected baseline | Defer / alternate |
| --- | --- | --- |
| Web | Next.js, React, TypeScript, Tailwind, shadcn/ui, assistant-ui | AG-UI, React Flow, Tiptap, Monaco as needed |
| API | Python 3.12 candidate, FastAPI, Pydantic, SQLAlchemy, Alembic, HTTPX | Pin after compatibility spike |
| Agent | Hermes Agent behind adapter; native tools | Deep Agents subagents, optional OpenClaw |
| Workflow | LangGraph + PostgreSQL checkpointer | Temporal only if proven necessary |
| Capability | Agent Skills, FastMCP / official MCP SDK, typed native tools | Remote tools only with scoped auth |
| Models | Direct provider adapters, Ollama/MLX native | LiteLLM when multiple providers justify |
| Database | PostgreSQL, filesystem artifact store, full-text search | pgvector, object storage later |
| Jobs | Persistent run/outbox, local worker | Redis/Celery for resource-intensive concurrency |
| Research | GPT Researcher, Crawl4AI, Docling, MarkItDown, SearXNG or approved search | FreshRSS for ongoing intelligence |
| Architecture | Mermaid, D2, LikeC4 | React Flow canvas |
| Reports/slides | Quarto/Pandoc, python-docx, PptxGenJS, Playwright/LibreOffice | Presenton, Typst, Slidev |
| Media | Podcastfy, MLX Audio/Kokoro, HyperFrames, Manim, FFmpeg, WhisperX | OpenMontage evaluation, ComfyUI/GPU |
| Editorial | Ghost, MJML, YouTube Data API, RSS | Castopod or managed host, Medium manual import |
| Venture models | Python Decimal, Pydantic, Pandas for analysis, spreadsheet export | Scenario simulator after core models |
| Trade OS | Official IBKR TWS API, typed event normalizer, deterministic Python rules | Paper-only execution design separate |
| Observability | Structured logs, correlation IDs, audit DB, cost records | Langfuse/Phoenix, OpenTelemetry, Sentry |
| Engineering | Linear, GitHub, GitHub Actions, VS Code, Codex/Claude Code, uv, pnpm | Bruno API tests, Dependabot |
| Infrastructure | Mac Studio, Docker Compose, native Apple inference, encrypted backups | On-demand cloud GPU / public hosting |

Version lockfiles, SBOM/license review, architecture spike for dependency and Apple Silicon compatibility. Some public repositories/model weights are source-available or restricted; review code, weights, media and commercial-use licenses separately. Framework selection is provisional; do not install the full list in R0.

<!-- pagebreak -->
# 22 / Security, privacy & nonfunctional requirements

| ID | Requirement / proposed acceptance target |
| --- | --- |
| NF-01 | Authenticate all non-health endpoints; deny cross-project and cross-domain reads/writes by default; authorization tests for all privileged routes. |
| NF-02 | Store API credentials in Keychain/secret store or restricted environment; no keys in code, logs, artifacts, Linear or prompts. Rotate and revoke. |
| NF-03 | Treat retrieved pages, documents, generated code and skills as untrusted; no prompt-injected tool action. Sandboxed workers, filesystem allowlist, outbound deny-by-default. |
| NF-04 | Public publishing requires immutable approval, validated rights/privacy checklist and destination-specific credentials; verify unauthorized calls fail. |
| NF-05 | Trade v1 broker mutation impossible through available tools; separate service account/context, fail-closed validation, no LLM rule overrides. |
| NF-06 | UI local API p95 target < 500 ms for metadata endpoints excluding agent/renderer work; stream first event within 2 s under normal local load. |
| NF-07 | Broker monitor freshness threshold user/config-specific by feed; degraded status and alert within 5 s of detected disconnect in integration tests, not a real-time SLA. |
| NF-08 | Persist run transitions and approvals before acknowledging; restart/resume test preserves prior accepted results and does not duplicate publication. |
| NF-09 | Proposed backup RPO 24 hours for general projects; trade events persist on receipt and reconcile gaps; target restore within 4 hours on tested hardware. |
| NF-10 | Record per-run cost, token/model use, tool duration, retries, errors and user approvals; redacted logs and budget limits. |
| NF-11 | Accessible UI and artifacts: keyboard navigation, focus indicators, contrast and descriptive visual text; test primary journeys. |
| NF-12 | Data retention and deletion policy configurable; trade audit corrections append-only; cloud data transfer requires owner-approved classification. |
| NF-13 | No employer-confidential information in personal environment without authorization; no sensitive broker data into Venture/Personal or publishing by default. |
| NF-14 | Preserve traceability: every external factual claim links to evidence or marked assumption; unsupported material claims block publication. |

Threat model covers prompt injection, arbitrary execution, leaked API keys, cross-domain retrieval, stale data, incorrect model calculations, duplicate side effects, broker disconnection and remote access compromise. Prefer deterministic checks for limits, calculations and authorization. Human approval is necessary but does not replace technical controls. Red-team test each boundary and document residual risks.

<!-- pagebreak -->
# 23 / Verification, quality & release gates

| Test suite | Minimum release evidence |
| --- | --- |
| Unit / contract | Pydantic validation, rule arithmetic, state transitions, API schemas, permission checks, event dedupe. |
| Integration | Hermes stream/cancel capability, LangGraph checkpoint/resume, database migrations, worker failure, source extraction and artifact store. |
| UI / E2E | Project creation, streaming, source review, approval rejection, artifact version preview/export, mobile approval, reconnect. |
| Content eval | Frozen research fixture with source citations, contradiction handling, no fabricated facts, claim coverage and human editorial review. |
| Artifact QA | Open generated DOCX/PPTX/PDF; render every slide/page; HTML isolation, playable MP3/MP4, captions/audio sync and metadata. |
| Venture eval | Known test market dataset, consistent TAM/SAM/SOM and financial model, scenario sensitivity, no fabricated traction, gate rejection. |
| Trade safety | Synthetic and paper replay: stale prices, duplicate fills, partial fills, margin missing, disconnect, unknown instruments, no write path. |
| Security | Prompt injection, path traversal, tool permission escalation, cross-domain query, leaked secret scanning, untrusted HTML. |
| Recovery | Restart mid-run and mid-approval, restore backup, remote publish timeout, reconciliation before retry. |

## Release gates

R0: foundation persists projects, events and artifacts; first end-to-end restart test. R1: approved knowledge package produces report and deck with citations; user can revise and reopen. R2: Trade OS uses synthetic/paper read-only fixtures, deterministic checks and reconciled observations; no broker mutation route. R3: one full problem-to-venture-dossier workflow, explicit gate decisions, reproducible models. R4: podcast/video and draft publishing; exact approved version only; private uploads validated. R5: separate approval for each new high-risk capability.

## Definition of done

Every issue links to requirement IDs, includes test fixtures and acceptance criteria, passes lint/type/unit/integration tests as relevant, has a reviewed PR and updated docs/ADR. Verify user-facing flows and data migrations. Record residual limitations. No unresolved critical security or Trade OS safety defects at release. Evaluation fixtures contain no sensitive production records.

<!-- pagebreak -->
# 24 / Linear & GitHub delivery plan

Use one private GitHub monorepo and one Linear workspace. Create projects for Platform Foundation, Personal Studio, Trade OS, Venture Studio and Media/Publishing. Use cycles, milestones and dependencies; map each issue to requirement IDs. Linear contains engineering intent; Git owns code and ADRs; PostgreSQL owns runtime state. No brokerage records, credentials or confidential client data in Linear.

| Milestone / order | Initial issue group (requirements) | Exit condition |
| --- | --- | --- |
| R0-1 | Repo, CI, dev Compose, migrations (PL-01/07, NF-02/08) | Clean install, test and restore |
| R0-2 | Project API, UI, Hermes adapter, SSE, run registry (PL-02/03/05, UX-01/02/05) | Chat and project survive restart |
| R1-1 | Skill registry, evidence schemas, research flow (PL-04/06/08, PS-01–10) | Approved cited knowledge package |
| R1-2 | Render report/deck, diagrams, review (PS-11–20) | One complete vertical slice |
| R2-1 | Constitution editor, typed rules, plan validation (TR-01–13) | Golden risk test suite |
| R2-2 | IBKR read-only adapter, event ledger, reconciliation (TR-14–24) | Paper/synthetic replay and no writes |
| R2-3 | Journal, process score, alerts and weekly review (TR-25–32) | Review and metric validation |
| R3-1 | Venture intake, discovery and stage gates (VS-01–16) | Geography research and market gate |
| R3-2 | Economics, validation, solution/PRD and pitch (VS-17–33) | Full venture dossier |
| R4-1 | Media pipeline and editorial (PS-21–32) | Podcast, video, newsletter |
| R4-2 | Approved publication, analytics (PS-33–40) | Verified draft and publish flow |
| R5 | Workflow designer, collaboration, optional paper execution design | Separate scope and safety review |

Issue template: title, objective, requirement IDs, scope/non-goals, dependency, proposed design, test fixtures, acceptance checklist, security notes, rollout/rollback and PR link. Coding agents read Linear issue + AGENTS.md + relevant ADRs; create branch, implement tests, submit PR; owner approves merge. No autonomous changes to constitution or broker settings. Estimates and cycle length are intentionally not committed until the foundation spike measures velocity.

<!-- pagebreak -->
# 25 / Repository structure & architecture decisions

```text
ai-studio/
  apps/web/                 # Next.js PWA
  apps/api/                 # FastAPI modular monolith
  apps/worker/              # bounded job processes
  core/{runtime,workflow,skills,knowledge,artifacts,auth,events}/
  domains/personal/         # research, architecture, media
  domains/venture/          # gates, market, economics, dossier
  domains/trade/            # constitution, policy, ledger, coach
  integrations/{mcp,ibkr,ghost,youtube,search}/
  skills/  workflows/  templates/  contracts/
  infrastructure/  tests/{unit,integration,e2e,eval,replay}/
  docs/{product,architecture,adr,runbooks}/
  .github/workflows/  AGENTS.md  README.md
```

Keep local project storage, broker exports, credentials, generated assets and model weights outside Git. Use uv and pnpm lockfiles, CI fixtures and environment-specific config. Treat this as a reference layout; package imports and workspace boundaries are finalized in R0.

| ADR | Decision and rationale |
| --- | --- |
| 001–003 | Local-first hybrid; custom project UX; Python/TypeScript modular monolith to minimize operational burden. |
| 004–006 | Replaceable agent adapter; Hermes exploration; LangGraph durable workflows with single owner of state. |
| 007–009 | Portable Agent Skills; typed MCP/native tools; reviewed permissions and version pinning. |
| 010–012 | PostgreSQL source of truth; immutable artifact lineage; shared verified knowledge package. |
| 013–015 | Venture stage gates; Trade OS deterministic policy engine; read-only broker integration in v1. |
| 016–018 | External actions approval-bound; isolated public publishing; domain-scoped credentials and context. |
| 019–021 | Linear + GitHub engineering; automated CI and review; human-owned policy changes and release decisions. |
| 022–024 | One scheduler per job; replay-safe external side effects; defer distributed infrastructure until measured need. |

All ADRs are proposed. Record alternatives, consequences, approval date and superseding decisions in individual Git files before locking implementation choices.

<!-- pagebreak -->
# 26 / Open decisions & reference register

| Open decision | Validation before implementation |
| --- | --- |
| Mac Studio capacity | Confirm chip, memory, free disk, sustained inference/render load and monitor latency. |
| Hermes API contract | Test exact installed API, auth, streaming, session continuity, cancellation and capability detection. |
| Model/search choices | Evaluate quality, privacy, latency and cost; choose provider defaults and budgets. |
| User trade policy | Explicitly approve strategy/account limits, permitted instruments, data freshness, exceptions and review rubric. |
| IBKR adapter | Confirm account access, TWS/Gateway setup, read-only controls, market-data entitlements, event coverage and reconciliation. |
| Venture geography | Owner selects initial problem and market; verify primary sources, applicable regulations and validation assumptions. |
| Publishing | Verify current API scopes, hosting/email costs, consent, rights and platform AI-content policies. |
| Schedule and releases | Establish real part-time development velocity; approve Linear projects and sequencing before creating them. |

## Reference register

Documentation consulted for key runtime decisions (13 December 2026); other repositories are candidates from the earlier technology-stack baseline. No end-to-end integration has been executed.

| Reference | URL |
| --- | --- |
| Hermes Agent documentation | https://hermesagent.com/docs |
| Hermes source | https://github.com/NousResearch/hermes-agent |
| LangGraph persistence | https://langchain-ai.github.io/langgraph/concepts/persistence/ |
| LangGraph interrupts | https://langchain-ai.github.io/langgraph/concepts/breakpoints/ |
| Linear MCP | https://linear.app/docs/mcp |
| IBKR TWS setup | https://interactivebrokers.github.io/tws-api/initial_setup.html |
| IBKR API docs | https://www.interactivebrokers.com/docs/ |
| Ghost Admin API | https://ghost.org/changelog/admin-api/ |
| Agent Skills specification | https://agentskills.io/ |
| Earlier baseline | Personal_AI_Studio_Tech_Stack.md (v0.1; superseded where this document differs) |

**First implementation action:** approve this baseline, initialize R0 in Linear/GitHub, and implement one Personal Studio research-to-report-and-deck workflow before enabling Trade OS or Venture Studio. This specification does not create any issues, deploy software, access brokerage accounts, or publish content.
