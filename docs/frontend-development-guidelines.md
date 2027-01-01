# Frontend Development Guidelines
## BaHam Charity Platform

**Document Status:** Active Engineering Standard  
**Project:** BaHam Charity Platform  
**Frontend Framework:** Next.js (App Router) + React + TypeScript  
**Architecture:** Modular Feature-Based Frontend (Monorepo)  
**Related Documents:**
- `docs/02-system-architecture.md`
- `docs/03-cross-module-analysis.md`
- `docs/backend-development-guidelines.md`
- `docs/backend/accounts-design.md`
- `docs/backend/reports-design.md`

---

## 1. Purpose

This document defines the common technical standards, development conventions, architectural rules, and collaboration guidelines for the BaHam frontend.

Its primary objectives are to:

- Ensure consistency across all frontend pages, features, and components.
- Enable frontend developers to work independently and in parallel with the backend.
- Define clear boundaries between UI, state management, API communication, and business rules.
- Enforce secure authentication and authorization practices compatible with the backend JWT setup.
- Establish consistent coding, RTL/Persian localization, accessibility, testing, and Git practices.

All frontend developers must follow these guidelines when developing or modifying the frontend.

---

## 2. Core Architectural Principles

1. **No Authoritative Business Logic in Frontend:** Client-side validation and UI visibility checks improve user experience, but backend APIs remain the single source of truth for security, authorization, and business rules.
2. **Feature-Based Modularity:** Code is organized by business domain (matching backend apps) rather than placing everything inside global folders.
3. **API-First Development:** Frontend consumes the documented backend REST endpoints (`/api/v1/{module}/...`) and OpenAPI/Swagger schema (`/api/docs/`). Mock data may be used temporarily when a specific endpoint is still in progress.
4. **Type Safety:** TypeScript `strict` mode must be enabled; avoid `any` for API responses and domain models.
5. **RTL & Persian-First Design:** All user-facing interfaces must properly support right-to-left (`dir="rtl"`) layout, Persian typography, Persian digits, IRR currency formatting, and Jalali date presentation where appropriate.

---

## 3. Frontend Project Structure

The frontend lives inside `frontend/` in the Monorepo:

```text
frontend/
├── public/
│   ├── fonts/
│   └── images/
│
├── src/
│   ├── app/                      # Next.js App Router (routes & layouts)
│   │   ├── (public)/             # Public pages (home, ecosystem, cooperative, knowledge, reports)
│   │   ├── (auth)/               # Login, register, OTP verification, password reset
│   │   ├── (dashboard)/          # Unified user dashboard (donor, volunteer, representative)
│   │   ├── (staff)/              # Staff panel (permission-gated operational views)
│   │   ├── layout.tsx
│   │   └── globals.css
│   │
│   ├── features/                 # Domain modules matching backend apps
│   │   ├── accounts/
│   │   ├── donations/
│   │   ├── smart-charity/
│   │   ├── charity-ecosystem/
│   │   ├── cooperative/
│   │   ├── knowledge/
│   │   └── reports/
│   │       ├── api/              # Endpoint functions & TanStack Query hooks
│   │       ├── components/       # Feature-specific UI components
│   │       ├── schemas/          # Form validation schemas (Zod)
│   │       ├── types/            # TypeScript interfaces for this domain
│   │       └── utils/            # Domain formatting/helpers
│   │
│   ├── components/
│   │   ├── ui/                   # Reusable base UI primitives (Button, Input, Modal, Table)
│   │   └── layout/               # Header, Footer, Sidebar, Navigation
│   │
│   ├── lib/
│   │   ├── api-client.ts         # Centralized HTTP client (Bearer JWT, refresh rotation, errors)
│   │   ├── auth.ts               # Auth helpers & session context
│   │   ├── formatters.ts         # IRR currency, Persian digits, Jalali dates
│   │   └── env.ts                # Validated environment variables
│   │
│   ├── mocks/                    # Temporary mock handlers/data for unfinished endpoints
│   ├── providers/                # Global providers (QueryClient, Auth, Toast, Theme)
│   └── types/                    # Shared API response & pagination types
│
├── .env.example
├── package.json
├── tsconfig.json
└── README.md
```

---

## 4. Environment Configuration

