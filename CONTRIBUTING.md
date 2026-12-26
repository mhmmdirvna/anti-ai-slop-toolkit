# Contributing

Keep the canonical skill concise and behavior-focused. Specify a concrete use case and evidence for any new rule. Avoid hard-coded model IDs, assumptions about AI authorship, and platform-specific features in portable skill metadata.

1. Edit `plugins/anti-ai-slop/skills/anti-ai-slop/SKILL.md`.
2. Regenerate generated auditor definitions (`python scripts/maintain.py generate`).
3. Run the checks in README and add a behavioral case for a fixed failure.
4. Submit a narrow pull request with before/after evidence, test status, and any limitations. Use synthetic examples only.
