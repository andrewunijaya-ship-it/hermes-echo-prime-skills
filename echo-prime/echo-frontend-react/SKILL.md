---
name: echo-frontend-react
description: React motion and component patterns for ECHO PRIME - React Bits catalogue, install paths, motion budget, and licence constraint.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [react, frontend, motion, gsap, components]
---

# ECHO Frontend - React (load for Design/Dev on React or Next.js projects)

Source: React Bits (MIT + Commons Clause) - a copy-paste library of 140+ animated React
components in four variants per component. `ATTRIBUTION.md` has the repo.

## What it gives you

| Family | Typical use | Never use it for |
|--------|-------------|------------------|
| Text animations (blur/split/typewriter/decrypt, count-up) | one hero line, one transition | body copy, form labels, anything read repeatedly |
| Animations (magnet, spotlight, glare hover, click spark, trails, pixel transition) | an interaction that earns attention | every button on the page |
| Backgrounds (aurora, beams, grid, particles, metallic paint) | a single hero or a brand surface | behind text without a contrast check, or in a dashboard |
| Components (card stacks, carousels, dock, marquee, ticker) | one showcase block | primary navigation or data tables |

## Variants and installation

Each component ships as JS/TS x CSS/Tailwind:

- `npx shadcn@latest add @react-bits/<Component>-TS-TW` (adapt variant suffix as needed)
- or copy the source from the component page, or install via jsrepo.
- Dependencies are deliberately minimal (motion library, `gsap` for some); read the component
  page before adding a new package - three components can otherwise drag in three libraries.

Vue projects use the official port (vue-bits.dev) or `echo-frontend-vue`; do not paste React
code into a Vue tree.

## Motion budget (ties to `echo-design` dials)

- `MOTION_INTENSITY` <= 4: hover/focus feedback only. One entrance per view at most.
- 5-7: scroll reveals and staggers, one signature effect on the page.
- 8-10: choreography (pin, split-text, scene transitions) - and then only on brand surfaces.
- Product surfaces (dashboards, admin, forms) stay at the low end regardless of taste: motion
  must carry state change, not decorate it.
- Every animated component needs a `prefers-reduced-motion` path and must not gate content
  visibility on a class-triggered transition (transitions pause on hidden tabs and in headless
  renderers, so the section can ship blank).

## Implementation rules

- Wrap third-party animated components; do not fork their internals into page files. One
  `<HeroTitle />` wrapper is testable, a 200-line inline effect is not.
- Canvas/WebGL components: cap DPR at 2, pause when off-screen (`IntersectionObserver`), and
  destroy the context on unmount. Check the frame budget on a mid-tier device, not the dev box.
- Client-only: SSR-hostile effects need `dynamic(() => import(...), { ssr: false })` in Next.js
  or an `onMounted` guard in Nuxt.
- Bundle: measure before and after (`next build` output or `vite build --report`). A background
  effect that adds 80KB to every route belongs on the one route that uses it.
- Accessibility: decorative canvases get `aria-hidden`; anything that conveys information needs
  a text equivalent.

## Licence note that reaches delivery

React Bits is MIT **plus Commons Clause**. Free for personal and commercial *use* inside a
product; you may not sell the components themselves or a product whose value is substantially
the components. Do not turn a React Bits gallery into a paid template under this team's name
without [Leader] approving the licence review.
