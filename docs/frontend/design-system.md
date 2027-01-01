# BaHam Charity Platform — Design System & UI Specification

**Document Status:** Active Engineering Standard  
**Target Stack:** Next.js (App Router) + React + TypeScript + Tailwind CSS v4  
**Direction & Locale:** RTL (`dir="rtl"`), Persian (`lang="fa"`), Jalali Calendar, IRR/Toman Currency  
**Prototyping Approach:** Code-First High-Fidelity (`globals.css` + `src/components/ui/` as the single source of truth)

---

## 1. Visual Style & Layout Philosophy

- **Style:** Modern Design (flat surfaces with subtle Z-axis elevation via soft shadows).
- **Avoid:** Pure black (`#000000`) for text or heavy drop shadows, skeumorphic ornamentation, and low-contrast neumorphic buttons.
- **Navigation Density:** Keep top-level navigation links and dashboard tabs concise (5–7 primary items).
- **Content Scanning:**
  - Use clear visual hierarchy and a single primary CTA color per view.
  - Group related form fields, stats, and cards consistently using spacing rather than heavy borders.

---

## 2. Grid System & Spacing Rules

- **8-Point Spacing Scale:** Use Tailwind spacing multiples of `8px` (`2` = `8px`, `4` = `16px`, `6` = `24px`, `8` = `32px`) for padding, margins, and gaps.
- **12-Column Grid:** Use a 12-column responsive grid on desktop layouts for cards, dashboards, and statistical boxes.
- **Reading Width:** Constrain long-form text blocks (knowledge articles, report descriptions, announcements) to max 8 columns (`max-w-prose` / ~65 characters per line).
- **Mobile-First:** Build and verify layouts starting from mobile viewports, scaling up cleanly to tablet and desktop.

---

## 3. Color System (60-30-10 Ratio)

- **60% Neutral Canvas:** Light background and white surfaces for breathing room and readability.
- **30% Primary Brand:** Deep blue tones for navigation, active states, links, and primary headings.
- **10% Accent (CTA):** Calm emerald green reserved strictly for primary actions (e.g., donate, submit, approve).

| Token Name | Hex Value | Usage |
|---|---|---|
| `--color-canvas` | `#F8FAFC` | Main page background |
| `--color-surface` | `#FFFFFF` | Cards, modals, tables, form containers |
| `--color-border-subtle` | `#E2E8F0` | Dividers and subtle card borders |
| `--color-text-primary` | `#1E293B` | Headings and primary body copy |
| `--color-text-secondary` | `#475569` | Captions, metadata, helper text |
| `--color-primary` | `#1D4ED8` | Primary brand elements, active links |
| `--color-primary-hover` | `#1E40AF` | Hover state for primary elements |
| `--color-accent` | `#059669` | Primary call-to-action buttons |
| `--color-success` | `#16A34A` | Approved, completed, positive states |
| `--color-warning` | `#D97706` | Pending review, warning states |
| `--color-error` | `#DC2626` | Rejected, failed, validation errors |
| `--color-neutral` | `#64748B` | Disabled, archived, inactive states |

- **Shadows:** Use soft tinted shadows (e.g., `0 2px 8px rgba(30, 41, 59, 0.06)`) instead of pure black.
- **Gradients:** Optional subtle two-color diagonal (`45deg`) gradients within the same hue family on hero banners or primary CTAs only.

---

## 4. Typography

- **Primary Typeface:** `Vazirmatn` (Persian sans-serif, loaded via `next/font/local` or `public/fonts/`).
- **Allowed Weights:** `400` (Regular), `500` (Medium), `700` (Bold).
- **Alignment:** Use `text-start` (right-aligned in RTL). Avoid `text-justify` on digital content.

| Style | Size | Weight | Line Height | Usage |
|---|---|---|---|---|
| `H1` | `2rem` (`32px`) | `700` | `1.3` | Page titles |
| `H2` | `1.5rem` (`24px`) | `700` | `1.35` | Section headings |
| `H3` | `1.25rem` (`20px`) | `500` | `1.4` | Card titles |
| `Body` | `1rem` (`16px`) | `400` | `1.7` | Paragraphs & main content |
| `Label / Button` | `0.875rem` (`14px`) | `500` | `1.5` | Form labels, buttons, nav items |
| `Caption` | `0.75rem` (`12px`) | `400` | `1.5` | Timestamps, badges, footnotes |

---

## 5. Component Architecture (Atomic Design)

Build reusable primitives inside `src/components/ui/` driven exclusively by Design Tokens:

- **Atoms:** `Button`, `Input`, `Textarea`, `Select`, `Badge`, `Spinner`, `Skeleton`
- **Molecules:** `FormField`, `StatBox`, `SearchBar`, `Pagination`, `Toast`, `EmptyState`
- **Organisms:** `Navbar`, `Footer`, `Sidebar`, `DataTable`, `Modal`, `ConfirmDialog`

Every interactive component must handle: `default`, `hover`, `focus-visible`, `disabled`, and `loading` states cleanly in RTL.

---

## 6. Tailwind v4 / CSS Tokens (`src/app/globals.css`)

```css
@import "tailwindcss";

@theme {
  --font-sans: var(--font-vazirmatn), "Vazirmatn", sans-serif;

  --color-canvas: #f8fafc;
  --color-surface: #ffffff;
  --color-border-subtle: #e2e8f0;
  --color-text-primary: #1e293b;
  --color-text-secondary: #475569;

  --color-primary: #1d4ed8;
  --color-primary-hover: #1e40af;
  --color-accent: #059669;

  --color-success: #16a34a;
  --color-warning: #d97706;
  --color-error: #dc2626;
  --color-neutral: #64748b;
}

html {
  direction: rtl;
  font-family: var(--font-sans);
  background-color: var(--color-canvas);
  color: var(--color-text-primary);
}
```
