# Upgrade and Legacy Guide

Use this reference for migrating older Next.js apps, explaining Pages Router concepts, or modernizing projects to current App Router patterns.

## First inspect, then migrate
Collect:
- Current `next`, `react`, and `react-dom` versions.
- Node.js version and deployment target.
- Package manager and lockfile.
- Whether `app/`, `pages/`, or both exist.
- Data fetching APIs in use: `getStaticProps`, `getServerSideProps`, `getStaticPaths`, API Routes.
- Middleware or Proxy file.
- Custom server, rewrites, redirects, headers, image config, webpack config.
- Test coverage for route behavior and SEO-critical pages.

## Modernization priorities
1. Upgrade dependencies using official upgrade path and codemods.
2. Make lint, typecheck, tests, and build explicit scripts.
3. Preserve current behavior with tests or smoke checks.
4. Move new features to App Router by default.
5. Migrate old routes incrementally when value exceeds risk.
6. Replace broad client-side pages with Server Component-first architecture.
7. Make caching and revalidation explicit.

## Pages Router APIs to recognize
- `pages/index.tsx`, `pages/about.tsx`: file-based pages.
- `pages/api/*.ts`: API Routes.
- `getStaticProps`: build-time static props.
- `getStaticPaths`: static paths for dynamic pages.
- `getServerSideProps`: request-time server props.
- `_app.tsx`: top-level app wrapper.
- `_document.tsx`: custom document shell.
- `next/head`: per-page head metadata.

These are valid for Pages Router maintenance, but they are not the center of modern App Router work.

## App Router replacements and equivalents
| Pages Router concept | App Router direction |
|---|---|
| `getStaticProps` | Server Component fetch plus explicit caching or static rendering |
| `getServerSideProps` | Dynamic Server Component rendering or request-time data access |
| `getStaticPaths` | `generateStaticParams` where static params are appropriate |
| API Routes | Route Handlers in `app/**/route.ts` |
| `next/head` | `metadata` export or `generateMetadata` |
| `_app` shared layout | Root and nested `layout.tsx` |
| `_document` | Root layout document structure and framework conventions |
| Middleware | Proxy in `proxy.ts` for modern Next.js naming |

## Next 16 modernization notes
- Use the official upgrade command or codemods where available.
- Minimum Node.js requirements may change by major version. Verify before upgrading production.
- Turbopack is stable and used broadly in modern Next.js development and builds.
- Middleware naming is replaced by Proxy in modern docs. Migrate `middleware.ts` to `proxy.ts` when targeting the latest conventions.
- `next build` no longer runs lint automatically in modern Next.js. Run lint as an explicit script in CI.
- For AI coding agents that support MCP, Next.js DevTools MCP can assist with upgrades and debugging.

## Migration workflow
1. Create a safety branch.
2. Add smoke tests for critical routes, metadata, redirects, auth, and API contracts.
3. Upgrade dependencies and run codemods.
4. Fix config and script changes.
5. Build and run tests.
6. Migrate one route group at a time.
7. Compare rendered HTML, metadata, redirects, auth, and data freshness.
8. Remove old code only after parity is proven.

## Route migration template
For each migrated route, write:
```md
Route: /products/[slug]
Old files: pages/products/[slug].tsx
New files: app/products/[slug]/page.tsx, app/products/[slug]/loading.tsx, app/products/[slug]/not-found.tsx
Data source: CMS product by slug
Rendering: cached product data, dynamic stock widget streamed
Revalidation: tag product:{id}, webhook from CMS
Metadata: generateMetadata from product SEO fields
Tests: smoke route, metadata, 404, draft access
Risks: canonical URL and inventory freshness
```

## Common migration traps
- Accidentally creating the same URL in `app/` and `pages/`.
- Importing server-only modules into Client Components.
- Treating `searchParams` as trusted.
- Losing metadata, canonical URLs, or redirects.
- Migrating API Routes to Server Functions when external clients still need HTTP endpoints.
- Replacing SSR with static rendering when data is user-specific.
- Moving too much into Proxy.
- Removing tests before behavior parity is proven.
