# ADR 0001: Local-first hybrid architecture

## Status

Accepted

## Context

The AI Studio platform holds private production data: research notes, project artifacts, venture models, and, for Trade OS, brokerage-related records. The PRD (section 18, deployment and operating model) places the primary host on the existing Mac Studio and requires that private production data stay inside a private trust boundary. Only approved artifacts may leave it, for example to Ghost or a podcast host. Local models (MLX, Ollama), FFmpeg-based rendering, and optional IB Gateway are native Apple-silicon workloads that do not fit well inside containers. Cloud reasoning and search remain useful, but only through scoped keys, an approved data-transfer policy, and a budget.

## Decision

Run the platform as a hybrid. Native processes on the Mac Studio cover Hermes, local inference, media rendering, and any broker reader. Docker Compose covers PostgreSQL, the FastAPI API, the Next.js web app, Redis when needed, and sandboxed workers, all on an internal network with named volumes and health checks. Public hosting (Ghost, podcast hosting, object storage/CDN) receives only approved, exported assets. No private service is reachable from the public internet. Remote access goes through Tailscale or Cloudflare Access to the web app only.

## Consequences

- PostgreSQL, the API, agent runtime, model servers, and workers never bind to public interfaces. Compose ports bind to localhost or the internal network, and native services bind to localhost.
- Availability depends on the Mac Studio. Sleep and network interruptions are a known risk, so the monitor must show health status and must not imply continuous protection.
- Backups are our responsibility: the database and artifact manifest are backed up together, with restores tested on a clean environment.
- Dev, test, and prod profiles use separate databases, keys, and account IDs. Paper data never mixes with live data.
- Publishing to public destinations needs a separate least-privilege path and human approval, which adds steps but keeps private data off public hosts.