Use `.env.local` for local development (never commit `.env.local` to Git). Maintain `.env.example` with all required keys:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_API_DOCS_URL=http://localhost:8000/api/docs/
```

Validate required environment variables in `src/lib/env.ts` so missing configuration fails early during development or build time.

---

## 5. Authentication & JWT Flow

The backend uses Django REST Framework with SimpleJWT:

- **Access Token:** Short-lived (`15 minutes`). Sent in the HTTP header on authenticated requests:
  ```text
  Authorization: Bearer <access_token>
  ```
- **Refresh Token:** Longer-lived (`7 days`) with `ROTATE_REFRESH_TOKENS = True` and `BLACKLIST_AFTER_ROTATION = True`.
- **Automatic Refresh:** `src/lib/api-client.ts` should intercept `401 Unauthorized` responses, attempt a single refresh request, queue concurrent failed requests so multiple simultaneous refresh calls are avoided, and retry the original request once refreshed.
- **Session Expiration:** If token refresh fails, clear client auth state and redirect the user to the login page inside `(auth)/`.
- **Role/Permission Checks:** Hiding buttons or routes in the UI is strictly for UX. All access restrictions are enforced by the backend.

---

## 6. API Contract & Error Handling

### 6.1 API Base Paths

All 7 backend modules are available under `/api/v1/`:

- `/api/v1/accounts/`
- `/api/v1/donations/`
- `/api/v1/smart-charity/`
- `/api/v1/cooperative/`
- `/api/v1/charity-ecosystem/`
- `/api/v1/knowledge/`
- `/api/v1/reports/`

Interactive API documentation is available at:
- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI Schema: `http://localhost:8000/api/schema/`

### 6.2 Handling Errors

DRF endpoints typically return errors in one of these formats:
- General error: `{"detail": "Error message"}`
- Field validation errors: `{"field_name": ["Validation message"]}`

Normalize API errors in `src/lib/api-client.ts` and display clear, user-friendly Persian messages in forms or toast notifications. Do not expose raw stack traces or internal backend errors to end users.

---

## 7. State Management & Data Fetching

- **Server State:** Use **TanStack Query (React Query)** for fetching, caching, invalidation, and mutation states (`isLoading`, `isError`, `isPending`).
- **Forms & Validation:** Use **React Hook Form** paired with **Zod** schemas inside each feature's `schemas/` folder.
- **Client UI State:** Keep local UI state inside components with `useState` / `useReducer`. Use lightweight React Context (or Zustand if needed later) only for truly global client state such as auth status or theme.
- **Public SEO Pages:** Prefer Next.js Server Components for public pages inside `(public)/` (such as announcements, reports, cooperative introduction, and knowledge articles) to preserve SEO and fast initial load.

---

## 8. Localization, RTL & Formatting

- Set `<html lang="fa" dir="rtl">` in `src/app/layout.tsx`.
- Use a readable Persian webfont (e.g., Vazirmatn) configured cleanly through `next/font` or `public/fonts/`.
- Use Tailwind CSS logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`, `text-end`) instead of hardcoded left/right directions whenever possible.
- Centralize formatting helpers in `src/lib/formatters.ts`:
  - Currency formatting (IRR / Toman clearly labeled)
  - Persian/English digit conversion
  - Jalali date formatting for display (always send ISO-8601 UTC timestamps to the backend)

---

## 9. Coding Conventions & Git Workflow

- **Naming:**
  - Components: `PascalCase` (e.g., `AnnouncementCard.tsx`)
  - Hooks: `camelCase` starting with `use` (e.g., `usePublicReports.ts`)
  - Utilities/API files: `kebab-case` (e.g., `api-client.ts`, `reports-api.ts`)
  - Feature folders: `kebab-case` matching backend modules (e.g., `smart-charity`, `charity-ecosystem`)
- **Commit Messages:** Follow Conventional Commits with module scope (matching backend history):
  ```text
  feat(accounts): implement login and OTP verification pages
  feat(reports): add public announcements list and detail view
  fix(api-client): prevent duplicate concurrent token refresh calls
  ```
- Keep changes scoped to one feature or fix per commit/PR whenever practical.

---

## 10. Quality Checklist Before Opening a PR

Before merging any feature branch into `main`:

- [ ] `npm run lint` passes with no errors.
- [ ] `npx tsc --noEmit` passes with no TypeScript errors.
- [ ] `npm run build` completes successfully.
- [ ] Layout renders properly in RTL on both desktop and mobile viewports.
- [ ] Loading, empty, and error states are handled cleanly in Persian.
- [ ] No sensitive data, tokens, or `.env.local` files are committed.
