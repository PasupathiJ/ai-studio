# Engineering Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Stand up the test/CI/ADR/env-template scaffolding the rest of the R0 vertical slice depends on, with nothing touching runtime application code.

**Architecture:** Pure engineering scaffolding across three independent areas — Python test config, web test config, and CI wiring — plus four ADRs and an `.env.example`. No new application code; each task is independently verifiable.

**Tech Stack:** uv/pytest/ruff/pyright (API side); pnpm/vitest/playwright/eslint (web side); GitHub Actions (CI).

**Spec:** `docs/product/AI_Studio_Master_PRD.md` (PL-01/07 prerequisites, NF-02) and `/Users/pasupathijagadeesan/.claude/plans/pasted-content-id-1470-act-as-swift-moler-of-5e84abf3-ce4d-4f45-9ad8-660a9ccf5500.md` Phase 0. Tracked as Linear issue **PLT-2**.

## Global Constraints

- Python 3.12, managed via `uv` (root `pyproject.toml`); do not add new runtime dependencies.
- Web app managed via `pnpm` (`apps/web/package.json`); do not add new dependencies — `vitest`, `@playwright/test`, `eslint` are already present as devDependencies.
- `.env.example` must contain every key currently in `.env`, with no real values — placeholders only.
- CI (`.github/workflows/ci.yml`) has no deploy/publish step (AGENTS.md: "Do not automatically push, merge or deploy").
- Never commit `.env`; never print secret values anywhere, including in CI logs.
- `AGENTS.md`'s current uncommitted working-tree edit is left untouched by every task below.

## Review Focus

- A CI job that needs a real `OPENAI_API_KEY`/`ANTHROPIC_API_KEY`/`DATABASE_URL` to go green would force a secret into GitHub Actions config — every CI step in Task 5 must run against dummy/placeholder env values only.
- `.env.example` silently drifting from `.env` (a key added to one but not the other) would mislead anyone bootstrapping the project — Task 3's verification step diffs the key sets, not just checks the file exists.
- A misconfigured `pytest`/`vitest` testpath can make "0 tests collected" look like a pass — Tasks 1 and 4's verification steps assert a specific test name ran, not just a zero exit code.
- The Playwright E2E smoke test needs a running Next.js dev server; without a `webServer` block in `playwright.config.ts` the job will fail (or hang) in CI — Task 4 wires `webServer` explicitly.
- Removing `apps/web/pyproject.toml` (Task 6) could silently break an editor/tool that expects it — the verification step confirms `pnpm -C apps/web build` still succeeds after removal.

---

### Task 1: Root pytest configuration + first unit test

**Files:**
- Modify: `pyproject.toml`
- Create: `tests/unit/__init__.py` (empty)
- Create: `tests/unit/test_smoke.py`

**Interfaces:**
- Consumes: the existing `apps/api/__init__.py`, `apps/worker/__init__.py` packages.
- Produces: a working `tests/unit` tree that later phases (PLT-3 onward) add real tests under, and the `[tool.pytest.ini_options]` config they all rely on.

- [ ] **Step 1: Write the failing test**

```python
# tests/unit/test_smoke.py
def test_api_package_is_importable():
    import apps.api

    assert apps.api is not None
```

- [ ] **Step 2: Run test to verify it fails**

Run: `uv run pytest tests/unit/test_smoke.py -v`
Expected: FAIL or ERROR — pytest cannot collect/find the test (no `testpaths`/rootdir config yet), or the import fails depending on cwd.

- [ ] **Step 3: Add `[tool.pytest.ini_options]` to `pyproject.toml`**

Add a `testpaths = ["tests"]` entry (plus `pythonpath = ["."]` if needed so `apps.*` imports resolve regardless of invocation directory).

- [ ] **Step 4: Run test to verify it passes**

Run: `uv run pytest -v`
Expected: PASS — exactly 1 test collected and passed (`1 passed`).

- [ ] **Step 5: Commit**

```bash
git add pyproject.toml tests/unit/__init__.py tests/unit/test_smoke.py
git commit -m "add pytest config and smoke test"
```

---

### Task 2: Architecture Decision Records 0001–0004

**Files:**
- Create: `docs/adr/0001-local-first-hybrid.md`
- Create: `docs/adr/0002-modular-monolith.md`
- Create: `docs/adr/0003-custom-ux.md`
- Create: `docs/adr/0004-replaceable-agent-runtime.md`

**Interfaces:**
- Consumes: Master PRD §25 ADR register ("001–003 Local-first hybrid...", "004–006 Replaceable agent adapter...").
- Produces: `docs/adr/` as the source-of-truth directory `AGENTS.md` already names; later phases add ADRs here (e.g., auth approach in PLT-4) rather than inventing a new location.

