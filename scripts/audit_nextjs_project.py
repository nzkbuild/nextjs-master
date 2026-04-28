#!/usr/bin/env python3
"""Audit a Next.js project for Codex/ChatGPT review workflows.

This script uses only the Python standard library. It performs static inspection and
prints either Markdown or JSON. It does not execute project code.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Iterable

TEXT_EXTENSIONS = {
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".mjs",
    ".cjs",
    ".json",
    ".md",
    ".mdx",
    ".css",
    ".scss",
    ".html",
    ".yml",
    ".yaml",
}

IGNORE_DIRS = {
    ".git",
    ".next",
    "node_modules",
    "dist",
    "build",
    "coverage",
    ".turbo",
    ".vercel",
    "out",
}

PACKAGE_MANAGERS = {
    "pnpm-lock.yaml": "pnpm",
    "yarn.lock": "yarn",
    "package-lock.json": "npm",
    "bun.lockb": "bun",
    "bun.lock": "bun",
}

SPECIAL_FILES = {
    "page": "UI route",
    "layout": "persistent layout",
    "template": "remounting template",
    "loading": "loading boundary",
    "error": "error boundary",
    "global-error": "global error boundary",
    "not-found": "not found boundary",
    "route": "route handler",
    "default": "parallel route fallback",
}


@dataclass
class Finding:
    severity: str
    title: str
    evidence: str
    recommendation: str


@dataclass
class AuditReport:
    project_root: str
    package_manager: str | None
    next_version: str | None
    react_version: str | None
    router_mode: str
    scripts: dict[str, str]
    directories: dict[str, bool]
    route_summary: dict[str, Any]
    dependency_signals: dict[str, list[str]]
    findings: list[Finding]
    notes: list[str]


def read_json(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def safe_read_text(path: Path, limit: int = 1_000_000) -> str:
    try:
        if path.stat().st_size > limit:
            return ""
        return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def iter_files(root: Path) -> Iterable[Path]:
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        current_path = Path(current)
        for file_name in files:
            path = current_path / file_name
            if path.suffix in TEXT_EXTENSIONS:
                yield path


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def detect_package_manager(root: Path) -> str | None:
    found = [name for name in PACKAGE_MANAGERS if (root / name).exists()]
    if not found:
        return None
    return PACKAGE_MANAGERS[found[0]]


def get_app_pages_dirs(root: Path) -> tuple[Path | None, Path | None]:
    candidates = [root, root / "src"]
    app_dir = next((base / "app" for base in candidates if (base / "app").is_dir()), None)
    pages_dir = next((base / "pages" for base in candidates if (base / "pages").is_dir()), None)
    return app_dir, pages_dir


def version_from_package(pkg: dict[str, Any], name: str) -> str | None:
    for section in ("dependencies", "devDependencies", "peerDependencies"):
        deps = pkg.get(section) or {}
        if name in deps:
            return str(deps[name])
    return None


def list_route_files(route_dir: Path | None, root: Path) -> list[dict[str, str]]:
    if not route_dir:
        return []
    rows: list[dict[str, str]] = []
    for path in sorted(route_dir.rglob("*")):
        if not path.is_file() or path.suffix not in {".js", ".jsx", ".ts", ".tsx"}:
            continue
        stem = path.stem
        if stem in SPECIAL_FILES or route_dir.name == "pages":
            rows.append({"file": rel(path, root), "kind": SPECIAL_FILES.get(stem, "page/API file")})
    return rows


def collect_dependency_signals(pkg: dict[str, Any]) -> dict[str, list[str]]:
    all_deps: dict[str, str] = {}
    for section in ("dependencies", "devDependencies", "peerDependencies"):
        all_deps.update(pkg.get(section) or {})

    groups = {
        "auth": ["next-auth", "@auth/core", "@clerk/nextjs", "lucia", "better-auth"],
        "database": ["prisma", "@prisma/client", "drizzle-orm", "kysely", "mongoose", "pg", "mysql2", "@vercel/postgres"],
        "validation": ["zod", "valibot", "yup", "arktype"],
        "styling": ["tailwindcss", "sass", "styled-components", "@emotion/react", "class-variance-authority"],
        "testing": ["vitest", "jest", "@testing-library/react", "playwright", "@playwright/test", "cypress", "msw"],
        "observability": ["@sentry/nextjs", "pino", "winston", "@opentelemetry/api"],
        "payments": ["stripe", "@stripe/stripe-js"],
        "state": ["zustand", "jotai", "redux", "@tanstack/react-query", "swr"],
    }
    return {group: [dep for dep in deps if dep in all_deps] for group, deps in groups.items()}


def grep_count(root: Path, pattern: str) -> tuple[int, list[str]]:
    regex = re.compile(pattern)
    count = 0
    examples: list[str] = []
    for path in iter_files(root):
        text = safe_read_text(path)
        matches = regex.findall(text)
        if matches:
            count += len(matches)
            if len(examples) < 8:
                examples.append(rel(path, root))
    return count, examples


def find_files(root: Path, names: Iterable[str]) -> list[str]:
    wanted = set(names)
    hits: list[str] = []
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for file_name in files:
            if file_name in wanted:
                hits.append(rel(Path(current) / file_name, root))
    return sorted(hits)


def has_any_script(scripts: dict[str, str], names: Iterable[str], contains: str | None = None) -> bool:
    for name in names:
        value = scripts.get(name)
        if not value:
            continue
        if contains is None or contains in value:
            return True
    return False


def audit(root: Path) -> AuditReport:
    root = root.resolve()
    pkg_path = root / "package.json"
    pkg = read_json(pkg_path) if pkg_path.exists() else {}
    scripts = {str(k): str(v) for k, v in (pkg.get("scripts") or {}).items()}
    app_dir, pages_dir = get_app_pages_dirs(root)

    if app_dir and pages_dir:
        router_mode = "hybrid app and pages routers"
    elif app_dir:
        router_mode = "app router"
    elif pages_dir:
        router_mode = "pages router"
    else:
        router_mode = "no app/pages router detected"

    config_files = find_files(root, [
        "next.config.js",
        "next.config.mjs",
        "next.config.ts",
        "next.config.cjs",
    ])
    proxy_files = find_files(root, ["proxy.ts", "proxy.js", "proxy.mjs"])
    middleware_files = find_files(root, ["middleware.ts", "middleware.js", "middleware.mjs"])
    env_examples = find_files(root, [".env.example", ".env.local.example", ".env.sample"])
    env_files = [p for p in find_files(root, [".env", ".env.local", ".env.production", ".env.development"]) if "example" not in p]
    tsconfig = (root / "tsconfig.json").exists()
    eslint_files = find_files(root, ["eslint.config.mjs", "eslint.config.js", ".eslintrc.json", ".eslintrc.js", ".eslintrc.cjs"])
    biome_files = find_files(root, ["biome.json", "biome.jsonc"])
    test_files = [rel(p, root) for p in iter_files(root) if re.search(r"(\.test|\.spec|e2e|playwright)", p.name)]

    use_client_count, use_client_examples = grep_count(root, r"['\"]use client['\"]")
    use_server_count, use_server_examples = grep_count(root, r"['\"]use server['\"]")
    legacy_gsp_count, legacy_gsp_examples = grep_count(root, r"getStaticProps|getServerSideProps|getStaticPaths")
    next_head_count, next_head_examples = grep_count(root, r"from ['\"]next/head['\"]")
    next_image_count, next_image_examples = grep_count(root, r"from ['\"]next/image['\"]")
    metadata_count, metadata_examples = grep_count(root, r"generateMetadata|export\s+const\s+metadata|metadata\s*[:=]")

    app_routes = list_route_files(app_dir, root)
    page_routes = list_route_files(pages_dir, root)
    route_handlers = [row for row in app_routes if row["file"].endswith(("route.ts", "route.js", "route.tsx", "route.jsx"))]
    api_routes = [row for row in page_routes if "/api/" in row["file"].replace("\\", "/")]

    findings: list[Finding] = []

    def add(severity: str, title: str, evidence: str, recommendation: str) -> None:
        findings.append(Finding(severity, title, evidence, recommendation))

    if not pkg:
        add("high", "No package.json found", str(pkg_path), "Run this audit at the project root or add package metadata.")

    if not version_from_package(pkg, "next"):
        add("high", "Next.js dependency not detected", "package.json dependencies", "Install or verify `next` in dependencies for a Next.js app.")

    if router_mode == "no app/pages router detected":
        add("medium", "No router directory detected", "Missing app/ and pages/", "Verify repository root or create an App Router `app/` directory for modern Next.js work.")

    if app_dir and legacy_gsp_count:
        add("high", "Legacy Pages Router data APIs detected in an App Router project", ", ".join(legacy_gsp_examples), "Use App Router data fetching, caching, `generateStaticParams`, or dynamic rendering. Keep legacy APIs only inside Pages Router files.")

    if middleware_files and not proxy_files:
        add("medium", "Middleware file uses older naming", ", ".join(middleware_files), "For modern Next.js conventions, evaluate migration from `middleware.ts` to `proxy.ts` with the official codemod and verify behavior.")

    if not tsconfig:
        add("medium", "TypeScript config not found", "tsconfig.json missing", "Use TypeScript for production Next.js projects unless there is a clear constraint.")

    if not has_any_script(scripts, ["lint"], None):
        add("medium", "No lint script", "package.json scripts", "Add an explicit lint script such as `eslint` or `biome check` and run it in CI.")
    elif has_any_script(scripts, ["lint"], "next lint"):
        add("medium", "Lint script may use deprecated Next.js lint command", scripts.get("lint", ""), "Use the ESLint CLI or Biome directly in modern Next.js projects.")

    if not has_any_script(scripts, ["typecheck", "types", "check-types"], None):
        add("medium", "No typecheck script", "package.json scripts", "Add `tsc --noEmit` to catch type regressions outside `next build`.")

    if not has_any_script(scripts, ["test", "test:unit", "test:e2e"], None):
        add("medium", "No test script", "package.json scripts", "Add unit/integration tests and at least one E2E smoke path for critical flows.")

    if not has_any_script(scripts, ["build"], "next build"):
        add("high", "No Next.js production build script", "package.json scripts", "Add `next build` and run it in CI before deployment.")

    if not eslint_files and not biome_files:
        add("medium", "No linter config detected", "ESLint/Biome config", "Add explicit ESLint or Biome configuration.")

    if not env_examples and env_files:
        add("low", "Environment files exist without an example file", ", ".join(env_files), "Document required variables in `.env.example` without secrets.")

    if use_client_count > 20:
        add("low", "Many Client Component boundaries", f"{use_client_count} `use client` directives", "Review whether whole pages can be moved back to Server Components with smaller client islands.")

    if route_handlers and api_routes:
        add("low", "Both Route Handlers and Pages API Routes detected", "app route handlers and pages/api", "This can be valid during migration. Avoid duplicating external API contracts across routers.")

    if next_head_count and app_dir:
        add("medium", "next/head imports detected in an App Router project", ", ".join(next_head_examples), "Use the App Router metadata APIs for App Router routes.")

    if next_image_count == 0:
        add("low", "No next/image usage detected", "static scan", "For image-heavy pages, prefer `next/image` with explicit sizing and remote patterns.")

    if metadata_count == 0 and app_dir:
        add("low", "No metadata usage detected", "static scan", "Add route metadata or `generateMetadata` for SEO-critical App Router pages.")

    notes = [
        "Static audit only. Confirm findings against the active Next.js version and run project commands.",
        "Do not paste environment variable values into reports.",
    ]

    return AuditReport(
        project_root=str(root),
        package_manager=detect_package_manager(root),
        next_version=version_from_package(pkg, "next"),
        react_version=version_from_package(pkg, "react"),
        router_mode=router_mode,
        scripts=scripts,
        directories={
            "app": bool(app_dir),
            "pages": bool(pages_dir),
            "src": (root / "src").is_dir(),
            "public": (root / "public").is_dir(),
            "tests": (root / "tests").is_dir() or (root / "__tests__").is_dir(),
        },
        route_summary={
            "app_route_files": app_routes[:100],
            "pages_route_files": page_routes[:100],
            "route_handler_count": len(route_handlers),
            "pages_api_route_count": len(api_routes),
            "use_client_count": use_client_count,
            "use_client_examples": use_client_examples,
            "use_server_count": use_server_count,
            "use_server_examples": use_server_examples,
            "legacy_data_api_count": legacy_gsp_count,
            "legacy_data_api_examples": legacy_gsp_examples,
            "metadata_signal_count": metadata_count,
            "metadata_examples": metadata_examples,
            "next_image_signal_count": next_image_count,
            "config_files": config_files,
            "proxy_files": proxy_files,
            "middleware_files": middleware_files,
            "env_example_files": env_examples,
            "test_file_sample": test_files[:25],
        },
        dependency_signals=collect_dependency_signals(pkg),
        findings=findings,
        notes=notes,
    )


def markdown_report(report: AuditReport) -> str:
    severity_order = {"high": 0, "medium": 1, "low": 2}
    findings = sorted(report.findings, key=lambda f: severity_order.get(f.severity, 99))
    lines: list[str] = []
    lines.append("# Next.js Project Audit")
    lines.append("")
    lines.append("## Snapshot")
    lines.append(f"- Project root: `{report.project_root}`")
    lines.append(f"- Package manager: `{report.package_manager or 'unknown'}`")
    lines.append(f"- Next.js version: `{report.next_version or 'not detected'}`")
    lines.append(f"- React version: `{report.react_version or 'not detected'}`")
    lines.append(f"- Router mode: `{report.router_mode}`")
    lines.append("")

    lines.append("## Scripts")
    if report.scripts:
        for name, value in sorted(report.scripts.items()):
            lines.append(f"- `{name}`: `{value}`")
    else:
        lines.append("- No scripts detected.")
    lines.append("")

    lines.append("## Route signals")
    rs = report.route_summary
    lines.append(f"- App route files sampled: {len(rs['app_route_files'])}")
    lines.append(f"- Pages route files sampled: {len(rs['pages_route_files'])}")
    lines.append(f"- Route handlers: {rs['route_handler_count']}")
    lines.append(f"- Pages API routes: {rs['pages_api_route_count']}")
    lines.append(f"- `use client` directives: {rs['use_client_count']}")
    lines.append(f"- `use server` directives: {rs['use_server_count']}")
    lines.append(f"- Legacy data API signals: {rs['legacy_data_api_count']}")
    lines.append(f"- Metadata signals: {rs['metadata_signal_count']}")
    lines.append(f"- next/image signals: {rs['next_image_signal_count']}")
    lines.append("")

    if rs.get("config_files") or rs.get("proxy_files") or rs.get("middleware_files"):
        lines.append("## Config boundary files")
        for label in ("config_files", "proxy_files", "middleware_files", "env_example_files"):
            values = rs.get(label) or []
            if values:
                lines.append(f"- {label}: {', '.join(f'`{v}`' for v in values)}")
        lines.append("")

    lines.append("## Dependency signals")
    for group, deps in sorted(report.dependency_signals.items()):
        if deps:
            lines.append(f"- {group}: {', '.join(f'`{dep}`' for dep in deps)}")
    if not any(report.dependency_signals.values()):
        lines.append("- No notable dependency signals detected.")
    lines.append("")

    lines.append("## Findings")
    if findings:
        for index, finding in enumerate(findings, start=1):
            lines.append(f"### {index}. [{finding.severity.upper()}] {finding.title}")
            lines.append(f"Evidence: {finding.evidence}")
            lines.append(f"Recommendation: {finding.recommendation}")
            lines.append("")
    else:
        lines.append("No findings from static heuristics. Still run typecheck, lint, tests, and build.")
        lines.append("")

    lines.append("## Verification commands to run next")
    pm = report.package_manager or "npm"
    run = "pnpm" if pm == "pnpm" else "yarn" if pm == "yarn" else "bun" if pm == "bun" else "npm run"
    if pm == "npm":
        lines.append("- `npm run typecheck` if configured")
        lines.append("- `npm run lint` if configured")
        lines.append("- `npm test` or `npm run test` if configured")
        lines.append("- `npm run build`")
    elif pm == "bun":
        lines.append("- `bun run typecheck` if configured")
        lines.append("- `bun run lint` if configured")
        lines.append("- `bun test` or `bun run test` if configured")
        lines.append("- `bun run build`")
    else:
        lines.append(f"- `{run} typecheck` if configured")
        lines.append(f"- `{run} lint` if configured")
        lines.append(f"- `{run} test` if configured")
        lines.append(f"- `{run} build`")
    lines.append("")

    lines.append("## Notes")
    for note in report.notes:
        lines.append(f"- {note}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Static audit for Next.js repositories.")
    parser.add_argument("project_root", nargs="?", default=".", help="Path to a Next.js project root")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    root = Path(args.project_root)
    if not root.exists():
        parser.error(f"project root does not exist: {root}")

    report = audit(root)
    if args.format == "json":
        print(json.dumps(asdict(report), indent=2, sort_keys=True))
    else:
        print(markdown_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
