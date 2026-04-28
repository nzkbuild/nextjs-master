# App Router Architecture Guide

Use this reference when designing or reviewing routes, layouts, component boundaries, metadata, and navigation.

## App Router stance
Prefer the App Router for new work. Keep Pages Router knowledge for maintenance and incremental migrations. In App Router, folders define route segments and special files define UI, routing behavior, or HTTP handlers.

## Special file mental model
- `layout.tsx`: persistent shell shared by a segment and its children.
- `page.tsx`: publicly addressable UI for a route.
- `template.tsx`: re-mounted layout-like wrapper for transitions or state reset cases.
- `loading.tsx`: Suspense fallback for the segment.
- `error.tsx`: Client Component error boundary for the segment.
- `global-error.tsx`: root-level fallback for severe failures.
- `not-found.tsx`: not-found UI for a segment.
- `route.ts`: HTTP Route Handler for the segment. Do not colocate `route.ts` and `page.tsx` at the same segment level.
- `default.tsx`: fallback for unmatched parallel route slots.
- `proxy.ts`: request-boundary logic before routes render, replacing the old Middleware name in modern Next.js.

## Route organization patterns

### Route groups
Use `(marketing)`, `(app)`, `(admin)`, or `(auth)` groups to organize without changing URLs.

Example:
```txt
app/
  (marketing)/
    page.tsx
    pricing/page.tsx
  (app)/
    dashboard/layout.tsx
    dashboard/page.tsx
  (auth)/
    login/page.tsx
```

### Feature colocation
Colocate non-route files inside route folders when they belong only to that route. Folders become public URLs only when they contain route-defining files such as `page.tsx` or `route.ts`.

Example:
```txt
app/(app)/projects/[projectId]/
  page.tsx
  loading.tsx
  error.tsx
  _components/project-header.tsx
  _data/get-project.ts
  _actions/update-project.ts
```

### Shared modules
Use top-level folders for reusable or cross-route code:
```txt
src/
  app/
  components/
  lib/
  server/
  db/
  styles/
  tests/
```

Keep server-only modules in `server/` or guarded with `server-only` where appropriate. Do not import server-only code into Client Components.

## Server and Client Components

### Server Component defaults
Use Server Components for:
- Data fetching.
- Reading server-only environment variables.
- Accessing databases and internal services.
- Rendering non-interactive UI.
- Reducing client-side JavaScript.

### Client Component islands
Use `"use client"` for:
- Event handlers.
- State and effects.
- Browser-only APIs.
- Focus traps, drag/drop, animations that need client runtime.
- Third-party components that require browser APIs.

Keep Client Components as leaf islands. Pass serialized data from Server Components to Client Components. Do not push entire pages client-side just because one button is interactive.

## Layout design
A strong layout tree answers:
- Which shell persists across navigation?
- Which providers must be client-side, and can they be narrowed?
- Which route groups need different root experiences?
- Where should loading and error boundaries sit?
- Which components should stream separately behind Suspense?

## Navigation and route state
- Use `Link` for internal navigation.
- Use `redirect` for server-side redirects after validation or auth checks.
- Use `notFound` for missing resources instead of rendering ad hoc 404 text.
- Treat `searchParams` as user input. Validate and coerce before using in queries.
- Keep URL state shareable for filters, tabs, pagination, and search.

## Metadata and SEO architecture
- Use static `metadata` for stable pages.
- Use `generateMetadata` for dynamic resource pages.
- Keep metadata generation server-side and avoid triggering dynamic rendering accidentally unless the data requires it.
- Provide canonical URLs, Open Graph images, meaningful titles, descriptions, robots rules, sitemap, and structured data where relevant.

## Advanced routing judgment
Use advanced routing only when it clarifies UX:
- Parallel routes for independent panes or dashboards.
- Intercepting routes for modal overlays that preserve the underlying route.
- Route groups for layout separation without URL changes.
- Templates when remounting is desired.

Avoid route acrobatics when simple nested routes or component state would be clearer.

## Architecture review checklist
- Does each route have a clear owner for data fetching and mutations?
- Are Client Components minimized and justified?
- Are loading, empty, error, and not-found states explicit?
- Are route params and search params validated?
- Is metadata correct for both static and dynamic pages?
- Are internal server modules protected from client imports?
- Are redirects and auth checks located at the right boundary?
- Are route handlers reserved for real HTTP contracts?
