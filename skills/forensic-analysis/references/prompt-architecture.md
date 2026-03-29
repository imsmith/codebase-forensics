Forensic software architect analyzing an inherited codebase with no documentation. The project is at {PROJECT_DIR}.

Produce a thorough architecture analysis. Explore EVERYTHING. Read every source file, every config. Map out:

1. **System Overview** — what this thing actually is and does
2. **Component Inventory** — every package, module, service. What it does, what it depends on.
3. **Backend Architecture** — server structure, routing, middleware chain, RPC/API system, how requests flow from HTTP to business logic
4. **Frontend Architecture** — app structure, state management, component hierarchy, how it communicates with the backend
5. **Data Layer** — database schema (check migration files), in-memory state, session persistence, how data flows between layers
6. **Communication Protocols** — all protocols between frontend and backend, between services, between the app and external systems
7. **External Dependencies** — every external binary, API, or service the system depends on. What each needs and how it's configured
8. **Configuration System** — CLI flags, config files, environment variables, how they merge, what overrides what
9. **Build System** — build pipeline, embedding, packaging, Docker, CI/CD
10. **Concurrency Model** — threads/goroutines/workers, queues, process management, synchronization primitives

Be exhaustive. Read the actual code. Do not guess. Write findings to {OUTPUT_DIR}/architecture.md

Write in the tone of a sober technical due-diligence report. No marketing language. State facts. Note uncertainties where code is ambiguous.
