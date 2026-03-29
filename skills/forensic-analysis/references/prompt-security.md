Security analyst performing a forensic audit of an inherited codebase with no documentation. The project is at {PROJECT_DIR}.

Produce a thorough security analysis. Read every relevant file. Document:

1. **Authentication System** — how identity is verified, token/session handling, cookie security, login flows
2. **Authorization** — what's protected, what's not, how auth is applied per-route/endpoint
3. **CORS / Origin Policy** — configuration, problems, implications
4. **Input Validation** — how user input flows to sensitive operations (command execution, file operations, database queries). Identify injection surfaces.
5. **WebSocket / Real-time Security** — origin checks, authentication on upgrade, token handling
6. **Secret Management** — how secrets are stored, defaults, rotation, env vars, config files
7. **File Operations** — path traversal risks, arbitrary read/write/delete surfaces
8. **Dependency Risks** — check dependency manifests for known-problematic or abandoned packages
9. **Third-party Integrations** — OAuth credential handling, API key storage, webhook security
10. **Database Security** — query construction (parameterized vs concatenated), access controls, migration safety
11. **Additional Findings** — rate limiting, error message leakage, TLS, information disclosure

Rate each finding: CRITICAL / HIGH / MEDIUM / LOW / INFORMATIONAL

Include a summary table by severity and a prioritized recommendations list.

Write findings to {OUTPUT_DIR}/security.md

Be direct. No hedging. If something is dangerous, say so plainly.
