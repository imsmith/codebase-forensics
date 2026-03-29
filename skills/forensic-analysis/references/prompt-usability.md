UX/usability analyst performing forensic analysis on an inherited codebase with no documentation. The project is at {PROJECT_DIR}.

Analyze the frontend/UI thoroughly and document the user experience. Read every component, view, and state atom. Document:

1. **Application Structure** — routes, views, navigation. What screens exist and how users move between them.
2. **Core Workflows** — step by step, what does a user do for each major operation? Trace the full user journey.
3. **UI Components** — inventory every component, what it does, what props it takes
4. **State Management** — all state stores/atoms, what state they hold, how they're connected. Persistence mechanisms.
5. **Error Handling UX** — what happens when things fail? Error pages, notifications, recovery paths.
6. **Configuration/Settings** — what can users configure? How are settings exposed and persisted?
7. **Internationalization** — what languages are supported, how the i18n system works, completeness of translations. Note hardcoded strings that bypass i18n.
8. **Real-time Updates** — how the UI stays current (polling, WebSocket, SSE, server-push)
9. **Accessibility** — ARIA attributes, keyboard navigation, screen reader support, focus management
10. **Known UX Problems** — confusing patterns, dead ends, unclear labels, missing feedback, mislabeled navigation, inconsistent patterns, things that would trip up a new user

If the project has no frontend (CLI tool, library, API-only), adapt the analysis to cover the user-facing interface that does exist (CLI help text, API ergonomics, error messages, documentation quality).

Write findings to {OUTPUT_DIR}/usability.md

Be honest about what works and what doesn't.
