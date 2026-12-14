TECHNOLOGY STACK  /  ARCHITECTURE BASELINE

# Personal AI Studio

Technology stack & engineering implementation guide

Version 0.1  •  13 December 2026  •  Proposed for implementation

A local-first, project-centric platform for thinking, research, technical architecture, document creation, education, media production and publishing. The design keeps the user experience and project data independent of the underlying agent runtime.

## Executive technology decisions

| Layer | Selected baseline |
| --- | --- |
| Product engineering | Linear + GitHub + GitHub Actions |
| Experience | Next.js / React / TypeScript + assistant-ui + shadcn/ui |
| Application services | Python / FastAPI / Pydantic / SQLAlchemy |
| Agent execution | Hermes Agent; LangGraph for structured workflows |
| Capability contracts | Agent Skills + MCP + typed native tools |
| Data | PostgreSQL; filesystem artifacts; pgvector and Redis as needed |
| Deployment | Existing Mac Studio; native Apple Silicon inference; Docker Compose services |
| Public distribution | Ghost, YouTube API, podcast RSS; Medium import/manual review |

## Scope and reading guide

02 Architecture & boundaries · 03 Application stack · 04 AI execution · 05 Studio capabilities · 06 Data & interfaces · 07 Infrastructure & security · 08 Product engineering · 09 Delivery roadmap · 10 Decisions & references

Status: design recommendation, not a tested integration or installed environment. Hardware sizing, exact release versions, provider permissions and licenses remain validation items. OpenClaw is optional, not a core dependency.

ENGINEERING REFERENCE  /  02

# Architecture & boundaries

A modular monolith with isolated execution workers, not a fleet of microservices.

## Logical topology

| Plane | Responsibility and interfaces |
| --- | --- |
| Engineering | Linear requirements → GitHub branch/PR → CI checks → release. Separate from runtime application data. |
| Experience | Project-centric web UI: conversation, evidence, artifacts, job progress, approvals. REST + SSE through API. |
| Application | FastAPI owns project lifecycle, authorization, run registry, artifact metadata and routing. |
| Agent execution | Hermes handles open-ended tasks; LangGraph owns repeatable, checkpointed workflow steps. |
| Capabilities | Vetted skills load on demand. Native Python/Node tools or domain MCP adapters invoke rendering/retrieval. |
| Workers | Resource-intensive research, browser and media jobs run independently of web requests. |
| Persistence | Postgres owns records; file storage owns bytes; optional vector search and Redis broker. |
| External | LLM/search APIs and publishing services accessed via scoped adapters. |

## Key runtime flow

```text
Browser / PWA -> FastAPI -> Intent router
                        -> Hermes adapter (exploration)
                        -> LangGraph (production workflows)
                        -> Workers / MCP / native tools
                        -> PostgreSQL + artifact store
             <- SSE events / approval / artifact references
```

Hermes and LangGraph are peers under the application control plane. LangGraph may call Hermes for bounded reasoning, but there should be one owner of workflow state and retries. Keep project state in the Studio, not solely in Hermes memory.

## Deployment principle

Private production stays on the Mac. Public hosting receives approved artifacts only; it must not expose the internal agent API, database or model server.

ENGINEERING REFERENCE  /  03

# Application technology stack

Select a small baseline; add advanced interface modules when their workflows exist.

## Frontend

| Technology | Purpose | Phase |
| --- | --- | --- |
| Next.js, React, TypeScript | Application shell, project routes, responsive web/PWA | MVP |
| shadcn/ui, Tailwind CSS | Reusable design system | MVP |
| assistant-ui | Conversation and tool event UI | MVP |
| TanStack Query, Zustand | Server cache; local UI state | MVP / as needed |
| SSE; AG-UI optional | Normalized run events; richer agent UI protocol | MVP / later |
| React Flow, Tiptap, Monaco | Workflow canvas, rich text, skill/code editing | Later |
| PDF.js, ECharts, WaveSurfer.js | Document, analytics and audio preview | Later |
| HTML5 video, Remotion Player | Video preview; Remotion optional, license review | Later |
| Vitest, Playwright | Unit and end-to-end testing | MVP |

## Backend

| Technology | Purpose |
| --- | --- |
| Python 3.12, UV | Initial runtime and reproducible dependency environments |
| FastAPI, Pydantic, OpenAPI | Typed API and request/response contracts |
| SQLAlchemy, Alembic | Database access and schema migrations |
| HTTPX | Async integration clients |
| Celery + Redis | Background queues once durable concurrent jobs are required |
| APScheduler or Celery Beat | One scheduling owner; avoid duplicate schedules |
| OIDC / Cloudflare Access | Authenticated remote access; backend still enforces authorization |
| Pytest, Ruff, Pyright | Testing, linting and static analysis |

