# Production Quality Checklist

Use this reference for audits, launch readiness, performance work, security reviews, and CI/CD design.

## Performance
- Measure before and after changes with production builds.
- Use Server Components to reduce client JavaScript.
- Keep Client Component islands small.
- Use `next/image` for responsive images, explicit sizes, useful alt text, and remote host allowlists.
- Use `next/font` or a deliberate font loading strategy.
- Lazy-load heavy client-only components when they are not critical.
- Review third-party scripts and analytics cost.
- Use bundle analysis for suspicious growth.
- Stream slow sections behind Suspense.
- Cache only data that satisfies the freshness contract.

## SEO and shareability
- Unique title and description for each indexable route.
- Canonical URLs when duplicate paths exist.
- Open Graph and social card images for important pages.
- Sitemap and robots rules.
- Structured data for products, articles, breadcrumbs, events, or organizations when applicable.
- Avoid rendering important indexable content only after client-side effects.
- Preserve URLs and redirects during migrations.

## Accessibility
- Semantic HTML before custom widgets.
- Keyboard navigation for all interactive paths.
- Visible focus states.
- Proper labels, descriptions, and error messages for forms.
- Dialogs trap focus and restore focus.
- Landmarks and headings create a navigable document outline.
- Color contrast meets target standard.
- Motion respects `prefers-reduced-motion`.
- Loading and error states are announced when needed.

## Security
- Validate and coerce every untrusted input: params, search params, form data, JSON, headers, cookies, webhook bodies.
- Enforce authorization server-side on reads and writes.
- Keep secrets on the server. Never expose private env vars without the public prefix required by the framework.
- Use provider-recommended webhook signature verification.
- Protect against SSRF when fetching user-provided URLs.
- Limit uploads by size and type, and store outside executable paths.
- Use CSRF-aware mutation design, especially for cookie-based auth.
- Add rate limits for login, signup, password reset, public APIs, and expensive actions.
- Set security headers where appropriate.
- Scan dependencies and keep upgrade notes.

## Testing pyramid
- Unit tests for pure business logic, validators, formatters, and authorization helpers.
- Component tests for interactive UI and forms.
- Server tests for data helpers and mutations with mocked or test database layers.
- Route Handler tests for HTTP status, validation, auth, and error shapes.
- E2E tests for critical user journeys.
- Accessibility tests for important screens.
- Visual regression only where UI stability justifies the maintenance cost.

Recommended scripts:
```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint",
    "lint:fix": "eslint --fix",
    "typecheck": "tsc --noEmit",
    "test": "vitest run",
    "test:e2e": "playwright test"
  }
}
```

## CI/CD
A basic pull request gate should run:
1. Install with a frozen lockfile.
2. Typecheck.
3. Lint.
4. Unit/integration tests.
5. Production build.
6. E2E smoke tests for critical flows if runtime cost is acceptable.

Deployment checklist:
- Environment variables documented and validated at startup.
- Database migrations planned.
- Preview environment works.
- Rollback path known.
- Error reporting configured.
- Logs include request or correlation IDs.
- Health checks exist for external dependencies where relevant.

## Observability
Instrument the boring things first:
- Error rate by route.
- Slow server renders and Route Handlers.
- External API latency and failures.
- Database query duration.
- Cache hit/miss and revalidation signals where available.
- Auth failures and rate limit events.
- Webhook processing results.

## Production review output template
Use this structure for audit reports:

```md
# Next.js Production Review

## Executive summary
- Overall readiness: green/yellow/red
- Top 3 risks
- Top 3 quick wins

## Findings
### 1. [Finding]
Impact: [user, business, security, performance]
Evidence: [file, route, script, metric]
Recommendation: [specific fix]
Verification: [command or test]

## Route and data matrix
| Route | Rendering | Data source | Cache policy | Auth | Risk |

## Launch checklist
- [ ] Typecheck
- [ ] Lint
- [ ] Tests
- [ ] Build
- [ ] Env validation
- [ ] Monitoring
- [ ] Rollback
```
