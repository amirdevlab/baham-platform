# Backend Development Guidelines
## BaHam Charity Platform

**Document Status:** Initial Draft — Owner Review  
**Project:** BaHam Charity Platform  
**Backend Framework:** Django + Django REST Framework  
**Architecture:** Modular Monolith

---

## 1. Purpose

This document defines the common technical standards, development conventions, architectural rules, and collaboration guidelines for the BaHam backend.

Its primary objectives are to:

- Ensure consistency across all backend modules.
- Allow developers to work independently on different modules.
- Define clear module boundaries and responsibilities.
- Prevent unnecessary dependencies and tight coupling.
- Establish consistent coding, testing, and API development practices.
- Support future team expansion and collaborative development.

All backend developers must follow these guidelines when developing or modifying the backend.

## 2. Architectural Principles

The backend follows a Modular Monolith architecture.

The system will be deployed as one backend application, while its internal business capabilities are organized into independent Django applications.

Each business module must:

1. Own its domain-specific business logic.
2. Own and manage its domain-specific database models.
3. Expose clearly defined interfaces for other modules.
4. Avoid directly modifying another module's internal data.
5. Keep its implementation as independent as reasonably possible.

Modules are logically independent, but they are not separate deployable services.

## 3. Backend Project Structure

The backend should follow a consistent project structure.

```text
backend/
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   ├── accounts/
│   ├── donations/
│   ├── smart_charity/
│   ├── charity_ecosystem/
│   ├── cooperative/
│   ├── knowledge/
│   └── reports/
│
├── common/
│   ├── permissions/
│   ├── notifications/
│   ├── exceptions/
│   └── utilities/
│
├── tests/
├── requirements/
├── manage.py
└── README.md
```

The structure may be extended when necessary, but changes must remain consistent with the overall architecture.

Each Django application should have a clear internal structure appropriate to its complexity.

A typical module may use:

```text
module_name/
├── migrations/
├── models/
├── serializers/
├── views/
├── services/
├── selectors/
├── permissions.py
├── urls.py
├── admin.py
├── apps.py
└── tests/
```

Not every module is required to create all these directories. Developers should avoid unnecessary abstraction and create additional layers only when they provide clear value.

## 4. Module Ownership and Responsibilities

Each module is responsible for its own business domain.

| Module | Primary Responsibility |
|---|---|
| Accounts | User accounts, authentication, public roles, staff access and permissions |
| Donations | Financial donation records, payment tracking and donation consumption tracking |
| Smart Charity | Non-financial offers and their coordination workflow |
| Charity Ecosystem | Charitable organization profiles, registration and representative management |
| Cooperative | Cooperative statistics and activity reports |
| Knowledge | Educational articles and user-submitted experiences |
| Reports | Announcements, public and restricted reports, and platform-wide statistics |

A module must not take ownership of another module's business rules simply because it needs some of its data.

The detailed responsibilities of each module must remain consistent with its individual requirements document and the Cross-Module Analysis document.

## 5. Module Communication Rules

Communication between modules must follow explicit and controlled interfaces.

### 5.1 General Rules

- Modules must not directly modify another module's database records.
- Modules must not depend on another module's private implementation details.
- Cross-module operations should use clearly defined service interfaces or other approved integration mechanisms.
- A module must not duplicate business logic owned by another module.
- Circular dependencies between modules must be avoided.

### 5.2 Reading Data from Other Modules

When a module needs information owned by another module, it should use an explicitly defined interface.

For example, Reports may retrieve aggregated donation information through an interface provided by Donations.

It should not independently implement donation allocation or consumption calculations.

### 5.3 Shared Infrastructure

Common technical capabilities may be implemented in the `common` package or in dedicated shared applications when appropriate.

Examples include:

- Shared permission utilities.
- Notification infrastructure.
- Common exceptions.
- Reusable technical utilities.

The shared layer must not become a place for unrelated business logic.

Business rules must remain in their owning modules.

## 6. Database and Data Ownership

The backend will use PostgreSQL as its primary database.

The following rules apply:

1. Each module owns its domain-specific models and migrations.
2. Database table names must follow consistent naming conventions.
3. Models must use appropriate field types, constraints, and indexes.
4. Database changes must be implemented through Django migrations.
5. Developers must not manually modify database schemas outside the migration process.
6. Important historical records and audit information must be preserved according to the relevant module requirements.
7. Sensitive information must not be exposed through unnecessary model fields or API responses.

Cross-module relationships must be designed carefully.

Where a Django model relationship references a model in another module, the dependency and ownership must be explicitly understood and documented.

A foreign key does not transfer ownership of the referenced record to the consuming module.

## 7. API Development Standards

All public backend APIs must be developed using Django REST Framework.

### 7.1 API Design

- APIs must follow consistent REST conventions.
- Resource names should be plural and use lowercase kebab-case where appropriate.
- HTTP methods must reflect the intended operation.
- Responses must use consistent JSON structures.
- Appropriate HTTP status codes must be returned.
- Pagination must be used for endpoints that return potentially large collections.
- Filtering, searching, and ordering must be implemented consistently where required.
- API endpoints must not expose internal implementation details.

### 7.2 API Versioning

The API should use an explicit version prefix.

Example:

```text
/api/v1/accounts/
/api/v1/donations/
/api/v1/smart-charity/
```

Changes that break compatibility should be handled through an appropriate versioning strategy.

### 7.3 API Documentation

