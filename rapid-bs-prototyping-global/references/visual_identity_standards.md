# Global Visual Identity Standards

This document establishes the strategic framework for high-end digital identities within the rapid prototyping ecosystem. It synthesizes psychological theory with systematic engineering.

## 1. Brand Archetypes (The Soul)

Archetypes provide the psychological anchor for visual choices. Use these to determine the "vibe" of any prototype.

| Archetype         | Motivation          | Visual Cues                                                             | UI Strategy                                                       | Rhythm & Spacing                                  |
| ----------------- | ------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------- |
| **The Sage**      | Truth / Wisdom      | Structured, scholarly fonts, muted natural tones, ample whitespace.     | Strict grids, clear hierarchy, detailed metadata.                 | **Stable:** Moderate clusters (16px/24px)         |
| **The Hero**      | Mastery / Courage   | High-contrast, bold sans-serifs, sharp angles, vibrant "action" colors. | Prominent CTAs, large hero images, focused paths.                 | **Urgent:** Tight density (8px/12px)              |
| **The Magician**  | Innovation          | Neon accents, dark modes, gradients, deep shadows, dynamic animations.  | Glassmorphism, blurred layers, micro-interactions.                | **Dynamic:** Asymmetrical spacing, varying depths |
| **The Caregiver** | Connection / Safety | Soft rounded corners, pastel/earthy tones, friendly serif fonts.        | Grouped info, explicit "Success" feedback, approachable copy.     | **Generous:** Ample breathing room (24px+)        |
| **The Ruler**     | Control / Luxury    | Gold/Dark accents, serif headings, minimal but premium ornamentation.   | Elevated shadows (Level 3), generous margins, symmetrical layout. | **Stately:** Symmetrical, wide margins            |

## 2. The Design Token Hierarchy (The System)

Tokens translate strategy into code.

1.  **Primitives**: Raw values (Hex, Pixels, Ms). They have no context. (e.g., `$teal-500: #008080`).
2.  **Semantic**: The "Usage" layer. Maps Primitives to intent. (e.g., `cta_primary: $teal-500`).
3.  **Component**: Values scoped to a specific UI element. (e.g., `btn_radius: $base_radius`).

## 3. Cognitive Layout Strategy (The Science)

Design for human scanning patterns.

- **The F-Pattern**: Best for text-heavy content. Users scan the top, then down the left, then across again.
- **The Z-Pattern**: Ideal for landing pages. Directs the eye from Logo → Action → Value → Conversion.
- **Visual Rhythm**: Use rhythmic spacing (e.g., 4px grid) to create a sense of professional stability and predictability.

## 4. Agentic Implementation Logic

When evaluating a prototype, agents must check:

- **Archetypal Consistency**: Do the colors and fonts match the selected archetype?
- **Boundary Check**: Does the design stay within the defined 3-5 brand adjectives?
- **Hierarchy of Intent**: Is the most important action the most visually prominent?
