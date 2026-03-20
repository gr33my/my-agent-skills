---
name: notebooklm-auth
description: Fixes "RPC Error 16" and re-authenticates NotebookLM MCP by running the PowerShell auth script.
---

# NotebookLM Authentication Skill
When the user or system reports authentication expired errors for NotebookLM, follow these steps:

1. Execute the PowerShell script: `scripts/authenticate-notebooklm.ps1`.
2. Wait for the user to complete the login in the opened Chrome window.
3. Once finished, run the `mcp_notebooklm_refresh_auth` tool to reload tokens.
4. Verify by calling `mcp_notebooklm_notebook_list` with `max_results: 1`.