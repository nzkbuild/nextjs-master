# Next.js Mastery Map

Last checked against official Next.js docs and release notes on 2026-04-28.

## Mastery principle
Do not treat Next.js mastery as memorizing file names. A strong Next.js engineer can choose rendering modes, component boundaries, data flow, caching, security boundaries, tests, and deployment strategy for a real product under change.

## The true skill tree

### 1. Web and React foundation
- TypeScript for props, route params, form schemas, server responses, and shared domain models.
- Modern JavaScript async behavior, modules, promises, fetch, URL, Request, Response, AbortController, streams, and cookies.
- React fundamentals: composition, state placement, effects discipline, Suspense, error boundaries, forms, accessibility, and performance mental models.
- Git, package managers, environment variables, debugging, and reproducible scripts.

### 2. Modern Next.js core
- App Router file conventions: `layout`, `page`, `template`, `loading`, `error`, `not-found`, `route`, `default`, route groups, dynamic segments, parallel routes, and intercepting routes.
- React Server Components by default, with minimal Client Component islands.
- Navigation with `Link`, redirects, not found handling, search params, route params, and shared layouts.
- Metadata, Open Graph, icons, sitemaps, robots, canonical URLs, image and font optimization.
- Route Handlers for HTTP endpoints and Server Functions/Actions for UI-originated mutations.

### 3. Rendering, data, and cache mastery
- Static, dynamic, streaming, and partially prerendered UI tradeoffs.
- Cache Components and `use cache` patterns where available in the target Next.js version.
- `fetch` caching behavior, cache tags, path revalidation, request memoization, and router cache implications.
- Suspense boundaries that turn waiting into designed loading states.
- Runtime choice: Node.js by default, Edge only when the dependencies and latency profile truly fit.

### 4. Full-stack product work
- Database access, validation, auth, authorization, webhooks, file uploads, email, queues, payments, and rate limiting.
- API design with typed schemas, consistent errors, idempotency, and observability.
- Multi-tenant SaaS patterns: org boundaries, RBAC, billing, audit logs, invitations, usage limits, and data isolation.

### 5. Production excellence
- Core Web Vitals, bundle analysis, partial hydration discipline, lazy loading, image/font strategy, and caching measurements.
- Accessibility beyond checkboxes: keyboard paths, focus management, landmarks, forms, errors, reduced motion, and color contrast.
- Security: secret hygiene, input validation, CSRF posture, SSRF protection, webhook signatures, file type limits, upload scanning, authz checks, headers, and dependency scanning.
- Testing: unit, component, route handler, server action, integration, E2E, accessibility, visual regression when useful.
- Deployment, monitoring, logging, tracing, error reporting, rollback, preview environments, migrations, and incident handling.

### 6. Migration and legacy judgment
- Know Pages Router APIs for maintenance: API Routes, `getStaticProps`, `getServerSideProps`, `getStaticPaths`, `_app`, `_document`, and custom error pages.
- Do not teach legacy APIs as the center of modern App Router mastery.
- Migrate incrementally, proving parity with tests and preserving route behavior.

## Updated 30-day mastery plan

### Week 1: foundation that actually pays rent
Day 1: TypeScript setup, strict types, module aliases, package scripts, editor and Git hygiene.
Artifact: a typed utility package with tests.

Day 2: Modern async JavaScript and Web APIs: `fetch`, Request, Response, URL, cookies, headers, AbortController.
Artifact: small typed HTTP client plus error model.

Day 3: React composition, props, state placement, controlled forms, accessibility basics.
Artifact: accessible form with validation and keyboard paths.

Day 4: React performance and effects: avoid unnecessary effects, memoize only with evidence, understand Suspense and error boundaries.
Artifact: component with loading, error, and empty states.

Day 5: Styling system: Tailwind or CSS Modules, design tokens, responsive layout, dark mode, reduced motion.
Artifact: reusable layout shell.

Day 6: Testing foundation: Vitest or Jest, Testing Library, Playwright basics, MSW or route mocks.
Artifact: test suite covering a form and route interaction.

Day 7: Create a modern Next.js app and map the generated structure.
Artifact: repo with TypeScript, lint, format, test, typecheck, build scripts.