ENGINEERING REFERENCE  /  04

# AI execution & integration

Runtime adapters preserve portability; explicit workflows preserve operational control.

| Technology | Responsibility | Adoption |
| --- | --- | --- |
| Hermes Agent | Open-ended thinking, research, memory and skill use | MVP |
| LangGraph | State, checkpoints, conditional edges, interrupts, resume | First production workflow |
| Deep Agents | Optional specialist subagents; not required beside Hermes | Later |
| Agent Skills | Portable SKILL.md plus reviewed resources/scripts | MVP |
| MCP / FastMCP | Standard tool interfaces across processes or external systems | Selected tools |
| LiteLLM / provider SDKs | Provider routing, model configuration and token accounting | Later / direct first |
| Ollama / MLX | Native local inference and private routine processing | Optional |
| Langfuse / Phoenix | Trace, latency, cost and evaluation | Later |
| Promptfoo / custom evals | Regression tests for skills and model output | Incremental |
| Temporal | Alternative durable execution for multi-day distributed jobs | Defer |

## Runtime contract

```text
AgentRuntime.start(project_id, prompt, context) -> run_id
AgentRuntime.events(run_id, after_event_id) -> event stream
AgentRuntime.cancel(run_id) -> cancellation status
WorkflowEngine.resume(run_id, approval_id, decision)
```

This is a proposed internal interface, not a Hermes API signature. The adapter must translate actual session/run identifiers, event capabilities and cancellation behavior. Persist normalized events; never expose provider secrets to the browser.

## Execution rules

Pin skill versions; validate typed inputs/outputs; give tools minimal permissions. Use idempotency keys for publishing and other side effects. Retry transient failures with backoff, not arbitrary repeated writes. Record model, prompt/skill version, source IDs, cost and outcome for each run.

ENGINEERING REFERENCE  /  05

# Studio capability catalog

Each module is an installable capability, with shared storage, contracts and review gates.

| Module | Frameworks | Deliverables |
| --- | --- | --- |
| Thinking | Superpowers; custom strategic skills | Options, decisions, PRD outlines |
| Research | GPT Researcher, Crawl4AI, SearXNG | Evidence and cited reports |
| Intelligence | FreshRSS, RSSHub, Feedparser | Curated topic feeds |
| Architecture | LikeC4, Mermaid, D2, React Flow | C4 views, sequence and deployment diagrams |
| Documents | Quarto, Pandoc, Typst, python-docx | DOCX, PDF, HTML reports |
| Presentations | PptxGenJS, Presenton, Slidev, Frontend Slides, Reveal.js | Editable PPTX; HTML decks |
| Learning | ECharts, D3.js, Three.js | Interactive tutorials and demos |
| Podcast | Podcastfy, MLX Audio, Kokoro, FFmpeg | Dialogue, MP3, transcript, show notes |
| Video | HyperFrames, OpenMontage, Manim, WhisperX | MP4, Shorts, captions; thumbnails |
| Generative media | ComfyUI; optional cloud GPU | Illustrative footage and images |
| Editorial | Ghost, MJML, custom editorial skills | Blog, newsletter, channel variants |
| Publishing | Ghost API, YouTube Data API, Castopod/RSS, Medium import | Approved publications and URLs |
| Analytics | YouTube Analytics API, Ghost analytics | Engagement and editorial feedback |

## Canonical workflow

Frame topic → retrieve evidence → verify claims → synthesize knowledge package → approve narrative → generate channel-specific artifacts → render and validate → approve public release → publish and track URLs.

Start with Quarto, Mermaid and PptxGenJS. Add podcast and video once research and artifact versioning work. Review source-available and AGPL components, model weights and media assets before commercial reuse. Medium and platform APIs require separate policy/permission checks.

ENGINEERING REFERENCE  /  06

# Data, knowledge & API contracts

A project is the system of record; generated content is versioned and traceable.

## Core entities

| Entity | Fields / relationship |
| --- | --- |
| Workspace / Project | ID, owner, title, objective, status, settings; project is parent of runs and artifacts. |
| Conversation / Message | Project ID, role, content, runtime/session reference, timestamps. |
| Run / Task / Event | Workflow version, state, checkpoint, attempt, job ID, timestamps, normalized event. |
| Source / Claim | URL, retrieval timestamp, evidence excerpt, claim ID, source links, verification state. |
| Artifact / Version | Project ID, type, storage key, SHA-256, MIME, provenance and render status. |
| Skill / SkillVersion | Name, origin, pinned commit, permissions, review status and input/output schemas. |
| Approval / Publication | Run/artifact version, decision, reviewer, destination, idempotency key and external ID. |
| Cost / ModelConfig | Provider, model, token use, estimate, credentials reference. |

