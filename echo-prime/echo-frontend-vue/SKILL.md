---
name: echo-frontend-vue
description: Vue conventions for ECHO PRIME - Ant Design Vue, the Pro admin shell, and the Vuesion Nuxt foundation, plus this node's Naive UI house stack.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [vue, nuxt, antd, ant-design-vue, admin, design-system, naive-ui]
---

# ECHO Frontend - Vue (load for Design/Dev/CR on Vue, Nuxt or admin projects)

Three upstream foundations, each with a different job. Pick by project shape, do not mix.

## 1. Ant Design Vue - the component layer

`npm install ant-design-vue` (Vue 3, `antdv.com`). Enterprise desktop UI kit, shared Ant
Design of React design resources.

- Components are registered globally or per-component; templates use `a-*` tags.
- Theme through `ConfigProvider` (design tokens: `colorPrimary`, `borderRadius`, ...); do not
  fork component CSS to change a colour.
- Locale and date handling: `ConfigProvider :locale` plus dayjs locales; never hardcode
  formatted dates in templates.
- Forms: `a-form` + `rules`, validation messages surfaced at the field, not only in a toast.
- Tables: `a-table` with explicit `rowKey`; pagination server-side for anything over a few
  hundred rows; `scroll.x` for wide tables instead of shrinking type.
- This is a **desktop-first** kit. Its density and hover affordances are not a mobile design;
  any phone surface still needs the 390px pass from `echo-design`.

## 2. Ant Design Vue Pro - the admin shell (Vue 2 lineage)

An admin application template (`pro.antdv.com`), not a component library. Read it for
structure, not for a dependency you can drop into a Vue 3 app - it is Vue 2 era.

What to borrow:

- Layout split: basic layout (sidebar + header + multi-tab content) vs user layout (login,
  register, recovery) vs blank page view for full-bleed screens.
- Permission model: a directive + a route meta check, so a button and a route agree on the
  same permission source. Any admin app needs this decided before the first screen.
- Multi-tab content area with keep-alive and tab-close semantics - decide early whether tabs
  persist state; retrofitting it forces a router refactor.
- Setting drawer for theme/colour/nav mode, persisted per user, not in `localStorage` alone.
- i18n message tree per module (`locales/lang/<locale>/<module>.ts`), so a new screen adds a
  file rather than a growing dump.
- Mock layer for the API during design, deleted before delivery - never shipped enabled.

What to refuse: Vue 2 idioms (`Vue.use`, filters, `$listeners`), the old Less theme pipeline,
and any second component kit layered on top.

## 3. Vuesion - the Nuxt foundation

A Nuxt + Vue + TypeScript production boilerplate (`vuesion.dev`, MIT, v5 is the last OSS
generation and is frozen upstream).

What to take:

- Design-system-as-code layout: `src/assets/design-system/{variables,themes,docs}` with
  per-component variable folders - a token layer that components consume, so a theme change is
  one file, not a sweep.
- Component taxonomy under `src/components/{behavior,data-display,input-and-actions,navigation,animations}`.
  Keep new components in that taxonomy instead of a flat `components/` dump.
- Quality gate set: ESLint + Prettier + commitlint (conventional commits) + husky hooks +
  semantic releases + Storybook + Cypress. Adopt the gates, even if you do not adopt Nuxt.
- i18n through `i18n/` locale files with no string literals in templates.
- Prisma for typed data access (only if the project actually uses a SQL DB through it).

What to refuse: treating a frozen boilerplate as a dependency to upgrade forever; vendoring its
demo pages (`src/components/demo/*`) into a client deliverable.

## 4. This node's house stack (existing projects)

MyLRMP-class apps are **Laravel 13 + Inertia + Vue 3.5 + TypeScript + Naive UI**, Vite with
lightningcss, PHP by absolute path (`C:\Users\Admin\tools\php83\php.exe` /
`php84\php.exe`). Rules that keep those builds green:

- `resources/js/` is the live UI; `resources/views/*.blade.php` is a read-only legacy contract -
  no controller renders it, so editing it changes nothing.
- CSS anchors: `resources/css/app.css` must end with the eight `/* === Skrin: ... === */`
  section anchors, in order, one blank line between, trailing newline. New blocks go **above**
  the first anchor.
- lightningcss rewrites media ranges: `@media (max-width: 1240px) and (min-width: 960px)`
  becomes `@media (width<=1240px) and (width>=960px)` in the built bundle. Grep the shipped
  bundle, not the source, when verifying a rule.
- KPI grids: `repeat(4, 1fr)` collapses between 960 and 1240px; the accepted fix is the
  2-column band in that range. Re-measure one pixel either side of any clamp you add.
- `public/build` is tracked on purpose (the deploy target has no Node): rebuild and commit it in
  the same version commit, or the served bundle drifts from the code.

## Delivery checklist for any Vue change

- Type check (`vue-tsc --noEmit`), lint, build - then load the built page, not the dev server.
- Every list/detail surface checked at 390px and desktop width for `scrollWidth === clientWidth`.
- No new global CSS selector that can leak into another screen; scope with a block class.
- i18n keys present for any user-facing string; no literals.
- State coverage per `echo-design`: loading, empty, error, permission-denied.
