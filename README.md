# Antigravity Agent Skills

A collection of high-performance, modular AI agent skills for the **Antigravity** autonomous coding assistant. These skills extend the base capabilities of Antigravity agents with specialized logic, domain-specific knowledge, and automated workflows.

## 🚀 Featured Skills

This repository houses the following active agent skills:

### 🧩 Core Meta-Skills
*   **[skills-agent](./skills-agent/)**: The "Skill Architect." Autonomously generates, structures, and scaffolds new Antigravity capabilities following strict directory and metadata conventions.
*   **[plan-optimizer](./plan-optimizer/)**: The "Quality Gate." Systematically reviews and refines technical implementation plans to ensure architectural compliance and procedural rigor before execution.
*   **[observer-protocol](./observer-protocol/)**: The "Housekeeper." Implements a state-aware layer for long-running tasks, using a persistent ledger to ensure zero-loss resumption and workspace integrity.

### 🌐 Frontend & Design
*   **[tailwindcss-agent](./tailwindcss-agent/)**: Specializes in Tailwind CSS v4. Enforces CSS-first configurations, OKLCH color palettes, and Oxide-engine optimizations while eliminating legacy v3 anti-patterns.
*   **[rapid-bs-prototyping-global](./rapid-bs-prototyping-global/)**: The "Bootstrap Architect." Enforces semantic HTML, WCAG 2.1 AA accessibility, and logic-driven Bootstrap 5 layouts.

### 🔌 Integrations & Utilities
*   **[newbook-api-integration](./newbook-api-integration/)**: Provides specialized directives for the Newbook REST API, handling its unique POST-only architecture, dual-auth handshakes, and strict rate limiting.
*   **[notebooklm-auth](./notebooklm-auth/)**: A utility skill for automating the re-authentication process for the NotebookLM MCP server.

---

## 🛠 Usage & Structure

Each skill follows a standardized directory structure to ensure portability and deterministic execution:

```text
skill-name/
├── SKILL.md      # The main directive file (entry point for the agent)
├── scripts/       # Automation scripts (Python, Bash, etc.)
├── references/    # Architectural docs, macros, and design tokens
└── examples/      # Reference implementations and mock data
```

### How Agents Use These Skills
Antigravity agents automatically discover these skills by parsing the `SKILL.md` frontmatter. When a user request matches a skill's `description` or `trigger`, the agent loads the corresponding directives into its active context.

## 🤝 Contribution

To add a new skill to this repository:
1. Use the `/create-skill` command (powered by `skills-agent`).
2. Follow the standard directory scaffolding.
3. Ensure every skill includes a `Constraints` section in its `SKILL.md` for safety.

---

*Note: This repository is configured to exclude official WordPress ecosystem skills to maintain a streamlined, custom capability set.*
