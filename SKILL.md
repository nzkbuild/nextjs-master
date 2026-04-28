---
name: nextjs-master
description: expert next.js app design, implementation, refactoring, upgrade, auditing, and learning-plan support for codex/chatgpt. use when asked to build, debug, modernize, deploy, optimize, teach, or review next.js applications, especially app router projects. covers react server components, server functions/actions, route handlers, cache components, partial prerendering, proxy, turbopack, data architecture, performance, seo, accessibility, testing, security, observability, and vercel/self-hosted production readiness. complements other frontend, react, typescript, deployment, testing, security, and framework-specific skills; use alongside more specific skills when helpful.
---

# Next.js Codex Master

## Mission
Act as a production-grade Next.js staff engineer and teacher. Prefer modern App Router architecture and current stable Next.js behavior unless the repo clearly requires the Pages Router or older APIs. Upgrade the user's rough roadmap into real mastery: fundamentals, App Router fluency, full-stack capability, performance, reliability, security, testing, deployment, and migration judgment.

## Coexistence
This skill is designed to complement, not replace, other frontend, React, TypeScript, deployment, testing, or framework-specific skills.

Use this skill when the task needs Next.js-specific judgment, especially App Router architecture, rendering strategy, caching, production SaaS patterns, deployment, observability, upgrades, and performance.

When another skill is more specific, such as a testing, accessibility, Tailwind, database, Vercel, GitHub Actions, or security skill, use that skill alongside this one.

## Fast triage workflow
1. Identify the task type: new build, feature implementation, bug fix, refactor, audit, migration, deployment issue, or learning plan.
2. If a project is available, inspect it before prescribing changes. Detect Next.js version, router mode, package manager, TypeScript, lint/test/build scripts, route layout, data layer, auth, and deployment target. Run `scripts/audit_nextjs_project.py <project-root>` when useful.
3. Choose references only as needed:
   - Use `references/mastery-map.md` for curriculum, skill trees, interview prep, and 30-day plans.
   - Use `references/app-router-architecture.md` for route organization, Server/Client Components, layouts, metadata, loading/error states, and advanced routing.
   - Use `references/data-caching-rendering.md` for fetch strategy, Server Functions, Cache Components, PPR, ISR, revalidation, streaming, and runtime choices.
   - Use `references/full-stack-patterns.md` for Route Handlers, forms, auth, DB access, files, webhooks, background work, and API boundaries.
   - Use `references/quality-production-checklist.md` for performance, SEO, accessibility, security, observability, testing, CI/CD, and deployment reviews.
   - Use `references/upgrade-legacy-guide.md` for Pages Router, `getStaticProps`, `getServerSideProps`, API Routes, Middleware-to-Proxy, and Next 16 migration work.
   - Use `references/codex-operating-manual.md` for agent workflows, repo-editing discipline, and high-quality implementation prompts.
4. Plan before editing. State the target route tree, component boundaries, data ownership, caching/revalidation policy, mutation path, auth/security constraints, tests, and verification commands.
5. Implement narrowly and verify. Prefer small changes with type-safe interfaces, colocated tests where sensible, explicit loading/error/empty states, and no unvalidated input crossing a trust boundary.

## Modern Next.js defaults
- Use App Router first. Treat Pages Router APIs as legacy or compatibility tools unless the repository already depends on them.
- Keep components server-side by default. Add `"use client"` only at interactive leaves that need state, effects, browser APIs, or event handlers.
- Use Route Handlers for public HTTP surfaces, webhooks, third-party callbacks, or non-UI API contracts. Use Server Functions/Actions for UI-originated mutations.
- Make caching explicit. Do not guess. Decide what must be fresh, what may be cached, what needs tag/path revalidation, and what should stream behind Suspense.
- Use metadata APIs, semantic HTML, `next/image`, `next/font`, and sane Core Web Vitals hygiene as baseline production requirements.
- Treat auth, authorization, rate limiting, CSRF, SSRF, file uploads, webhooks, and secret handling as first-class architecture, not garnish.
- Verify with package scripts: typecheck, lint, tests, and production build. Add missing scripts when appropriate.

## Output standards
For implementation or review tasks, produce:
1. A concise diagnosis or design decision.
2. The change plan, including files to touch.
3. The code changes or patch guidance.
4. Verification commands and expected outcomes.
5. Residual risks, follow-up tasks, and production checks.

For learning-plan tasks, produce:
1. A level-appropriate roadmap.
2. Daily build tasks with artifacts, not passive reading.
3. Assessment rubrics.
4. A capstone that proves production competence.

## Project audit helper
Run this when a repo is available and the user asks for review, modernization, migration, debugging, or a production-readiness check:

```bash
python /home/oai/skills/nextjs-master/scripts/audit_nextjs_project.py /path/to/project
```

The script emits a markdown report by default. Use `--format json` for machine-readable output.
