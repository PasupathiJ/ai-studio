# ADR 0003: Custom project-centric UX over an off-the-shelf chat UI

## Status

Accepted

## Context

PRD section 02 defines the information architecture as Home, then Personal, Venture, or Trade, then Projects, then Workspace. The project workspace has three regions: a project tree and history on the left, chat, a structured editor, and a workflow timeline in the center, and sources, preview, cost, and approvals on the right. The product also needs views that a generic chatbot template does not provide: an approval inbox that shows the exact action, hash, destination, and cost; run and artifact status; a stage-gated venture board; and a Trade OS workspace with account-scoped, read-only risk displays. Generic chat templates assume a single conversation per user and do not model projects, runs, or approvals as first-class objects.

## Decision

Build the project workspace in `apps/web` with Next.js, React, TypeScript, Tailwind, and shadcn/ui. Use `@assistant-ui/react` as the conversation primitive for the chat pane, and build the project tree, structured editor, timeline, approval inbox, and right-hand panels as platform components around it. Conversations are always attached to a project. The PRD's interaction requirements (streaming with reconnect, responsive/PWA behavior, keyboard navigation, and an isolated iframe for generated HTML previews) are implemented in this layer. Trade OS views stay in their own account-scoped routes.

## Consequences

- UI work for the R0 slice (PLT-7) follows this information architecture. Screens are named after the IA views, not after chat threads.
- We own more UI code than a chatbot template would give us. The accepted cost is maintaining the project, run, and approval components.
- The chat primitive is isolated behind `@assistant-ui/react`, so it can be replaced without rewriting project or approval views.
- Accessibility work (focus states, labels, color-independent severity in Trade OS per UX-06) is required for each component and is tested as part of the web test harness.