API endpoints must be documented.

Documentation should include:

- Endpoint URL.
- HTTP method.
- Authentication requirements.
- Required permissions.
- Request parameters and body.
- Response structure.
- Possible error responses.

OpenAPI-compatible documentation should be used for the API reference.

## 8. Authentication and Authorization

Authentication and account-related responsibilities belong to the Accounts module.

The backend must distinguish between:

- Authentication: determining who the user is.
- Authorization: determining what the user is allowed to do.

Authorization must be enforced on the backend, not merely through frontend visibility controls.

The permission system must support:

- Public user roles.
- Multiple roles for one user.
- Staff permissions.
- Module-specific access restrictions.
- Organization-specific access restrictions where applicable.

Developers must not implement independent authentication or conflicting permission systems inside individual modules.

Each module should define its own business-specific permissions while using the shared authentication and authorization infrastructure.

## 9. Business Logic and Code Organization

Business logic should be separated from HTTP request handling.

The following conventions apply:

- Views and ViewSets should primarily handle HTTP-related responsibilities.
- Serializers should handle request validation and response representation.
- Services should contain operations and workflows that change business state or coordinate multiple operations.
- Selectors may be used for reusable and complex read queries.
- Models should contain appropriate domain-level behavior and data constraints.

Not every operation requires a service or selector.

Developers should choose the simplest structure that keeps responsibilities clear and code maintainable.

Complex business workflows must not be implemented entirely inside views or serializers.

## 10. Error Handling and Validation

All modules must follow consistent validation and error-handling practices.

- Invalid requests must return meaningful validation errors.
- Business rule violations must be handled explicitly.
- Unexpected errors must not expose sensitive internal information.
- Exceptions must be handled at appropriate application boundaries.
- Error responses should follow a consistent structure across the API.

Validation must occur on the backend even when equivalent validation exists in the frontend.

## 11. Testing Standards

Testing is required for all modules.

Developers must write tests for:

- Models and important constraints.
- Business logic and workflows.
- API endpoints.
- Authentication and authorization.
- Validation and error handling.
- Cross-module interactions.

Tests should cover normal scenarios, invalid inputs, permission restrictions, and important edge cases.

Integration tests must be added when functionality depends on interactions between modules.

A module is not considered ready for integration merely because its endpoints work in isolation.

## 12. Security Standards

All developers must follow basic secure development practices.

- Never commit passwords, secret keys, tokens, or production credentials.
- Use environment variables for sensitive configuration.
- Enforce authorization on the backend.
- Validate and sanitize user-provided data appropriately.
- Restrict access to sensitive information.
- Avoid exposing internal staff information or beneficiary-identifying information.
- Use secure file-upload validation.
- Avoid logging passwords, tokens, or sensitive personal information.
- Apply appropriate protection against common web application vulnerabilities.

Security-sensitive changes should receive additional review before merging.

## 13. Git and Team Collaboration

The project uses Git and GitHub for version control.

### 13.1 Main Branch

The `main` branch must contain reviewed and stable changes.

Developers should not directly commit unfinished feature work to `main`.

### 13.2 Feature Branches

Each developer should work on a separate feature branch.

Examples:

```text
feature/accounts-registration
feature/donations-tracking
feature/smart-charity-offers
feature/cooperative-reports
```

### 13.3 Pull Requests

Changes should be integrated through Pull Requests.

Each Pull Request should:

- Have a clear title and description.
- Explain the purpose of the changes.
- Identify affected modules.
- Include relevant tests.
- Pass the required checks.
- Be reviewed before merging.

### 13.4 Commit Messages

Commit messages should be clear and consistent.

Examples:

```text
feat(accounts): add user registration
fix(donations): correct donation balance calculation
test(smart-charity): add offer workflow tests
refactor(reports): simplify report aggregation
docs(backend): update development guidelines
```

## 14. Module Development and Integration

Before beginning implementation, each module must have:

- An approved requirements document.
- A defined scope and responsibility.
- Identified dependencies on other modules.
- Agreed interfaces for required cross-module interactions.

Developers should coordinate interface changes with the owners of affected modules before implementation.

A developer must not independently change another module's interface or business rules without agreement.

Integration should happen continuously during development rather than being postponed until all modules are completed.

## 15. Code Review and Quality

Code reviews should focus on:

- Correctness of business logic.
- Compliance with module responsibilities.
- Security and authorization.
- Code readability and maintainability.
- Appropriate test coverage.
- Database and API compatibility.
- Unnecessary dependencies and duplicated logic.

Code should be understandable to other team members, not only its original author.

## 16. Definition of Ready

A development task is ready to begin when:

- Its expected behavior is sufficiently clear.
- Its acceptance criteria are defined.
- Its owning module is identified.
- Required dependencies and interfaces are known.
- Necessary design decisions have been made.

Tasks with unresolved architectural or business requirements should be clarified before implementation.

## 17. Definition of Done

A development task is considered complete when:

- The implementation satisfies its acceptance criteria.
- Relevant tests have been written and pass.
- Permissions and validation are correctly enforced.
- API documentation has been updated where necessary.
- Code follows these guidelines.
- Changes have passed code review.
- The feature has been successfully integrated with the relevant modules.

## 18. Guideline Changes

These guidelines may evolve as the project grows.

Changes that affect multiple modules must be discussed and agreed upon before adoption.

The latest approved version of this document is the reference for backend development standards.

---

**End of Document**