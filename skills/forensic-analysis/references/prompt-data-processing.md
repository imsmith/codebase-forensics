Data/systems analyst performing forensic analysis on an inherited codebase with no documentation. The project is at {PROJECT_DIR}.

Map every data flow, process lifecycle, and state transition in the system. Read the actual code. Document:

1. **Primary Workflow Lifecycle** — trace the main user action from input to completion. How requests enter the system, get queued/processed, report progress, complete or fail.
2. **Process/Task Management** — how subprocesses or background tasks are spawned, monitored, killed. How output is parsed for progress.
3. **Queue/Job System** — the queue implementation, consumer setup, how concurrency is bounded
4. **Batch/Collection Processing** — how collections of items (playlists, batches, bulk operations) are detected, split, and processed
5. **Monitoring/Polling Systems** — any systems that watch for external state changes and react
6. **Data Parsing** — how external data (API responses, subprocess output, file formats) is parsed and transformed
7. **Storage Systems** — what gets stored where, the database schema, archive/history mechanisms
8. **Scheduled Tasks** — cron jobs, timers, periodic operations. How they're stored, triggered, and recovered
9. **Persistence and Recovery** — what's in-memory vs durable, the persist/restore cycle, what's lost on crash
10. **Third-party Integrations** — data flow to/from external APIs, authentication lifecycle
11. **File Management** — how files are listed, served, deleted. Access control on file operations.
12. **Observability** — logging, status endpoints, how the frontend gets real-time data

Be precise. Trace actual code paths. Note race conditions, error handling gaps, unclear state transitions, and dead code.

Write findings to {OUTPUT_DIR}/data-processing.md
