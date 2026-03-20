# Intent Macros: Global Logic-Driven Archetype Engine

**Version:** 8.0.0 (Archetypal Modifiers)
**Framework:** Bootstrap 5.3+

**Core Logic:** This document defines "Organism" level logic gates. The Agent determines the specific implementation based on the `intent` string in the `project_map.yaml`.

---

## 1. NAVIGATION & LAYOUT

### MACRO: NAVBAR

**Logic Gates:**

- **IF intent CONTAINS "conversion" OR "booking":** `NAVBAR_STICKY_CTA` (.sticky-top, right-aligned CTA)
- **IF intent CONTAINS "immersive":** `NAVBAR_TRANSPARENT_OVERLAY` (.fixed-top, transparent logic)
- **IF intent CONTAINS "standard":** `NAVBAR_STANDARD` (.navbar-expand-lg)

**Archetypal Modifiers:**

- **IF archetype IS "Sage":** Add `.shadow-sm` and `.border-bottom` for structural clarity.
- **IF archetype IS "Hero":** Use `.navbar-dark` with high-contrast background.
- **IF archetype IS "Caregiver":** Add `.rounded-pill` to search bars and CTAs.

### MACRO: BREADCRUMB

**Logic Gates:**

- **IF intent CONTAINS "hierarchy":** `BREADCRUMB_STANDARD` (aria-label="breadcrumb")

### MACRO: PAGINATION

**Logic Gates:**

- **IF intent CONTAINS "multi_page":** `PAGINATION_STANDARD`
- **IF intent CONTAINS "load_more":** `PAGINATION_LOAD_MORE` (Button-based)

### MACRO: OFFCANVAS

**Logic Gates:**

- **IF intent CONTAINS "sidebar" OR "menu":** `OFFCANVAS_SIDEBAR` (Start/End placement)

### MACRO: STICKY_TOC

**Logic Gates:**

- **IF intent CONTAINS "scrollspy":** `SCROLLSPY_NAV` (List group linked to content headers)

---

## 2. MARKETING & IMMERSION (HERO)

### MACRO: HERO

**Logic Gates:**

- **IF intent CONTAINS "immersion":** `HERO_IMMERSIVE` (Full-screen media background)
- **IF intent CONTAINS "split":** `HERO_SPLIT` (50/50 Text/Image Grid)
- **IF intent CONTAINS "carousel":** `HERO_CAROUSEL` (Bootstrap Carousel)
- **IF intent CONTAINS "banner":** `HERO_BANNER` (Simple centered text)

**Archetypal Modifiers:**

- **IF archetype IS "Sage":** Apply `.g-stable` rhythm (gutter 4) and centered typography.
- **IF archetype IS "Hero":** Apply `.g-urgent` rhythm (gutter 2) and left-aligned bold typography.
- **IF archetype IS "Caregiver":** Apply `.g-generous` rhythm (gutter 5) and soft container padding.

---

## 3. CONTENT & NARRATIVE

### MACRO: CONTENT_BLOCK

**Logic Gates:**

- **IF intent CONTAINS "faq" OR "accordion":** `ACCORDION_FAQ` (.accordion-flush option)
- **IF intent CONTAINS "article":** `CONTENT_ARTICLE` (.container-narrow)
- **IF intent CONTAINS "split":** `CONTENT_SPLIT` (Alternating Image/Text)

### MACRO: TABBED_CONTENT

**Logic Gates:**

- **IF intent CONTAINS "tabs":** `NAV_TABS` (Standard horizontal tabs)
- **IF intent CONTAINS "pills":** `NAV_PILLS` (Pill-style navigation)

### MACRO: LIST_GROUP

**Logic Gates:**

- **IF intent CONTAINS "list_links":** `LIST_GROUP_LINKED` (Actionable items)
- **IF intent CONTAINS "list_content":** `LIST_GROUP_FLUSH` (Clean lists)

### MACRO: COLLAPSIBLE_REGION

**Logic Gates:**

- **IF intent CONTAINS "read_more":** `COLLAPSE_INLINE` (Button triggers expansion)

---

## 4. FEATURES & HIGHLIGHTS

### MACRO: FEATURE_SECTION

**Logic Gates:**

- **IF intent CONTAINS "grid":** `FEATURE_GRID` (Cards in 3-col grid)
- **IF intent CONTAINS "list":** `FEATURE_LIST` (Icon + Text horizontal)

---

## 5. MEDIA & GALLERY

### MACRO: MEDIA_GALLERY

**Logic Gates:**

- **IF intent CONTAINS "lightbox":** `GALLERY_GRID` (Thumbnail grid with modal trigger)
- **IF intent CONTAINS "carousel":** `GALLERY_CAROUSEL`

---

## 6. SOCIAL PROOF & TRUST

### MACRO: SOCIAL_PROOF

**Logic Gates:**

- **IF intent CONTAINS "carousel":** `TESTIMONIAL_CAROUSEL`
- **IF intent CONTAINS "grid":** `TESTIMONIAL_GRID`
- **IF intent CONTAINS "logos":** `LOGO_CLOUD` (Grayscale opacity)