## Storage decisions

PostgreSQL stores transactional records and full-text search; pgvector is added for semantic retrieval. Artifact bytes live on the local SSD behind a storage interface; cloud R2/S3 is optional. Redis is disposable queue/cache state, not the canonical database. Git tracks skills, templates and workflows; private research and credentials stay out of the code repo.

## Initial API surface (proposed)

```text
POST /projects                GET /projects/{id}
POST /projects/{id}/runs       GET /runs/{id}
GET  /runs/{id}/events         POST /runs/{id}/cancel
POST /runs/{id}/approvals      GET /projects/{id}/artifacts
GET  /artifacts/{id}/versions  GET /artifacts/{id}/download
```

Shared knowledge package: brief.json, sources.json, claims.json, findings.md, decisions.json and asset manifest. Outputs reference exact claim and artifact versions; regeneration does not re-research unless requested.

ENGINEERING REFERENCE  /  07

# Infrastructure & security

Reuse the existing Mac Studio. Cloud infrastructure is optional until public publishing or GPU rendering requires it.

| Deployment | Services / rationale |
| --- | --- |
| Native macOS | Hermes, Ollama, MLX Audio, FFmpeg and approved rendering workers; leverage Apple Silicon. |
| Local application | Next.js, FastAPI, LangGraph workers; separate process for long-running jobs. |
| Docker Compose / OrbStack | PostgreSQL; add Redis, FreshRSS, SearXNG as needed. Crawl4AI may use isolated environment. |
| Storage | Local SSD project root; external 2–4 TB SSD if media/model storage warrants it; encrypted backups. |
| Cloud | Ghost/managed newsletter, object storage, podcast hosting, optional RunPod/Modal GPU. |
| Remote access | Private network or Cloudflare Tunnel + Access; no direct public database or gateway ports. |

## Security and reliability baseline

Use a dedicated service account and project-scoped directories; keep credentials in macOS Keychain or a secret manager. Isolate agent-generated code in constrained workers with network allowlists, resource/time limits and restricted mounts. Treat web pages and imported skills as untrusted input. Require explicit approval for publish, upload, send or destructive actions.

Back up PostgreSQL and artifact storage together; test restore. Persist checkpoint and job status, reconcile abandoned jobs, use bounded concurrency for browsers and media, and record run audit logs. Separate employer confidential information from personal workloads.

## Capacity and cost assumptions

| Item | Planning baseline |
| --- | --- |
| Compute | Existing Mac Studio; 32 GB can prototype; 64 GB preferred for concurrency. Exact chip/RAM not confirmed. |
| Monthly recurring | Illustrative $60–$345+ including LLMs, coding tools, research, publishing and optional GPU. Not vendor quotes. |
| Avoid initially | Kubernetes, Kafka, dedicated GPU, distributed services and always-on cloud compute. |

ENGINEERING REFERENCE  /  08

# Linear + GitHub engineering

Linear owns intent and delivery tracking; GitHub owns implementation and verification.

## Development stack

| Tool | Role |
| --- | --- |
| Linear | Projects, milestones, issues, cycles, requirements and acceptance criteria |
| GitHub + Actions | Private monorepo, PRs, CI tests and release artifacts |
| VS Code + Claude Code / Codex | Local AI-assisted implementation; read vetted issue and repository context |
| Linear MCP + GitHub integration | Issue retrieval, linked branches/PRs and approved status changes |
| Bruno, Pytest, Playwright | API, backend and browser verification |
| Dependabot, Sentry, Langfuse | Dependency alerts, error tracking and agent observability |
| Markdown + LikeC4 + ADRs | Versioned technical specifications, architecture decisions and runbooks |

## Linear workspace proposal

Workspace: AI Product Lab. Start with one team (PAS) and projects: Platform Foundation; Agent Runtime; Research & Knowledge; Architecture & Documents; Media Production; Editorial & Publishing. Add Trading Studio and Venture Studio as future teams/projects only when scope is approved.

Statuses: Backlog → Ready → In Progress → In Review → Done; use Blocked flag. Label by domain, feature/bug/chore, risk and release. Use milestones for releases and cycles for focused work. Map P0/P1/P2 shorthand to Linear Urgent/High/Medium; use low priority for deferred work.

