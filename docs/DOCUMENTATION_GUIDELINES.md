# Documentation Guidelines

## 1. Purpose

This document defines the standards and guidelines for writing, organizing, reviewing, and maintaining project documentation for the BaHam platform.

All team members responsible for documenting system modules must follow these guidelines to ensure consistency, clarity, and compatibility across the project.

The primary goal of this phase is to document **business requirements, system behavior, workflows, and business rules** before moving into technical design and implementation.

---

## 2. General Documentation Standards

All project documentation must follow these standards:

- **Language:** English.
- **Format:** Markdown (`.md`).
- **Writing style:** Clear, professional, concise, and unambiguous.
- **File naming:** Lowercase words separated by hyphens.
- **Headings:** Use standard Markdown heading levels.
- **Terminology:** Use consistent terms throughout the project.
- **Content:** Describe actual requirements and agreed decisions, not personal assumptions.

Avoid unnecessarily complicated language, vague descriptions, and repeated information.

Use examples when they help clarify a requirement or workflow.

---

## 3. Documentation Structure

Module documentation should be stored in:

`docs/modules/`

Each module must have its own Markdown file.

Examples:

- `accounts.md`
- `smart-charity.md`
- `donations.md`
- `knowledge-of-poverty-alleviation.md`
- `charity-ecosystem.md`
- `cooperative.md`
- `reports.md`

### 3.1 Recommended Module Documentation Template

Use the following structure as a guideline. Sections that are not relevant to a particular module may be omitted.

1. **Introduction and Purpose**
   - What is the module?
   - What problem does it solve?
   - What are its main objectives?

2. **Module Actors**
   - Who interacts with the module?
   - What responsibilities does each actor have?

3. **Main Features**
   - What are the main capabilities of the module?

4. **User Workflows**
   - How do users interact with the module?
   - What steps do they follow?

5. **Staff Workflows**
   - What operations can staff members perform?
   - What review or management processes exist?

6. **Business Rules**
   - What rules must the system enforce?
   - What restrictions or conditions apply?

7. **Statuses and State Transitions**
   - What statuses exist?
   - How does an item move from one status to another?
   - Who can perform each transition?

8. **User Dashboard**
   - What information and actions are available to users?

9. **Staff Dashboard**
   - What information and management tools are available to staff?

10. **Privacy and Security**
    - What information is visible to each actor?
    - What access restrictions must be enforced?

11. **Initial Release Scope**
    - Which features are expected in the first release?

12. **Out of Scope**
    - Which features are explicitly excluded from the initial release?

13. **Open Decisions**
    - Which requirements or decisions still need clarification?

The template is flexible. Do not add sections just to fill the document.

---

## 4. Project-Wide Decisions and Consistency

Every module must remain consistent with the project's established architecture, requirements, and business decisions.

The following decisions are currently established and must not be contradicted without team agreement.

### 4.1 User Accounts and Roles

- Each person has one user account.
- A user can have multiple roles simultaneously.
- Users do not need to select a role during initial registration.
- Beneficiary families do not have user accounts or direct roles in the platform.
- Public user roles and internal staff permissions are separate concepts.
- Staff members must not be granted privileges through ordinary public role management.

### 4.2 Staff Structure

- Initially, one staff member is expected to handle operational activities.
- The system should support the possibility of multiple staff members in the future.
- Future staff access should be configurable through permissions.
- Staff members must only access information and operations permitted by their responsibilities.

### 4.3 System Architecture

- The initial architecture direction is a Modular Monolith.
- Modules should have clear responsibilities and boundaries.
- Modules may interact when necessary, but their responsibilities must not be unnecessarily duplicated.
- Microservices are not part of the initial architecture plan.

### 4.4 General Privacy Principles

- Beneficiary families' personal information must be protected.
- Beneficiary identities must not be disclosed to public users without proper authorization.
- Users should only access their own private account information and records.
- Sensitive staff operations should be traceable.

These principles apply across modules unless an explicitly approved requirement defines otherwise.

**Important:** This section describes established project decisions. If a requirement appears to conflict with one of them, document the conflict under `Open Decisions` and discuss it with the project owner. Do not silently change an established decision.

---

## 5. Business Requirements vs. Technical Design

At the current stage, module documentation must primarily describe what the system should do and why.

Focus on:

- Business requirements
- User needs
- Actors and responsibilities
- Workflows
- Business rules
- Data visibility and access restrictions
- Expected system behavior
- Exceptional situations and possible errors

Do not independently finalize technical implementation decisions, including:

- Database table structures
- Database column names and types
- API endpoints and request/response schemas
- Backend or frontend implementation details
- Frameworks and third-party libraries
- Internal code structure
- Infrastructure and deployment configurations

These topics will be addressed in later technical design and implementation phases.

If a technical consideration is important, mention it as an open question rather than making an unapproved decision.