---

## 7. FEEDBACK & ALERTS

### MACRO: ALERT_MESSAGE

**Logic Gates:**

- **IF intent CONTAINS "warning":** `ALERT_WARNING` (.alert-warning)
- **IF intent CONTAINS "success":** `ALERT_SUCCESS` (.alert-success)
- **IF intent CONTAINS "dismissible":** `ALERT_DISMISSIBLE` (Includes .btn-close)

### MACRO: TOAST_CONTAINER

**Logic Gates:**

- **IF intent CONTAINS "notification":** `TOAST_STACK` (Fixed position container)

### MACRO: INTERACTIVE_TIP

**Logic Gates:**

- **IF intent CONTAINS "tooltip":** `TOOLTIP_ICON` (Icon with data-bs-title)
- **IF intent CONTAINS "popover":** `POPOVER_BUTTON` (Click trigger content)

---

## 8. ACTIONS & CONTROLS

### MACRO: CTA_BANNER

**Logic Gates:**

- **IF intent CONTAINS "split":** `CTA_SPLIT`
- **IF intent CONTAINS "center":** `CTA_CENTER`

### MACRO: BUTTON_GROUP

**Logic Gates:**

- **IF intent CONTAINS "toolbar":** `BTN_TOOLBAR`
- **IF intent CONTAINS "group":** `BTN_GROUP` (Joined buttons)

### MACRO: DROPDOWN_MENU

**Logic Gates:**

- **IF intent CONTAINS "menu":** `DROPDOWN_STANDARD`

---

## 9. INDICATORS & LOADING

### MACRO: STATUS_BADGE

**Logic Gates:**

- **IF intent CONTAINS "tag":** `BADGE_PILL` (.badge .rounded-pill)
- **IF intent CONTAINS "label":** `BADGE_SIMPLE`

### MACRO: PROGRESS_INDICATOR

**Logic Gates:**

- **IF intent CONTAINS "bar":** `PROGRESS_BAR`
- **IF intent CONTAINS "spinner":** `SPINNER_BORDER`

### MACRO: LOADING_SKELETON

**Logic Gates:**

- **IF intent CONTAINS "placeholder":** `PLACEHOLDER_GLOW` (Loading state UI)

---

## 10. FORMS

### MACRO: FORM_BLOCK

**Logic Gates:**

- **IF intent CONTAINS "contact":** `FORM_CONTACT`
- **IF intent CONTAINS "modal":** `MODAL_FORM`

---

## 11. FOOTER

### MACRO: FOOTER

**Logic Gates:**

- **IF intent CONTAINS "newsletter":** `FOOTER_NEWSLETTER`
- **IF intent CONTAINS "simple":** `FOOTER_SIMPLE`

---

## 12. COMPOSITE PATTERNS

### MACRO: PRICING_TABLE

**Logic Gates:**

- **IF intent CONTAINS "comparison":** `PRICING_COMPARISON` (Detailed table with checkmarks)
- **IF intent CONTAINS "cards":** `PRICING_CARDS` (Highlighted "Recommended" tier)

### MACRO: TEAM_GRID

**Logic Gates:**

- **IF intent CONTAINS "bio":** `TEAM_BIO_CARD` (Image + Role + Social)
- **IF intent CONTAINS "list":** `TEAM_LIST`

### MACRO: WIZARD_STEPPER

**Logic Gates:**

- **IF intent CONTAINS "process":** `STEPPER_HORIZONTAL` (Progress dots with labels)

---

## 13. SYSTEM STATES

### MACRO: EMPTY_STATE

**Logic Gates:**

- **IF intent CONTAINS "no_data":** `EMPTY_STATE_ICON` (Centered Icon + Helper Text + CTA)
- **IF intent CONTAINS "search_empty":** `EMPTY_SEARCH` (Suggestions for other terms)

### MACRO: SEARCH_RESULTS

**Logic Gates:**

- **IF intent CONTAINS "results":** `RESULT_LIST` (Title, snippet, link)

### MACRO: ERROR_PAGE

**Logic Gates:**

- **IF intent CONTAINS "404":** `ERROR_404_HERO` (Friendly illustration + Go Home)

---

## 14. COMPLIANCE & LEGAL

### MACRO: COOKIE_CONSENT

**Logic Gates:**

- **IF intent CONTAINS "gdpr":** `COOKIE_BANNER_BOTTOM` (Fixed bottom, Accept/Decline)

### MACRO: LEGAL_DOCUMENT

**Logic Gates:**

- **IF intent CONTAINS "policy":** `LEGAL_TEXT_BLOCK` (Long-form text with anchored ToC)

---

## 15. GLOBAL COMPLIANCE

1.  **Semantic Purity:** Use `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`.
2.  **Accessibility:** All interactive elements (`<a>`, `<button>`, inputs) MUST have `aria-label` or visible text.
3.  **Responsiveness:** Use Bootstrap breakpoints (`d-md-block`, `col-lg-4`).
