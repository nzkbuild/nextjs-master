# Full-Stack Next.js Patterns

Use this reference when implementing product features that cross UI, server, database, auth, API, and deployment boundaries.

## Feature design template
Before coding a full-stack feature, answer:
1. What user action or external event triggers it?
2. Which route renders it?
3. Which data is read, from where, and with what freshness?
4. Which mutation writes data, and who is authorized to do it?
5. Which cache entries, paths, or tags must be revalidated?
6. Which errors can happen and how does the UI show them?
7. Which tests prove the critical path?
8. Which logs or metrics will help debug production failures?

## Forms and mutations
Preferred pattern:
- Server-render the page with current data.
- Use a progressively enhanced form when possible.
- Validate with a shared schema, but always enforce on the server.
- Execute mutation in a Server Function/Action.
- Check auth and resource ownership inside the mutation.
- Revalidate only affected data.
- Return field errors and form-level errors in a typed shape.

Example server action skeleton:
```ts
"use server"

import { revalidatePath } from "next/cache"
import { z } from "zod"
import { requireUser } from "@/server/auth"
import { db } from "@/server/db"

const Schema = z.object({
  name: z.string().min(1).max(80),
})

export async function updateProject(projectId: string, formData: FormData) {
  const user = await requireUser()
  const parsed = Schema.safeParse({ name: formData.get("name") })
  if (!parsed.success) {
    return { ok: false, fieldErrors: parsed.error.flatten().fieldErrors }
  }

  await assertCanEditProject(user.id, projectId)
  await db.project.update({ where: { id: projectId }, data: parsed.data })
  revalidatePath(`/projects/${projectId}`)
  return { ok: true }
}
```

## Route Handler skeleton
Use for public HTTP contracts and integration surfaces.

```ts
import { z } from "zod"

const Body = z.object({ id: z.string(), event: z.string() })

export async function POST(request: Request) {
  const signature = request.headers.get("x-provider-signature")
  const rawBody = await request.text()

  if (!verifySignature(rawBody, signature)) {
    return Response.json({ error: "invalid signature" }, { status: 401 })
  }

  const parsed = Body.safeParse(JSON.parse(rawBody))
  if (!parsed.success) {
    return Response.json({ error: "invalid body" }, { status: 400 })
  }

  await handleEvent(parsed.data)
  return Response.json({ ok: true })
}
```

## Authentication and authorization
Separate these concerns:
- Authentication: who is the user?
- Session: how is identity represented on each request?
- Authorization: what can this user do to this resource?
- Tenancy: which organization, workspace, or account owns the data?
- Auditing: what sensitive action happened, and who did it?

Rules:
- Do not rely on hidden buttons for authorization.
- Check ownership and permission in every mutation and sensitive read.
- Keep admin checks explicit.
- Avoid placing full auth logic in Proxy. Proxy can redirect or gate simple flows, but slow session or DB checks belong closer to the route/server logic.
- Use secure cookies and provider-recommended session settings.

## Database access
- Keep database clients server-only.
- Use transactions for multi-write invariants.
- Add indexes for common filters and joins.
- Paginate large lists.
- Avoid leaking raw database rows if they contain internal fields.
- Treat migrations as deploy steps with rollback thinking.

## File uploads
A production upload flow needs:
- Size limits.
- MIME and extension validation.
- Server-side authorization.
- Malware scanning or provider scanning when risk warrants it.
- Signed URLs or controlled upload endpoints.
- Stored metadata with owner, checksum, size, and content type.
- Background processing for expensive transforms.

## Webhooks
Webhook handlers should:
- Verify signatures using the raw body.
- Be idempotent.
- Store event IDs to prevent duplicate processing.
- Return quickly and move expensive work to a queue when needed.
- Log provider event IDs and correlation IDs.
- Handle out-of-order events.

## Background work
Next.js request handlers are not a queue. Use provider-supported background jobs, durable queues, scheduled functions, cron, or workers for:
- Email batches.
- Image/video processing.
- Long AI calls.
- Webhook fanout.
- Analytics aggregation.
- Retrying flaky external APIs.

## API design
For APIs consumed outside the UI:
- Version when compatibility matters.
- Use consistent error shapes.
- Validate every input boundary.
- Add rate limits and abuse protection.
- Include request IDs in logs and error responses when safe.
- Prefer typed clients generated from schemas for internal consumers.

## SaaS architecture checklist
- Organizations/workspaces are explicit in routes and data models.
- Every query is tenant-scoped.
- Invitations, roles, and membership changes are audited.
- Billing state gates paid features without hiding data unexpectedly.
- Admin routes have separate authorization checks.
- Usage limits fail gracefully.
- Data export and deletion stories are defined.