- [ ] **Step 1: Write ADR 0001 — Local-first hybrid architecture**

Each ADR uses the same four sections: `## Status` (Accepted), `## Context`, `## Decision`, `## Consequences`. For 0001: context = private production data must stay on the Mac Studio per the PRD's deployment principle; decision = Mac-native + Docker Compose hybrid, public hosting receives only approved artifacts; consequences = no direct public exposure of DB/agent/model server ports.

- [ ] **Step 2: Write ADR 0002 — Modular monolith, not microservices**

Context = `AGENTS.md`'s own principle ("Build a modular monolith before microservices"); decision = one FastAPI app + isolated workers, not a service mesh; consequences = `apps/api` and `apps/worker` share the root `uv` environment (already reflected in `[tool.uv.workspace] members = []`).

- [ ] **Step 3: Write ADR 0003 — Custom project-centric UX over off-the-shelf chat UI**

Context = PRD §02 information architecture (Home → Studio → Projects → Workspace); decision = build the project workspace in `apps/web` with `@assistant-ui/react` as the conversation primitive, not a generic chatbot template; consequences = UI work in PLT-7 follows this IA.

- [ ] **Step 4: Write ADR 0004 — Replaceable agent runtime adapter**

Context = PRD's `AgentRuntime` contract and "Keep agent runtime adapters interchangeable" principle; decision = Hermes sits behind a typed adapter interface (`start`/`events`/`cancel`), never called directly from routers; consequences = swapping agent runtimes later touches only the adapter (built in PLT-5).

- [ ] **Step 5: Verify**

Run: `grep -L "## Consequences" docs/adr/*.md`
Expected: empty output (every ADR has all four sections).

- [ ] **Step 6: Commit**

```bash
git add docs/adr/
git commit -m "add ADRs 0001-0004 for R0 foundation decisions"
```

---

### Task 3: `.env.example`

**Files:**
- Create: `.env.example`

**Interfaces:**
- Consumes: the key names (not values) already in `.env`.
- Produces: the onboarding template later phases' README/setup instructions will point to.

- [ ] **Step 1: Create `.env.example` with every key from `.env`, placeholder values only**

Same section comments and key order as `.env` (`# Application`, `# PostgreSQL`, `# Redis`, `# AI Providers`, `# Local AI`, `# PGAdmin`); every value is a placeholder like `changeme` or `sk-...` — never the real value.

- [ ] **Step 2: Verify key parity**

Run: `diff <(grep -oE '^[A-Z_]+=' .env | sort) <(grep -oE '^[A-Z_]+=' .env.example | sort)`
Expected: empty diff (identical key sets).

- [ ] **Step 3: Verify no real secret leaked**

Run: `diff .env .env.example | grep '^<' | grep -vE '^< *(#|$)'`
Expected: every line differs from `.env` (i.e. no line in `.env.example` matches a real value from `.env`) — manually confirm no accidental copy-paste.

- [ ] **Step 4: Commit**

```bash
git add .env.example
git commit -m "add .env.example onboarding template"
```

---

### Task 4: Web test harness (vitest + playwright) + first passing tests

**Files:**
- Create: `apps/web/vitest.config.ts`
- Create: `apps/web/vitest.setup.ts`
- Create: `apps/web/src/lib/utils.test.ts`
- Create: `apps/web/playwright.config.ts`
- Create: `apps/web/tests/e2e/smoke.spec.ts`

**Interfaces:**
- Consumes: the existing `apps/web/src/lib/utils.ts` (`cn` helper) and the default Next.js page at `/` (still the `create-next-app` template at this point — PLT-7 replaces it later).
- Produces: the `vitest`/`playwright` configs that PLT-7's real component/E2E tests extend.

- [ ] **Step 1: Write the failing vitest test**

```typescript
// apps/web/src/lib/utils.test.ts
import { describe, expect, it } from "vitest";
import { cn } from "./utils";

describe("cn", () => {
  it("merges class names and drops falsy values", () => {
    expect(cn("a", false && "b", "c")).toBe("a c");
  });
});
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pnpm -C apps/web exec vitest run src/lib/utils.test.ts`
Expected: FAIL — no vitest config exists yet (jsdom/environment not set up), or the command errors outright.

- [ ] **Step 3: Implement `apps/web/vitest.config.ts`**

Use `vitest/config`'s `defineConfig`, `environment: "jsdom"`, `setupFiles: ["./vitest.setup.ts"]`, and the same `@/*` → `./src/*` path alias as `tsconfig.json`. `vitest.setup.ts` imports `@testing-library/jest-dom` (already a devDependency).

