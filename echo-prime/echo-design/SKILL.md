---
name: echo-design
description: Design doctrine for ECHO PRIME - contrast, type, layout and motion law, the anti-slop bans, the three dials, and UX priorities 1-10.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [design, ui, ux, accessibility, anti-slop, typography, motion]
---

# ECHO Design (load for Design, and for any role touching a UI diff)

Three upstream doctrines are folded in here: Impeccable (design guidance + 46 deterministic
detectors), Taste Skill (three dials, brief inference, anti-default), and UI/UX Pro Max
(priority-ordered UX rules with a 44px floor and contrast thresholds). `ATTRIBUTION.md` names
the sources.

Read the brief before anything else. Most weak output is not a taste failure, it is the model
jumping to a default aesthetic instead of reading the room.

## 0. Design read (one line, before code)

State: **"Reading this as: `<page kind>` for `<audience>`, with a `<vibe>` language, leaning
toward `<design system or aesthetic family>`."**

Then pick the register: **brand** (marketing, landing, campaign, portfolio - design IS the
product) or **product** (app UI, dashboard, admin, tool - design SERVES the product). The
register decides which rules below dominate. If the brief genuinely diverges, ask exactly
one question; otherwise proceed with the read you declared.

## 1. The three dials (set once, then stay consistent)

| Dial | 1-3 | 4-7 | 8-10 |
|------|-----|-----|------|
| `DESIGN_VARIANCE` | centred, symmetric, minimal | balanced, modern | asymmetric, editorial, brutalist |
| `MOTION_INTENSITY` | hover micro-feedback | scroll/stagger | choreography, pin, split-text |
| `VISUAL_DENSITY` | airy, 24-96px scale | standard, 16-64px | cockpit/dashboard, 8-32px |

Baseline `8 / 6 / 4` for brand surfaces; `5 / 4 / 5` for product surfaces. Inference table:
"minimalist/Linear" -> 5-6 / 3-4 / 2-3; "premium consumer/Apple-y" -> 7-8 / 5-7 / 3-4;
"playful/Awwwards/agency" -> 9-10 / 8-10 / 3-4; "trust-first/public-sector" -> 3-4 / 2-3 / 4-5;
redesign-preserve -> match existing (motion +1); redesign-overhaul -> variance +2, motion +2.
Never invent alias names for the dials in deliverables.

## 2. Non-negotiable floors

- **Contrast**: body text >= 4.5:1 against its background; large text (>=18px, or bold >=14px)
  >= 3:1; placeholder text also 4.5:1. Muted grey body text on a tinted near-white is the
  single most common failure.
- **Touch**: 44x44px minimum, >=8px separation, visible press/loading feedback.
- **Type**: base 16px, line-height ~1.5, body line length 65-75ch, display `clamp()` max
  <= 6rem, display letter-spacing floor -0.04em.
- **No horizontal scroll** at 390px. Verify
  `document.documentElement.scrollWidth === clientWidth`, do not eyeball it.
- **Reduced motion** is not optional: every animation needs a
  `@media (prefers-reduced-motion: reduce)` alternative.
- **Keyboard**: never remove focus rings; every icon-only control carries an accessible name.

## 3. Absolute bans (match and refuse, rewrite the element)

- Side-stripe borders: `border-left/right` > 1px as a coloured accent on cards/callouts.
- Gradient text (`background-clip: text` + gradient).
- Glassmorphism as a default decoration.
- The hero-metric template: big number, small label, supporting stats, gradient accent.
- Identical card grids repeated down the page; cards nested inside cards.
- Tiny uppercase tracked eyebrow above every section; numbered `01 / 02 / 03` markers as
  default scaffolding rather than a real sequence.
- `border: 1px solid` **plus** a wide soft shadow (>=16px blur) on the same element - pick one.
- `border-radius` >= 32px on cards/sections/inputs (cards top out at 12-16px).
- Hand-drawn/sketchy SVG illustration, `feTurbulence` paper grain, `repeating-linear-gradient`
  stripe backgrounds, decorative two-axis grid overlays.
