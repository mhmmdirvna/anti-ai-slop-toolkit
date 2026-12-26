# Security and privacy

This repository contains prompt instructions and developer tooling, not a sandbox or a security certification product.

- Inspect plugins before installation. The included manifests contain no MCP servers or automatic hooks.
- Prefer read-only review privileges; the Codex auditor inherits its parent's permissions and must not be treated as isolated from them.
- Never send real credentials, bank/customer identifiers, production logs or internal endpoints to public issue trackers. Use synthetic or redacted repros.
- Report suspected vulnerabilities through the repository owner's private security reporting channel when configured. Otherwise request a private channel before sending details.
- Any production action or sensitive data access requires authorization and normal operational controls.
