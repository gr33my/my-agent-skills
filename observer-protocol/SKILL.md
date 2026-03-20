---
name: observer-protocol
description: Initializes a state-aware housekeeping layer to manage long-term optimization tasks using a decoupled tracking JSON ledger. Enforces zero-loss resumption and traceability.
trigger: optimization
---

# Observer Protocol

## Goal
To solve the "housekeeping" problem in complex or long-running tasks by enforcing a persistent Optimization Ledger. This ledger functions as a single source of truth for the system state, avoiding reliance on volatile agent memory.

## Instructions

When the Observer Protocol is initialized for an optimization task, follow these steps strictly:

### 1. Phase Initialization
Before starting any significant phase of work:
*   Read the current state from the Optimization Ledger using `scripts/state_manager.py read`.

### 2. Pre-Flight Check (Circuit Breaker)
*   **MANDATORY:** You MUST run `scripts/integrity_check.py` to prove the "physical" workspace state matches the "documented" ledger state.
*   If the script exits with a non-zero exit code, **HALT WORK** and report the failure.

### 3. Execution
*   Perform the required optimization steps (e.g., code modifications, analysis).

### 4. State Documentation
*   Use `scripts/state_manager.py` to write new metrics, step increments, and statuses into the Optimization Ledger (`optimization_ledger.json`). Ensure timestamps and actions are documented.
    *   Example: `python scripts/state_manager.py update "in_progress" "Migrated database schema" --step`

### 5. Post-Flight Verification
*   **MANDATORY:** Run `scripts/integrity_check.py` again to confirm the ledger is perfectly synchronized with the workspace before completing the phase.

## Constraints
*   **Atomicity:** All updates to the ledger MUST use `state_manager.py` to prevent corruption. Do not manually edit the json file.
*   **Trigger:** Always use this protocol when an "optimization task" or the "Observer Protocol" is mentioned by the user.
*   **Execution Tools:** Use `run_command` to execute Python scripts located in this skill's `scripts/` directory. Use absolute paths when executing.
*   **Security:** Only standard Python libraries are permitted for these scripts to prevent GhostClaw dependency vulnerabilities. Do not install external packages for this protocol.

## Resources
*   Ledger Template: `./examples/optimization_ledger.json`
*   State Manager: `./scripts/state_manager.py`
*   Integrity Checker: `./scripts/integrity_check.py`
