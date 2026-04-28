# Codex Operating Manual for Next.js

Use this reference when acting as a coding agent in a Next.js repository.

## Core rule
Inspect before you invent. Next.js projects are configuration-sensitive. A good agent reads the repo shape, package scripts, framework version, router mode, and existing patterns before writing code.

## Repo editing workflow
1. Map the project.
   - Read `package.json`, lockfile, `next.config.*`, `tsconfig.json`, ESLint or Biome config, test config, env examples, and route folders.
   - Detect App Router, Pages Router, or hybrid.
   - Run the audit helper when useful.
2. State assumptions.
   - Package manager.
   - Next.js version family.
   - Deployment target.
   - Auth and data layer.
   - Test commands available.
3. Plan the smallest safe change.
   - Name files to add or edit.
   - Identify server/client boundaries.
   - Identify validation, authz, caching, and revalidation.
4. Implement.
   - Follow existing style.
   - Keep imports organized.
   - Add types at boundaries.
   - Add loading, empty, error, and not-found states when route behavior needs them.
5. Verify.
   - Run the narrowest useful test first.
   - Then typecheck, lint, and build when available.
   - If a command cannot run, report why and what remains unverified.
6. Summarize.
   - Mention changed files, behavior, verification, and residual risks.

## Planning template for a feature
```md
## Plan
Route tree:
- app/(app)/projects/[projectId]/page.tsx
- app/(app)/projects/[projectId]/loading.tsx
- app/(app)/projects/[projectId]/_actions/update-project.ts

Server/client boundary:
- Page stays server-rendered.
- Edit form is a small Client Component only if pending UI requires client state.

Data:
- Read project on server with tenant-scoped query.
- Mutation validates form data and checks project membership.

Caching:
- Revalidate `/projects/[projectId]` after update.

Tests:
- Unit test schema and authorization helper.
- E2E test edit success and forbidden user.
```

## Review prompt
Use this prompt shape when asked to audit a repo:
```txt
Inspect this Next.js repository as a production reviewer. Detect router mode, Next.js version, scripts, data layer, auth, testing, deployment hints, and risky patterns. Produce prioritized findings with evidence from files, impact, concrete fixes, and verification commands. Focus on App Router correctness, Server/Client Component boundaries, caching/revalidation, security, performance, accessibility, SEO, and deploy readiness.
```

## Upgrade prompt
```txt
Upgrade this Next.js app safely to the latest stable conventions. First inspect package versions, router mode, config, scripts, and deprecated APIs. Use official codemods when appropriate. Preserve route behavior, metadata, redirects, auth, and API contracts. Make lint/typecheck/test/build scripts explicit. Migrate Middleware naming to Proxy only if compatible with the target version. Produce a migration report with changed files, commands run, and remaining risks.
```

## Build prompt
```txt
Build this feature in a modern Next.js App Router style. Keep Server Components as the default, use Client Components only for interactive leaves, validate all inputs server-side, include authz checks, choose a cache/revalidation policy, add loading/error/empty states, and update or add tests. After implementation, run the relevant verification commands and summarize what changed.
```

## Debug prompt
```txt
Debug this Next.js issue systematically. Reproduce or infer the failing route, identify whether the issue is routing, rendering, hydration, caching, auth, data fetching, runtime, build config, or deployment. Inspect the smallest relevant files first. Propose a fix, implement it narrowly, and verify with a targeted command before broader checks.
```

## Agent anti-patterns
- Do not rewrite the whole app because a local issue is confusing.
- Do not add `"use client"` to silence Server Component mistakes.
- Do not guess cache behavior without checking version and config.
- Do not move external APIs to Server Functions if non-browser clients consume them.
- Do not put secrets in client components or public env variables.
- Do not remove metadata, redirects, or tests during migration.
- Do not ignore failed verification commands.
- Do not claim success if build, lint, or tests were not run.

## Final response template after repo work
```md
Implemented [feature/fix/refactor].

Changed:
- `path/file.tsx`: [brief]
- `path/file.ts`: [brief]

Verified:
- `pnpm test ...` passed
- `pnpm typecheck` passed

Notes:
- [risk or follow-up]
```
