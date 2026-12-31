# Frontend Development Guidelines
## BaHam Charity Platform

**Document Status:** Updated — Ready for Parallel Development  
**Project:** BaHam Charity Platform  
**Frontend Framework:** Next.js + React + TypeScript  
**Architecture:** Modular Feature-Based Frontend (Monorepo)  
**Related Documents:**
- `docs/02-system-architecture.md`
- `docs/03-cross-module-analysis.md`
- `docs/backend-development-guidelines.md`
- `docs/backend/accounts-design.md`

---

## 1. Purpose

This document defines the common technical standards, development conventions, architectural rules, and collaboration guidelines for the BaHam frontend.

Its primary objectives are to:

- Ensure consistency across all frontend pages, features, and components.
- Allow frontend developers to work in parallel with backend development.
- Define clear boundaries between UI, state management, API communication, and business rules.
- Enforce secure authentication and authorization practices compatible with the backend.
- Establish consistent coding, RTL/Persian localization, accessibility, testing, and Git practices.

All frontend developers must follow these guidelines when developing or modifying the frontend.

---

## 2. Core Architectural Principles

1. **No Authoritative Business Logic in Frontend:** Validation and UI visibility checks improve user experience, but backend APIs remain the single source of truth for security, authorization, and business rules.
2. **Feature-Based Modularity:** Code is organized by business domain (matching backend modules) rather than dumping everything into global folders.
3. **API-First Parallel Development:** Frontend relies on documented backend endpoints (`/api/v1/{module}/...`) and mock data/contracts when a backend endpoint is still in progress.
4. **Type Safety:** TypeScript strict mode must be enabled; avoid `any` for API responses and domain models.
5. **RTL & Persian-First Design:** All user-facing interfaces must properly support right-to-left (`dir="rtl"`) layout, Persian typography, and Jalali date presentation where appropriate.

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
│   │       ├── api/              # Endpoint functions & API hooks
│   │       ├── components/       # Feature-specific UI components
│   │       ├── schemas/          # Form validation schemas (e.g., Zod)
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
│   ├── mocks/                    # Mock handlers/data for parallel development before backend is ready
│   ├── providers/                # Global providers (QueryClient, Auth, Toast, Theme)
│   └── types/                    # Shared API response & pagination types
│
├── .env.example
├── package.json
├── tsconfig.json
└── README.md
