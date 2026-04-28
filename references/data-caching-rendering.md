# Data, Caching, and Rendering Guide

Use this reference when deciding how a route gets data, how fresh that data must be, and how the UI should render while waiting.

## Start with the data freshness matrix
For each route or component, classify data:

| Data type | Example | Default strategy |
|---|---|---|
| Build-time stable | docs, marketing copy | static or cached |
| Rarely changing | product catalog, blog posts | cached with tag/path revalidation |
| User-specific | account dashboard, settings | request-time dynamic |
| Highly volatile | notifications, stock, live metrics | dynamic, polling, streaming, or realtime |
| Mutated by current UI | forms, CRUD | Server Function/Action plus revalidation |
| External contract | webhook, public API | Route Handler with validation and observability |

Do not add caching because it sounds fast. Add caching because the freshness contract permits it.

## Rendering options
- Static rendering: fastest when data can be reused safely.
- Dynamic rendering: needed for request-time data, auth-sensitive content, personalized output, or uncached services.
- Streaming: split slow sections behind Suspense so the shell can render earlier.
- Partial Prerendering: combine static shell and streamed dynamic holes where supported by the active Next.js version and configuration.
- Cache Components: use explicit cache directives and policies in modern Next.js when the project uses this model.

## Server data fetching
Prefer server-side data fetching in Server Components. Keep database access and secret-backed API calls on the server. Use typed helper functions that validate input and return UI-ready domain shapes.

Pattern:
```ts
import { z } from "zod"
import { db } from "@/server/db"

const Params = z.object({ projectId: z.string().uuid() })

export async function getProject(raw: unknown) {
  const { projectId } = Params.parse(raw)
  const project = await db.project.findUnique({ where: { id: projectId } })
  return project
}
```

## Server Functions and Actions
Use Server Functions/Actions for mutations initiated by the UI, especially forms.

Rules:
- Mark server functions with `"use server"`.
- Validate all input on the server.
- Check authorization inside the server function, not only in UI.
- Return typed errors suitable for the client state model.
- Revalidate relevant paths or tags after mutation.
- Consider idempotency for retries and double submits.
- Do not treat Server Functions as private. They are reachable by network requests.

## Route Handlers
Use Route Handlers for:
- Webhooks.
- Public or third-party API endpoints.
- Health checks.
- File upload callbacks.
- Non-UI clients such as mobile apps or integrations.

Rules:
- Validate method, headers, body, query params, and auth.
- Use the Web Request and Response APIs.
- Return consistent status codes and response shapes.
- Add logging and tracing around external contracts.
- Never trust webhook bodies without signature verification when the provider supports it.

## Cache Components and `use cache`
For projects on modern Next.js with Cache Components enabled, prefer explicit caching:
- Cache reusable data functions or components that are safe to reuse.
- Define cache life by business freshness, not guesswork.
- Use cache tags for resources that need targeted invalidation.
- Keep personalized data outside shared caches.
- Combine cached static shells with Suspense for dynamic sections.

Checklist before caching:
1. Is the output identical for all users who may receive it?
2. Does it contain cookies, auth, tenant data, drafts, or secrets?
3. How stale may it be?
4. What event invalidates it?
5. Is stale-while-revalidate acceptable?
6. How will this be tested in production-like conditions?

## Revalidation strategy
- Path revalidation: good when a route path should be regenerated after a mutation.
- Tag revalidation: good when many routes or components depend on the same resource type.
- Time-based revalidation: good for low-risk freshness windows.
- Manual invalidation: good for CMS publishing, admin changes, webhooks, and inventory updates.

Always document the revalidation reason near the mutation or data helper.

## Suspense and loading states
Use Suspense to design waiting:
- Put slow data behind a boundary.
- Use skeletons that match final layout dimensions.
- Do not hide important errors inside permanent loading states.
- Pair segment-level `loading.tsx` with component-level Suspense where needed.

## Runtime choice
Use Node.js runtime unless there is a clear reason to use Edge. Choose Edge only when:
- The dependency graph is Edge-compatible.
- Latency near the user matters.
- You do not need Node-only APIs.
- Cold starts, streaming, and provider limits are understood.

## Common mistakes
- Using `getServerSideProps` or `getStaticProps` in App Router. These are Pages Router APIs.
- Adding `"use client"` to a whole page to fix one interactive child.
- Caching personalized data.
- Revalidating every path after every mutation.
- Using Route Handlers for simple form mutations that belong in Server Functions.
- Putting slow auth or database work in Proxy.
- Forgetting loading, error, and empty states when adding async data.
