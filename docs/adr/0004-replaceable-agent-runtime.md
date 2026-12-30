# ADR 0004: Replaceable agent runtime adapter

## Status

Accepted

## Context

PRD section 03 requires that persistent conversation and project state be independent of Hermes, so that the adapter can be switched without losing history (PL-02). PL-09 requires typed tool schemas, timeouts, bounded retry, permissions, audit, and redacted errors. Section 20 says that agent runtime adapters normalize start, stream, cancel, and session capability, and that they degrade explicitly when a provider does not support a feature. Hermes Agent is the selected autonomous runtime, but PRD section 26 flags its API contract (authentication, streaming, session continuity, cancellation, capability detection) as something to test against the installed version rather than assume. The runtime is therefore expected to change or be supplemented over time, for example with OpenClaw or Deep Agents subagents.

## Decision

Hermes sits behind a typed adapter interface (`AgentRuntime`) that exposes `start`, `events` (a normalized event stream), and `cancel`, plus a capability descriptor. FastAPI routers and LangGraph workflows call only this interface and never call Hermes directly. The adapter translates Hermes-specific messages and events into the platform's event envelope (`run.started`, `step.progress`, `run.completed`, and so on). Projects, messages, and run state are stored in PostgreSQL under the platform's own schema, and the runtime's memory is never treated as authoritative project state.

## Consequences

- Swapping agent runtimes touches only the adapter implementation. Routers, the run registry, and the web client keep working.
- The first adapter is built in PLT-5. Its contract tests run against a fake runtime and against the installed Hermes version, so a Hermes upgrade cannot silently change behavior.
- Capabilities that a runtime does not support (for example, session resume or mid-run cancellation) are reported explicitly and shown in the UI, rather than failing silently.
- Keeping the adapter thin means some runtime-specific features are not exposed until the adapter models them, which is an accepted limit.
- Hermes receives only scoped context. Trade OS data, broker credentials, and publishing permissions are never passed to it.