---

## 6. Module Boundaries and Interactions

Each module must have a clearly defined responsibility.

When documenting a module that interacts with other modules:

- Identify the related modules.
- Explain why the interaction is necessary.
- Describe what information or outcome is exchanged at the business level.
- Avoid duplicating another module's responsibilities.
- Do not assume that another module provides a feature unless it has been agreed upon.

For example, a module may use account information from the Accounts module without independently managing user registration or authentication.

Cross-module dependencies and unresolved questions should be documented clearly.

---

## 7. Handling Assumptions and Open Decisions

Writers must distinguish between confirmed requirements, suggestions, assumptions, and unresolved questions.

Use the following principles:

- **Confirmed Decision:** A requirement or behavior explicitly agreed upon by the project owner.
- **Suggestion:** An idea that may improve the module but has not yet been approved.
- **Assumption:** Something temporarily assumed to continue the analysis.
- **Open Decision:** A question that requires discussion or approval.

Do not present suggestions or assumptions as confirmed requirements.

Every unresolved issue should be listed in the `Open Decisions` section.

When useful, briefly explain:

- What the issue is.
- Why a decision is necessary.
- Which parts of the system may be affected.

---

## 8. Scope Management

Every module document must clearly distinguish between the initial release and future improvements.

### Initial Release Scope

List only the features agreed upon for the first release.

### Out of Scope

List features that are explicitly excluded from the initial release.

Do not automatically include every proposed feature in the first release.

Avoid expanding the scope of a module without discussing the impact on other modules and the overall project.

---

## 9. Writing Quality and Terminology

All writers must follow these rules:

- Use one consistent name for each role, entity, action, and status.
- Avoid using different terms for the same concept.
- Explain specialized terms when they first appear.
- Use bullet points for lists of requirements.
- Use numbered lists for sequential workflows.
- Use tables when comparing roles, permissions, or statuses.
- Keep paragraphs focused on one subject.
- Avoid ambiguous expressions such as "if necessary" or "as appropriate" unless the conditions are explained.

For example, if a module uses the status `Under Review`, do not refer to the same status elsewhere as `Reviewing` unless they represent different states.

---

## 10. Git Collaboration Workflow

Documentation must be developed through the project's Git repository.

### 10.1 Before Starting

1. Make sure the local repository is up to date.
2. Read this document.
3. Review relevant existing module documentation.
4. Confirm the assigned module and its scope with the project owner.

### 10.2 Working on a Separate Branch

Each documentation task should be completed in a separate branch.

Example:

```bash
git checkout main
git pull origin main
git checkout -b docs/donations-module
```

Use a descriptive branch name related to the assigned module.

### 10.3 Committing Changes

After completing the documentation:

```bash
git add docs/modules/donations.md
git commit -m "docs: add donations module documentation"
git push -u origin docs/donations-module
```

Replace the example file and branch names with the actual assigned module.

### 10.4 Pull Request

After pushing the branch:

1. Create a Pull Request targeting `main`.
2. Provide a short description of the documentation.
3. Mention important assumptions and unresolved decisions.
4. Request review from the project owner.
5. Wait for approval before merging.

**Do not directly push documentation changes to `main` unless explicitly authorized.**

---

## 11. Documentation Review Checklist

Before submitting a Pull Request, verify the following:

- [ ] The document is written in English.
- [ ] The file uses Markdown format.
- [ ] The file is stored in the correct directory.
- [ ] The file name follows the project's naming convention.
- [ ] The module's purpose and responsibilities are clear.
- [ ] Relevant actors and workflows are described.
- [ ] Business rules are explicitly stated.
- [ ] User and staff responsibilities are distinguished.
- [ ] Privacy and access restrictions are considered.
- [ ] Initial release scope is clearly defined.
- [ ] Out-of-scope features are identified.
- [ ] Unresolved decisions are listed separately.
- [ ] No unapproved technical decisions have been introduced.
- [ ] No established project-wide decisions have been contradicted.
- [ ] Related modules and dependencies are identified.
- [ ] The document has been reviewed for clarity and consistency.

---

## 12. Final Authority and Change Management

The project owner is responsible for approving module requirements and resolving conflicts between modules.

Documentation contributors may propose improvements, identify missing requirements, and suggest alternative approaches.

However:

- Contributors must not independently change established project-wide decisions.
- Conflicting requirements must be reported.
- Significant changes to an already approved module must be reviewed.
- Approved changes should be reflected in the relevant documentation.

This process helps keep the project consistent as more team members become involved.

---

## 13. Final Principle

The purpose of documentation is not simply to describe features.

It is to create a shared and reliable understanding of how the BaHam platform should work.

Every document should be clear enough that another team member can understand the module, its responsibilities, its workflows, and its relationship with the rest of the system without relying on undocumented assumptions.