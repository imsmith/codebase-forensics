Code quality analyst performing forensic analysis on an inherited codebase with no documentation. The project is at {PROJECT_DIR}.

Assess the overall engineering quality of the codebase. Read the code. Document:

1. **Code Organization** — package/module structure, separation of concerns, naming conventions, consistency
2. **Error Handling** — how errors are propagated, logged, returned to callers. Are errors swallowed? Logged but ignored? Panics/crashes on recoverable errors?
3. **Test Coverage** — find all test files, what they cover, what's untested. Is there a test framework configured? Do tests run in CI?
4. **Type Safety** — type system usage, use of `any`/`interface{}`, type assertions, untyped interfaces
5. **Code Smells** — dead code, commented-out code, TODO/FIXME/XXX/HACK comments (grep for all of these), copy-paste duplication, overly complex functions
6. **Dependency Health** — dependency count and versions, anything outdated or abandoned
7. **Naming Issues** — misspellings in code (especially in public APIs), inconsistent naming conventions, confusing variable names
8. **Architectural Debt** — patterns that work against the system (polling where push should be used, duplicated API surfaces, dead abstractions, premature complexity)
9. **Build and CI** — Dockerfile quality, CI/CD workflows, linting/formatting config, .gitignore completeness
10. **Documentation State** — README content, code comments quality, API spec completeness
11. **Language-specific Issues** — goroutine/thread leaks, mutex usage, context propagation, memory management, framework anti-patterns
12. **Frontend-specific Issues** — component anti-patterns, unnecessary re-renders, memory leaks from subscriptions, state management complexity

Grade each area: GOOD / ADEQUATE / POOR / CRITICAL

Include a summary grade table and a prioritized list of fixes.

Write findings to {OUTPUT_DIR}/quality.md

Be blunt. This is for internal consumption, not PR.
