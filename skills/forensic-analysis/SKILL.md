---
name: forensic-analysis
description: This skill should be used when the user asks to "analyze this codebase", "document this codebase", "forensic analysis", "codebase audit", "technical due diligence", "post-acquisition analysis", "what does this code do", or invokes /audit. Dispatches 5 parallel agents and produces a unified report.
---

# Forensic Codebase Analysis

Perform a comprehensive forensic analysis of an inherited, undocumented, or poorly-documented codebase. Produce a sober, post-acquisition-style technical report covering architecture, operations, security, quality, and a prioritized improvement roadmap.

## When to Use

- Inherited codebase with no documentation
- Post-acquisition technical due diligence
- Onboarding onto a project with departed maintainers
- Any codebase where "what does this thing do" is the primary question

## Process

### Step 1: Prepare Output Directory

Create the output directory. Default: `.legacy/docs/` in the project root. Accept user override.

```bash
mkdir -p <output-dir>
```

### Step 2: Dispatch Five Parallel Agents

Launch all five agents simultaneously using the Agent tool. Each agent MUST be launched with `mode: "bypassPermissions"` and `run_in_background: true`.

Load the agent prompts from the reference files in this skill's `references/` directory. Each file contains the complete prompt for one agent:

| Agent Name | Reference File | Output File |
|------------|---------------|-------------|
| `arch-analyst` | `references/prompt-architecture.md` | `<output-dir>/architecture.md` |
| `security-analyst` | `references/prompt-security.md` | `<output-dir>/security.md` |
| `data-analyst` | `references/prompt-data-processing.md` | `<output-dir>/data-processing.md` |
| `ux-analyst` | `references/prompt-usability.md` | `<output-dir>/usability.md` |
| `quality-analyst` | `references/prompt-quality.md` | `<output-dir>/quality.md` |

Read each reference file and use its contents as the agent prompt. Substitute `{OUTPUT_DIR}` and `{PROJECT_DIR}` in each prompt with the actual paths before dispatching.

### Step 3: Handle Agent Write Failures

Agents may fail to write files due to sandbox permissions. If an agent completes but reports it could not write:

1. Note the agent's transcript output file path (returned in the task notification)
2. Run the extraction script via Bash:
   ```bash
   python3 scripts/extract-report.py <transcript-path> <target-output-file>
   ```
   The script is at `scripts/extract-report.py` in this skill's directory. It parses the JSONL transcript, finds the last Write tool call, and writes the content to the target file.
3. If the script is unavailable, use SendMessage to resume the agent and tell it the directory exists and it has permission to write.

### Step 4: Read All Five Reports

Once all reports are written, read each one in parallel.

### Step 5: Synthesize Final Report

Combine and correlate findings from all five reports into `<output-dir>/CODEBASE_ANALYSIS.md`.

The final report structure:

```markdown
# [Project Name]: Post-Acquisition Technical Codebase Analysis

**Date / Version / Commit / Context**

## 1. Architecture
- System overview, technology stack, package/module map
- Communication architecture (protocols, API surfaces)
- Data architecture (databases, persistence, state management)
- Concurrency model
- Configuration system
- Build and deployment

## 2. Concept of Operations
- Core user workflows (step by step, traced through code)
- Subsystem operations (scheduling, monitoring, integrations)
- Persistence and recovery behavior

## 3. Security Issues
- Critical / High / Medium findings with file references
- Positive findings (what's done right)

## 4. Quality Issues
- Test coverage assessment
- Error handling patterns
- Documentation state
- Architectural debt
- Data races and concurrency issues
- Naming defects
- Frontend quality

## 5. Roadmap for Improvements
- Phase 0: Stop the Bleeding (crash/data-loss fixes)
- Phase 1: Security Hardening
- Phase 2: Stabilization (tests, CI, bug fixes)
- Phase 3: Architecture Simplification
- Phase 4: Feature Completeness

Appendix: Links to individual analysis reports
```

### Tone and Style

- Write like a sober technical due-diligence report
- State facts, not opinions. Cite file paths and line numbers.
- Note uncertainties where code is ambiguous
- No marketing language, no encouragement fluff
- Rate security findings by severity (CRITICAL / HIGH / MEDIUM / LOW / INFORMATIONAL)
- Grade quality areas (GOOD / ADEQUATE / POOR / CRITICAL)
- Roadmap items include effort estimates

## Additional Resources

### Reference Files

Agent prompts (read these to dispatch agents):
- **`references/prompt-architecture.md`** — Architecture analyst prompt
- **`references/prompt-security.md`** — Security analyst prompt
- **`references/prompt-data-processing.md`** — Data processing analyst prompt
- **`references/prompt-usability.md`** — Usability analyst prompt
- **`references/prompt-quality.md`** — Quality analyst prompt

### Scripts

- **`scripts/extract-report.py`** — Extract report content from agent transcripts when agents fail to write files due to sandbox permissions