### Week 2: App Router fluency
Day 8: App Router file conventions, route groups, nested layouts, templates, loading and error files.
Artifact: dashboard route tree.

Day 9: Server Components vs Client Components. Move interactivity to leaf islands.
Artifact: refactor a page to reduce client JavaScript.

Day 10: Dynamic routes, route params, search params, `redirect`, `notFound`, and typed params.
Artifact: product detail and filtered list pages.

Day 11: Navigation UX: `Link`, active nav, pending states, prefetch implications, shared layouts.
Artifact: app shell with resilient navigation.

Day 12: Metadata, icons, sitemap, robots, Open Graph, canonical URLs.
Artifact: SEO-ready marketing page and dynamic detail metadata.

Day 13: Images, fonts, scripts, MDX or content collections if relevant.
Artifact: content page with optimized media.

Day 14: Advanced routing: parallel routes, intercepting routes, modals, route groups, and colocation.
Artifact: modal detail route over a list page.

### Week 3: full-stack Next.js
Day 15: Data fetching and rendering modes. Decide static, dynamic, streaming, cached, or request-time behavior.
Artifact: data matrix for all routes.

Day 16: Server Functions/Actions for mutations, forms, optimistic UI, validation, and revalidation.
Artifact: create/edit/delete flow with Zod validation.

Day 17: Route Handlers for API contracts, webhooks, health checks, and external clients.
Artifact: typed JSON endpoint plus webhook receiver.

Day 18: Database access with Prisma, Drizzle, or another typed layer. Transactions and migrations.
Artifact: persisted CRUD feature.

Day 19: Authentication and authorization. Distinguish identity, session, permissions, ownership, and tenant boundaries.
Artifact: protected dashboard with RBAC checks.

Day 20: Proxy, headers, cookies, redirects, rewrites, and request-boundary logic.
Artifact: locale or experiment routing through `proxy.ts`.

Day 21: File uploads, email, background jobs, rate limits, and idempotency.
Artifact: production-safe upload or notification workflow.

### Week 4: production, scale, and craft
Day 22: Cache Components, `use cache`, tags, revalidation, PPR, Suspense, and router cache behavior.
Artifact: page with static shell and streamed dynamic section.

Day 23: Bundle analysis, lazy loading, `next/image`, `next/font`, script strategy, and third-party cost review.
Artifact: before/after performance report.

Day 24: Security review: secrets, input validation, authz, CSRF posture, SSRF, uploads, webhooks, headers, dependencies.
Artifact: threat model plus fixed findings.

Day 25: Testing pyramid: unit, integration, server, route handler, E2E, accessibility.
Artifact: CI-friendly test suite.

Day 26: Observability: structured logs, error reporting, tracing, metrics, slow route investigation.
Artifact: debug playbook for a failing production route.

Day 27: Deployment: Vercel, self-hosting tradeoffs, env vars, preview branches, migrations, rollback.
Artifact: production deployment checklist.

Day 28: Build a realistic SaaS slice: auth, orgs, CRUD, billing placeholder, admin, audit log, and settings.
Artifact: working deployed app.

Day 29: Polish: accessibility pass, SEO pass, performance pass, responsive QA, edge cases, empty states.
Artifact: launch candidate.

Day 30: Ship and explain: final deploy, README, architecture decision record, demo video script, LinkedIn/GitHub writeup.
Artifact: public portfolio project with production notes.

## Capstone options
- Multi-tenant project tracker with organizations, roles, audit logs, activity feed, and invitations.
- Commerce admin with products, inventory, orders, webhooks, image uploads, and analytics.
- Learning platform with MDX content, progress tracking, quizzes, search, and admin publishing.
- Internal dashboard with RSC-heavy data pages, streaming charts, server mutations, and RBAC.

## Mastery rubric
A learner is approaching mastery when they can:
- Explain why a route is static, dynamic, cached, streamed, or partially prerendered.
- Remove unnecessary Client Components and measure the result.
- Design safe mutations with validation, authz, idempotency, and revalidation.
- Debug hydration, caching, routing, and deployment issues without superstition.
- Migrate Pages Router code incrementally without breaking URLs or SEO.
- Ship a deployed app with tests, monitoring, accessibility, and a rollback story.
