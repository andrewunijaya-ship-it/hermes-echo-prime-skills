---
name: echo-stacks
description: Stack detection and the application/server stack guides for ECHO PRIME - pick the guide the evidence supports, never the one the industry implies.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [stacks, laravel, nuxt, vue, nextjs, postgres, nginx, docker]
---

# ECHO Stacks (load for Dev, DevOps, QA perf rounds)

A stack guide chosen from assumption produces confident advice about software nobody is
running. Detect from files, then read the guide that matches. Distilled from the
be-delusional stack index (`ATTRIBUTION.md` names the upstream files for the full text).

## Detection checklist (evidence path required)

| Signal | Look for |
|--------|----------|
| PHP / Laravel | `composer.json`, `artisan`, `app/`, `routes/web.php`, `config/` |
| WooCommerce | `wp-content/plugins/woocommerce`, HPOS setting, `wp-config.php` |
| Node / Next.js | `package.json` + lockfile, `next.config.*`, `app/` or `pages/` |
| Vue / Nuxt | `nuxt.config.ts`, `@nuxt/*` deps, `vite.config.*`, `src/assets/design-system/` |
| Rust | `Cargo.toml`, Tokio/Axum/Actix deps, `sqlx` |
| Python | `pyproject.toml`, `requirements.txt`, FastAPI/Django settings |
| Go / Java / .NET / Rails / Phoenix | `go.mod` / `pom.xml` / `*.csproj` / `Gemfile` / `mix.exs` |
| Data store | migrations, DSN in `.env`, `docker-compose` service, running port |
| Proxy / server | `nginx.conf`, `Caddyfile`, Traefik/HAProxy/Envoy config |
| Runtime proof | listening port, process list, health endpoint |

Confidence per service: `confirmed` (running and observed) / `configured but not
runtime-verified` (files exist) / `unknown`. Report the inventory before optimising.

## Application stack guides (upstream, read on demand)

| Stack | Guide |
|-------|-------|
| WooCommerce / PHP / MySQL-MariaDB | `ECOMMERCE-STACKS/01-woocommerce-php-mariadb.md` |
| Next.js / Node / PostgreSQL | `ECOMMERCE-STACKS/02-nextjs-node-postgres.md` |
| Rust / Tokio / Axum-Actix / SQLx | `ECOMMERCE-STACKS/03-rust-commerce.md` |
| Shopify / Hydrogen / Remix | `ECOMMERCE-STACKS/04-shopify-hydrogen.md` |
| Medusa or Vendure / TypeScript | `ECOMMERCE-STACKS/05-medusa-vendure-typescript.md` |
| **Laravel / PHP / SQL** | `ECOMMERCE-STACKS/06-laravel-php.md` |
| Django or FastAPI / Python | `ECOMMERCE-STACKS/07-django-fastapi-python.md` |
| Go / Gin, Fiber, net/http | `ECOMMERCE-STACKS/08-go-commerce.md` |
| Java or Kotlin / Spring Boot | `ECOMMERCE-STACKS/09-java-spring.md` |
| C# / ASP.NET Core | `ECOMMERCE-STACKS/10-aspnet-core.md` |
| Ruby on Rails | `ECOMMERCE-STACKS/11-ruby-rails.md` |
| **Nuxt / Vue / Nitro** | `ECOMMERCE-STACKS/12-nuxt-vue.md` |
| Elixir / Phoenix / LiveView | `ECOMMERCE-STACKS/13-elixir-phoenix.md` |

## Server stack guides (upstream, only for components that exist)

| Components | Guide |
|-----------|-------|
| Nginx + PHP-FPM + MariaDB + Redis | `SERVER-STACKS/01-nginx-php-fpm-mariadb-redis.md` |
| Nginx + Node + PostgreSQL | `SERVER-STACKS/02-nginx-node-postgres.md` |
| Nginx + Rust + PostgreSQL | `SERVER-STACKS/03-nginx-rust-postgres.md` |
| Caddy / Traefik / HAProxy / Envoy | `SERVER-STACKS/04-proxy-caddy-traefik-haproxy-envoy.md` |
| Docker / Compose | `SERVER-STACKS/05-docker-compose.md` |
| Kubernetes / Ingress / HPA | `SERVER-STACKS/06-kubernetes.md` |
| Cloudflare / AWS | `SERVER-STACKS/07-cloudflare-aws.md` |
| PostgreSQL / PgBouncer / Redis | `SERVER-STACKS/08-postgres-pgbouncer-redis.md` |
| Observability / OTel / Prometheus / k6 | `SERVER-STACKS/09-observability-load-testing.md` |

Full text: `https://github.com/andrewngg/be-delusional/tree/main/be-delusional/references`.
Fetch only the file for the detected stack; do not pull the tree into a role run.

## Rules that survive every stack

- **Never mix layers.** PHP-FPM tuning is not Node event-loop tuning is not Tokio tuning.
  Same language, different framework, different guide.
- **Application and server are separate verdicts.** "The query is fast" does not mean the
  edge is; report each service on its own evidence.
- **Detect before you optimise, and profile before you tune.** A benchmark of a workload the
  product does not run proves nothing.
- **Managed platforms limit the lever.** On shared hosting or a managed DB, state what the
  provider controls before proposing index or pool changes.
- **No guide means no guess.** Use repository evidence and language-native profiling tools
  and disclose that no dedicated guide exists.

## House stacks on this node

- MyLRMP-class projects: Laravel 13 + Inertia + **Vue 3.5 + TS + Naive UI**, MySQL 8,
  Vite/lightningcss build, PHP 8.3/8.4 invoked by absolute path. Frontend conventions live in
  `echo-frontend-vue`; the media-query and bundle gotchas are in the team skill.
- New admin/enterprise Vue work: Ant Design Vue (Pro shell) per `echo-frontend-vue`.
- New full-stack Vue work: Nuxt via the Vuesion foundation per `echo-frontend-vue`.
