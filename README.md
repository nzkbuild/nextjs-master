# nextjs-master

A production-grade Agent Skill for mastering and building modern Next.js applications.

## What It Does

`nextjs-master` helps Codex and ChatGPT-compatible skill systems reason about real Next.js work with staff-engineer judgment. It is intended for deep Next.js architecture, App Router projects, rendering strategy, caching, production SaaS patterns, auth boundaries, deployment, observability, testing, upgrades, migrations, and performance reviews.

The skill includes:

- `SKILL.md` with activation guidance and operating defaults.
- `references/` with focused guidance for App Router architecture, data caching, full-stack patterns, production quality, upgrades, and learning paths.
- `scripts/audit_nextjs_project.py`, a local audit helper for inspecting Next.js repositories.
- `agents/openai.yaml` metadata for compatible agent interfaces.

## When To Use

Use this skill when the task involves:

- Designing or refactoring a Next.js App Router architecture.
- Choosing Server Component, Client Component, Server Function, Route Handler, streaming, caching, or revalidation boundaries.
- Building production SaaS flows with auth, authorization, data ownership, observability, and testing.
- Improving performance, Core Web Vitals, SEO, accessibility, or production readiness.
- Migrating from Pages Router to App Router or upgrading modern Next.js apps.
- Debugging deployment, runtime, caching, hydration, routing, or build issues.

## Installation

### Codex Local Install

Copy this folder into your Codex skills directory without renaming it:

```bash
cp -R nextjs-master "$CODEX_HOME/skills/nextjs-master"
```

If `CODEX_HOME` is not set, Codex commonly uses:

```bash
~/.codex/skills/nextjs-master
```

Restart Codex after installing so the skill can be discovered.

### Install From GitHub

Codex-compatible systems that support GitHub skill installation can install this repository or directory URL with `$skill-installer`, for example:

```text
$skill-installer install https://github.com/nzkbuild/nextjs-master/tree/main
```

Use the final repository URL after publishing.

## Coexistence

This skill is designed to complement, not replace, other frontend, React, TypeScript, deployment, testing, or framework-specific skills.

Use this skill when the task needs Next.js-specific judgment, especially App Router architecture, rendering strategy, caching, production SaaS patterns, deployment, observability, upgrades, and performance.

When another skill is more specific, such as a testing, accessibility, Tailwind, database, Vercel, GitHub Actions, or security skill, use that skill alongside this one.

## Repository Layout

```text
nextjs-master/
  SKILL.md
  README.md
  LICENSE
  agents/
  references/
  scripts/
```

## License

MIT
