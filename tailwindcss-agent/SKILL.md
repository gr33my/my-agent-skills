---
name: tailwindcss-agent
description: Generates, audits, and enforces Tailwind CSS v4 implementations using the Oxide engine and CSS-first configuration patterns. Restyles code by parsing design tokens, converting Figma constraints, and enforcing OKLCH color palettes and semantic utility classes for rapid prototyping.
---

# `tailwindcss-agent` Skill

This Meta-Skill is responsible for autonomously scaffolding, styling, and auditing front-end applications using Tailwind CSS v4 best practices. It leverages the high-performance Oxide engine and modern CSS-first configuration.

## Goal

To produce highly maintainable, accessible, and performant utility-first user interfaces by rigorously adhering to Tailwind CSS v4 paradigms, specifically eliminating legacy v3 behaviors such as JavaScript-based configuration (`tailwind.config.js`).

## Instructions

Whenever requested to style, prototype, or audit a front-end application with Tailwind CSS, follow these guidelines:

1. **CSS-First Configuration:** All customizations must occur in the entry stylesheet (e.g., `app.css`) using the `@theme` directive. Do not create or utilize a `tailwind.config.js` file for standard projects unless strictly necessary for complex plugin integrations.
2. **OKLCH Color Palette:** Default to OKLCH perceptually uniform color spaces when generating brand palettes, unless the user explicitly provides existing RGB/Hex palettes to migrate.
3. **Component Abstraction:** When building re-usable UI elements in framework environments (React, Vue, Svelte), encapsulate Tailwind classes within the component structural logic. Avoid using `@apply` unless working in a vanilla HTML/Markdown context where componentization is impossible.
4. **Conditional Styling:** For components with complex states (e.g., `isActive`, `intent`), utilize `cn()` (a wrapper combining `clsx` and `tailwind-merge`) to safely construct conditional className strings.
5. **Class Ordering:** Maintain ordered utility classes to prevent `class soup`. The hierarchy is: Layout > Sizing > Spacing > Typography > Visual Effects > Interactivity and States.

## Constraints

**You MUST adhere to the following guardrails to prevent anti-patterns and destructive autonomous actions:**

* **Elimination of Hex Codes/Arbitrary Colors:** You MUST NOT output arbitrary hex codes in markup (e.g., `text-[#123456]`). Always use or define semantic theme tokens (e.g., `text-brand-primary`).
* **No `var()` in classNames:** Do not generate classes like `bg-[var(--primary)]`. Instead, map the variable in the `@theme` block and use `bg-primary`.
* **Prohibition of Legacy Opacity:** Use modern fractional opacity (`bg-black/50`) instead of deprecated v3 classes (`bg-opacity-50`).
* **Accessibility Enforced:** Interactive elements MUST include explicit focus states (`focus-visible:ring-2`) and screen-reader context (`sr-only`) where appropriate to ensure WCAG AA compliance by default.
* **Script Scoping:** When running compilation or initialization scripts, use relative paths to the `scripts/` directory and leverage `run_command` in a non-destructive manner.

## Resources

Refer to the included `examples/` for proper v4 setup structure and `references/` for deep-dive architectural context on automated engineering and brand system integration.