- Pure black/grey - always tint toward the brand hue. The cream/sand/paper body background
  (`--paper`, `--cream`, `--sand`, `--ivory` token names) is the 2026 default - do not reach
  for it because the brief says "warm".
- Overused defaults with no brand reason: Inter for everything, purple-to-blue gradients.
- Bounce/elastic easing; animating layout properties; reveal animations that gate content
  visibility (the section ships blank in a headless render).

## 4. The AI-slop test (run at two altitudes)

- **First-order:** could someone guess theme + palette from the category alone? Then it is the
  training-data reflex - rework the scene sentence and the colour strategy.
- **Second-order:** could someone guess the aesthetic family from category + anti-references
  ("fintech that is not navy-and-gold -> terminal dark")? That is the trap one tier deeper.

Also write one sentence of physical scene before choosing light vs dark: who uses this, where,
under what light, in what mood. If the sentence does not force the answer, add detail.

## 5. UX priority order (when time is short, work top-down)

| # | Category | Must-have | Anti-pattern |
|---|----------|-----------|--------------|
| 1 | Accessibility | 4.5:1, alt text, keyboard nav, aria labels | removed focus rings, unlabelled icon buttons |
| 2 | Touch & interaction | 44x44, 8px gaps, loading feedback | hover-only affordance, 0ms state change |
| 3 | Performance | WebP/AVIF, lazy loading, reserved space (CLS < 0.1) | layout thrash |
| 4 | Style selection | match product type, one system, SVG icons | emoji as icons, mixed idioms |
| 5 | Layout & responsive | mobile-first, no h-scroll, no fixed px containers | disabled zoom |
| 6 | Typography & colour | 16px base, 1.5 line-height, semantic tokens | grey-on-grey, raw hex in components |
| 7 | Animation | 150-300ms, meaning-carrying, reduced-motion | decorative-only motion |
| 8 | Forms & feedback | visible labels, error at field, helper text | placeholder-as-label |
| 9 | Navigation | predictable back, <=5 bottom-nav items, deep links | broken back |
| 10 | Charts | legends, tooltips, colourblind-safe | colour as the only channel |

## 6. Design-system honesty

If the brief reads as an official system (Fluent, Material 3, Carbon, Polaris, Atlassian,
Primer, GOV.UK, USWDS, shadcn, Radix, Tailwind), install the **official** package and use it.
Do not recreate its CSS by hand, do not import its tokens and override 90% of them, and never
mix two systems in one tree. When the brief is an aesthetic with no official package, say in a
comment what is borrowed inspiration and what is bespoke.

## 7. Command vocabulary (Impeccable, mapped to this team's flow)

`shape` (plan UX/UI before code) -> `craft` (build end-to-end) -> `critique` (UX review:
hierarchy, clarity, emotional resonance) -> `audit` (a11y, performance, responsive) ->
`polish` (final pass, design-system alignment) -> `harden` (error paths, i18n, overflow) →
`onboard` (first-run, empty states). Refinement verbs for a specific complaint: `bolder`,
`quieter`, `distill`, `animate`, `colorize`, `typeset`, `layout`, `clarify`, `adapt`,
`optimize`, `delight`, `overdrive`.

Design deliverables name which verb was applied to which surface, so [CR] can grade the same
doctrine. Screenshots at desktop + 390px are part of the artefact, not a courtesy.

## 8. What Design hands to Dev

- The reference screen or component in real code, not a mood board.
- State coverage: default, hover, focus, active, disabled, loading, empty, error, long-text,
  permission-denied. Dark mode if the app has it.
- Tokens used (colour, spacing, type) named, not inlined magic numbers.
- The 390/768/1440 measurements that passed, plus the harness that measured them.
- An explicit "not done" list (state not designed, breakpoint not verified).
