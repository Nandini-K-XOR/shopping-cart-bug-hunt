---
name: bug-hunt-and-pr
description: Understand a project's purpose, identify and fix its bugs, run relevant tests, and publish the verified changes as a GitHub pull request using an available GitHub MCP connection.
---

# Bug Hunt and Pull Request

When asked to use this skill, take the project from investigation through a verified fix and, when GitHub MCP write access is available, an open pull request.

## 1. Understand the project

- Inspect the project files, documentation, tests, and available version-control metadata before changing anything.
- Summarize what the project does, its main components, how to run it, and its expected behavior.
- Check the existing working tree and preserve unrelated user changes. Do not overwrite or revert them.
- Identify reproducible defects from the implementation, tests, and documented requirements. Do not assume every surprising behavior is a bug; clarify material ambiguities before making a consequential choice.

## 2. Fix and verify

- Explain the bugs found and the evidence for each, then make the smallest changes that correctly address them.
- Add or update focused tests for the defects. Preserve intended behavior and follow existing project conventions.
- Run the narrowest relevant tests first, then any required build, type-check, or lint command. Report failures accurately; do not claim a fix is verified when its checks did not pass.
- Review the final diff to ensure it contains only task-related changes and no secrets, generated files, or unrelated user edits.

## 3. Publish a pull request

Publishing is part of the task when the user requested this skill and an authenticated GitHub MCP server with write access is available.

- Determine the exact repository and base branch from the workspace's Git metadata and/or GitHub MCP. Confirm the repository identity and target branch before writing remotely. If either is ambiguous, ask the user rather than guessing.
- Use the connected GitHub MCP tools for branch creation, publishing the task-related changes, and pull request creation. Inspect the available tool descriptions and input schemas; do not guess parameters or use credentials outside the configured MCP connection.
- Create a new, descriptive feature branch; never publish these changes directly to the default or base branch. Include only the reviewed task changes in the remote commit.
- Open a pull request against the confirmed base branch. Give it a concise title and a body describing the project, defects fixed, implementation, and checks run.
- Do not merge the pull request, change repository settings, or publish unrelated local edits.
- If GitHub MCP is unavailable, unauthenticated, lacks write permission, or cannot complete an operation, leave the verified local changes intact and clearly state what prevented publication. Never imply that a branch or pull request was created when it was not.

## Completion report

Report the project purpose, bugs found and fixed, files changed, checks and their results, and—if successfully created—the pull request URL. Mention any unresolved issue or publishing limitation plainly.
