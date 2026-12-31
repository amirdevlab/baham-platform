# Backend Development Guidelines
## BaHam Charity Platform

**Document Status:** Active Engineering Standard  
**Tech Stack:** Django, Django REST Framework (DRF), PostgreSQL, Docker, SimpleJWT

---

## 1. Purpose

This document defines the architectural standards, coding conventions, and team-wide implementation rules for the BaHam platform backend. Every developer implementing a module must follow these guidelines to ensure consistency, maintainability, and safe cross-module integration.

---

## 2. Architecture Style

BaHam uses a **Modular Monolith** architecture inside Django.

- Each business domain is implemented as a dedicated Django app under `backend/apps/`.
- Cross-cutting infrastructure lives in `backend/apps/common/`.
- Modules must maintain clear boundaries and avoid tight coupling.

---

## 3. Standard Module Structure

Every module under `backend/apps/<module_name>/` must follow this exact folder structure (matching the implemented `apps/accounts/` layout):

```text
apps/<module_name>/
├── __init__.py
├── admin.py
├── apps.py
├── managers.py          # Optional, when custom managers are needed
├── migrations/
├── models/              # Split models by domain concept
│   └── __init__.py
├── permissions.py       # Module-specific DRF permissions
├── selectors/           # Read-only queries & data fetching
│   └── __init__.py
├── serializers/         # DRF request/response serializers
│   └── __init__.py
├── services/            # Business logic & write operations
│   └── __init__.py
├── tests/               # Unit and API tests
│   ├── __init__.py
│   └── test_api.py
├── urls.py
└── views/               # Thin API views/endpoints
    └── __init__.py
