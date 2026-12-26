# Anti AI-Slop Toolkit

A quality-review skill and independent auditor for Claude Code and OpenAI Codex. It catches substantive defects, unsupported claims, generic filler, security risks, and missing verification without guessing whether AI authored the content.

**Version:** 0.1.0 (initial release candidate). No runtime dependencies, MCP servers, API keys, telemetry, or automatic hooks are bundled.

## What it does

- **Audit** (default): evidence-based findings, severity, and actionable fixes; no file edits.
- **Revise**: targeted improvements when explicitly requested, preserving business logic and functional behavior.
- **Verify**: assess existing changes against requirements and tests; no unqualified approval when checks are missing or fail.

The skill supports code (including SQL and integrations), writing, analysis, documents, and UI/UX. The optional diagnostic score is an estimate of observed quality deficits, **not** an AI authorship detector. The independent auditor is deliberately inspection-only; use the main agent for implementation or authorized tests.

## Installation

Use one skill installation route per project to avoid duplicate discovery. Start a new session after installation. Install only from a checkout you trust. Replace `<owner>` with the actual GitHub account or organization after publication.

### Claude Code: marketplace

Inside Claude Code:

```text
/plugin marketplace add <owner>/anti-ai-slop-toolkit
/plugin install anti-ai-slop@panlip-toolkit
/anti-ai-slop:anti-ai-slop Audit my changes; do not edit files.
```

For a local checkout (from repository root):

```sh
claude plugin validate ./plugins/anti-ai-slop
claude --plugin-dir ./plugins/anti-ai-slop
```

Use the same namespaced command in the session. Ask Claude to delegate an audit to the included `anti-ai-slop:auditor` agent. Its tools are limited to reading and searching; it cannot actually run a test suite.

### Codex: marketplace (desktop)

From a terminal with an installed Codex CLI:

```sh
codex plugin marketplace add <owner>/anti-ai-slop-toolkit
codex plugin marketplace list
```

Alternatively, from the local checkout, run `codex plugin marketplace add .`. Restart the desktop app, open Plugins Directory, select **Panlip Toolkit**, and install **anti-ai-slop**. Select the installed skill in the skill picker and ask it to audit your changes.

On CLI builds that expose `codex plugin add` (confirmed on 0.180.0-alpha.5.1), you can install directly after adding the marketplace:

```sh
codex plugin add anti-ai-slop@panlip-toolkit
codex plugin list --marketplace panlip-toolkit
```

The installed skill is namespaced as `anti-ai-slop:anti-ai-slop`; select it in the picker or invoke `$anti-ai-slop:anti-ai-slop` in supporting clients.

Marketplace installation and visibility depend on the client/version. The standalone route below works without a marketplace. The Codex plugin exposes the skill; to use the custom Codex subagent, install its TOML definition separately.

### Standalone installation (both platforms)

Copy the entire folder `plugins/anti-ai-slop/skills/anti-ai-slop/` to one destination:

| Client | Project scope (target project root) | User scope (home directory) |
|---|---|---|
| Claude Code | `.claude/skills/anti-ai-slop/` | `~/.claude/skills/anti-ai-slop/` |
| Codex | `.agents/skills/anti-ai-slop/` | `~/.agents/skills/anti-ai-slop/` |

The destination must contain `SKILL.md` directly. On Windows, `~` means your user profile. Do not overwrite an existing skill without reviewing it.

Claude Code: `/anti-ai-slop Audit this diff.`

Codex: `$anti-ai-slop Audit this diff.`

### Standalone custom auditor

| Client | Source in this repository | Destination in target project |
|---|---|---|
| Claude Code | `plugins/anti-ai-slop/agents/auditor.md` | `.claude/agents/auditor.md` |
| Codex | `integrations/codex/anti-ai-slop.toml` | `.codex/agents/anti-ai-slop.toml` |

Use the corresponding subdirectory in your home directory for user scope. Ask the parent agent to delegate an audit to `auditor` (standalone Claude) or `anti-ai-slop` (Codex). Custom agent availability depends on client and configuration. Codex inherits parent permissions; instructions alone are not security isolation.

## Example prompts

```text
Audit this SQL query. Check correctness, cardinality, injection,
transaction behavior and production risks. Do not run mutations.

Revise this incident update in Indonesian. Preserve every fact
and do not invent an ETA.

Verify this Spring Boot patch against its requirements.
Differentiate executed tests from static inspection.
```

## Verification semantics

| Status | Meaning |
|---|---|
| PASS | Observed evidence supports the check |
| FAIL | Observed evidence proves a defect or failed check |
| STATIC REVIEW | Inspected, no runtime validation |
| NOT RUN | Applicable but not executed |
| N/A | Not applicable |

A prompt is not an enforcement boundary. Do not expose credentials/customer data, run production changes through this toolkit, or treat its verdict as certification.

## Development

Python 3.11+ (standard library only) for maintainer tooling, not skill use:

```sh
python scripts/maintain.py generate
python scripts/maintain.py check
python -m unittest discover -s tests -v
```

Edit the canonical skill first, then regenerate both auditor definitions. The check verifies package metadata, marketplace paths, and generated files. Tests exercise package checks and mutation detection. See [validation report](docs/VALIDATION.md), [evaluation cases](evals/README.md) for behavioral testing on actual clients, and [release checklist](docs/RELEASING.md) before publishing.

## Compatibility and limitations

The layouts follow [Claude Code plugin docs](https://code.claude.com/docs/en/plugins/create), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents), [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), [OpenAI skills](https://developers.openai.com/plugins/build/skills), and [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents). Documentation checked 2026-12-26. Native loading and skill discovery passed on Claude Code 2.1.319 and Codex CLI 0.180.0-alpha.5.1; authenticated model invocation and agent delegation remain blocked/unverified. See [validation report](docs/VALIDATION.md). Structural and loader checks alone do not certify model output.

## License

[MIT](LICENSE).
