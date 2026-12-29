# ADR 0002: Modular monolith, not microservices

## Status

Accepted

## Context

`AGENTS.md` sets the architecture principle "Build a modular monolith before microservices." PRD section 17 says the same: a single deployment or repository can contain modules with distinct processes and security boundaries, but the platform should start with explicit Python services and modules rather than distributed microservices or a service mesh. The team is small, the product spans three studios (Personal AI Studio, Venture Studio, Trade OS) that share a platform core, and the release plan (R0 through R3) needs fast iteration. Operating several independent platforms now would multiply deployment, auth, and data-consistency work before any of it is needed.

## Decision

Build one FastAPI application (`apps/api`) as a modular monolith. Its domain code is organized by module: shared core under `core/` (runtime, workflow, skills, artifacts, auth, events) and studio-specific code under `domains/`. Long-running and resource-heavy work runs in separate, isolated worker processes (`apps/worker`) that consume jobs from the persistent run/outbox queue. Trade OS keeps its own process and credentials, which is a security boundary, not a service split. The architecture does not adopt a service mesh, distributed transactions, or independent deployments per studio.

## Consequences

- `apps/api` and `apps/worker` share the root `uv` workspace and its lockfile. The root `pyproject.toml` currently sets `[tool.uv.workspace] members = []`, so there are no per-app packages yet. Import boundaries between modules must be enforced by convention and review until tooling enforces them.
- One database and one schema set, with namespaces for core, personal, venture, trade, and publishing, which keeps transactions simple and makes cross-studio reuse easy.
- Only one scheduler owns each recurring job, to avoid duplicate execution across processes.
- A future split is still possible. Module boundaries and typed contracts keep it open, but it is deferred until there is a measured need (ADR register 022–024 in PRD section 25).