## Issue template / definition of done

Objective; context and linked design/ADR; functional requirements; constraints; acceptance tests; dependencies; rollout and rollback. Done requires code review, CI pass, tested acceptance criteria, updated documentation and linked PR. Agents may draft changes, not merge or deploy without authorization.

Official Linear MCP: https://mcp.linear.app/mcp  |  Configure OAuth and least-privilege access. GitHub integration is optional until connected; no Linear workspace or repository has been created by this document.

ENGINEERING REFERENCE  /  09

# Implementation roadmap

Build vertical slices. Each release must provide a working capability, not just installed frameworks.

| Release | Scope and acceptance gate |
| --- | --- |
| 0.1 Foundation | Monorepo, CI, Postgres, project CRUD, Hermes adapter, SSE and artifact store. Gate: create project, stream response, persist run and recover after restart. |
| 0.2 Research | Skill registry, research adapter, evidence/claim schema and cited report. Gate: source traceability and repeatable research run. |
| 0.3 Architecture & docs | Mermaid/LikeC4, Quarto, PptxGenJS, HTML preview. Gate: generate and inspect artifacts from same knowledge package. |
| 0.4 Media | Podcastfy/TTS, HyperFrames, FFmpeg, captions. Gate: produce reproducible narrated MP3 and MP4 with QA. |
| 0.5 Publishing | Ghost draft, YouTube private upload, podcast RSS, Medium export. Gate: approval and idempotent publishing; never duplicate or publish unapproved content. |
| 1.0 Integrated | LangGraph workflow templates, approval/resume, scheduling, analytics and security. Gate: end-to-end research-to-multichannel workflow with audit and restore test. |

## First Linear issues (proposed sequence)

| Issue | Priority / dependency |
| --- | --- |
| PAS foundation: monorepo, local Compose, CI | Urgent; none |
| Project schema + migration + CRUD | Urgent; foundation |
| Runtime contract + Hermes adapter | Urgent; foundation |
| App shell + streaming chat | Urgent; API + adapter |
| Run events, artifact manifest and sandbox rules | Urgent; API |
| Knowledge package + reviewed skill registry | Urgent; schema |
| Research → cited report vertical slice | High; previous items |
| Workflow checkpoint + approval/resume test | High; run registry |

Delivery gates are more important than calendar estimates. Limit work in progress to one vertical slice and avoid creating all studios at once.

ENGINEERING REFERENCE  /  10

# Repository & architecture decisions

The repository holds the implementation; user data and generated project outputs live outside it.

```text
personal-ai-studio/
  apps/web/       apps/api/       apps/worker/
  packages/ui/   packages/contracts/
  core/agent_runtime/  core/orchestration/  core/knowledge/
  core/artifacts/      core/skill_registry/ core/governance/
  studios/{research,architecture,documents,podcast,video,...}/
  skills/  workflows/  templates/  integrations/mcp/
  infrastructure/  docs/{product,architecture,adr,runbooks}/
  tests/  .github/workflows/  AGENTS.md  README.md
```

## Architecture decision register

| ADR | Decision |
| --- | --- |
| 001–004 | Local-first hybrid; Python/TypeScript; modular monolith; agent-independent application. |
| 005–008 | Hermes initial runtime; LangGraph workflows; Agent Skills; MCP for external capabilities. |
| 009–013 | PostgreSQL; project-centric UX; shared knowledge package; Linear; GitHub monorepo and CI. |
| 014–018 | Approval for public actions; isolated execution; model routing; private/public separation; versioned skills/workflows. |

## Validation before committing versions

Confirm Mac chip, RAM and disk; test Hermes streaming/session/cancellation against installed release; test LangGraph checkpoint and approval recovery; test ARM64 dependencies and rendering; validate publishing permissions, licensing, secrets and backup restore. Pin supported Python/Node and package versions after smoke tests.

## Primary project references

Hermes: https://github.com/NousResearch/hermes-agent
LangGraph: https://github.com/langchain-ai/langgraph
Agent Skills: https://github.com/agentskills/agentskills
assistant-ui: https://github.com/assistant-ui/assistant-ui
FastAPI: https://fastapi.tiangolo.com/  |  Linear: https://linear.app/docs
MCP: https://modelcontextprotocol.io/  |  GitHub Actions: https://docs.github.com/actions

Reference links identify selected technologies, not evidence of completed integration. This guide consolidates the previously discussed architecture and makes implementation sequencing explicit.