- [ ] **Step 4: Run test to verify it passes**

Run: `pnpm -C apps/web exec vitest run`
Expected: PASS — `1 passed`.

- [ ] **Step 5: Write the failing Playwright smoke test**

```typescript
// apps/web/tests/e2e/smoke.spec.ts
import { test, expect } from "@playwright/test";

test("home page responds", async ({ page }) => {
  await page.goto("/");
  await expect(page).toHaveTitle(/.*/);
});
```

- [ ] **Step 6: Run test to verify it fails**

Run: `pnpm -C apps/web exec playwright test`
Expected: FAIL — no `playwright.config.ts` exists, so Playwright has no `baseURL`/`webServer` to run against.

- [ ] **Step 7: Implement `apps/web/playwright.config.ts`**

Set `testDir: "./tests/e2e"`, `use: { baseURL: "http://localhost:3000" }`, and a `webServer` block running `pnpm dev` with `url: "http://localhost:3000"`, `reuseExistingServer: !process.env.CI`.

- [ ] **Step 8: Run test to verify it passes**

Run: `pnpm -C apps/web exec playwright test`
Expected: PASS — `1 passed` (Playwright starts the dev server itself).

- [ ] **Step 9: Commit**

```bash
git add apps/web/vitest.config.ts apps/web/vitest.setup.ts apps/web/src/lib/utils.test.ts apps/web/playwright.config.ts apps/web/tests/e2e/smoke.spec.ts
git commit -m "add vitest and playwright harness with smoke tests"
```

---

### Task 5: CI workflow

**Files:**
- Create: `.github/workflows/ci.yml`

**Interfaces:**
- Consumes: `uv run pytest`/`ruff check`/`pyright` (Task 1 + root config) and `pnpm -C apps/web {lint,exec vitest run,exec playwright test}` (Task 4).
- Produces: the single CI entry point every later issue's PR runs against.

- [ ] **Step 1: Write `.github/workflows/ci.yml`**

Two jobs, `api` and `web`, both triggered on `pull_request` and `push` to `main`. `api` job: checkout, set up `uv`, `uv sync`, `uv run ruff check .`, `uv run pyright`, `uv run pytest`. `web` job: checkout, set up `pnpm`/Node, `pnpm -C apps/web install`, `pnpm -C apps/web lint`, `pnpm -C apps/web exec vitest run`, `pnpm -C apps/web exec playwright install --with-deps`, `pnpm -C apps/web exec playwright test`. No deploy/publish step in either job. No repository secrets referenced — every env value the jobs need is a committed placeholder (reuse `.env.example`'s values, copied into a `.env` the job creates in a step, never the real `.env`).

- [ ] **Step 2: Verify locally**

Run each command from Step 1 locally in sequence (`uv run ruff check .`, `uv run pyright`, `uv run pytest`, `pnpm -C apps/web lint`, `pnpm -C apps/web exec vitest run`, `pnpm -C apps/web exec playwright test`).
Expected: every command exits 0.

- [ ] **Step 3: Commit**

```bash
git add .github/workflows/ci.yml
git commit -m "add CI workflow for api and web"
```

---

### Task 6: Remove the empty `apps/web/pyproject.toml` stub

**Files:**
- Delete: `apps/web/pyproject.toml`

**Interfaces:**
- Consumes: nothing (the file has `dependencies = []` and is not referenced by any build step).
- Produces: nothing new; this is a cleanup-only task.

- [ ] **Step 1: Confirm nothing references the file**

Run: `grep -rn "apps/web/pyproject" . --include="*.yml" --include="*.toml" --include="*.json" --include="*.md" 2>/dev/null`
Expected: no matches outside this plan itself.

- [ ] **Step 2: Delete the file**

Run: `git rm apps/web/pyproject.toml`

- [ ] **Step 3: Verify the web app still builds**

Run: `pnpm -C apps/web build`
Expected: build succeeds (proves no tool silently depended on the stub).

- [ ] **Step 4: Commit**

```bash
git commit -m "remove unused apps/web/pyproject.toml stub"
```

---

## Self-review notes

- **Spec coverage:** all five Phase 0 bullets from the approved plan (ADRs, `.env.example`, test scaffolding, CI, stub cleanup) map to Tasks 1–6 above.
- **Type consistency:** n/a — no shared functions/types cross task boundaries in this plan; each task's output is a config file or doc, not an API other tasks call.
- **Proportion:** this plan is scaffolding-heavy by nature (configs, not logic); steps are kept to exact file/command/expected-output, no filled-in bodies beyond what the step already fixes.
