# Release checklist

The repository is designed for GitHub distribution; publishing and model/runtime smoke testing are separate actions.

1. Confirm the author name, MIT licensing and rights to distribute the source material. Review for confidential company or customer information. No real production data belongs in the repository.
2. Edit the canonical skill; regenerate auditor definitions with `python scripts/maintain.py generate`. Update the matching versions in both plugin manifests and the Claude marketplace entry. Update the README and changelog.
3. Run `python scripts/maintain.py check` and `python -m unittest discover -s tests -v`. CI repeats structural checks across Windows and Linux.
4. Record Claude/Codex versions. Test the standalone skill on each client. On Claude, run `claude plugin validate ./plugins/anti-ai-slop` and use the local plugin. On Codex, add the local marketplace and use the desktop plugin. Verify the intended skill is discovered and the custom agent can be delegated to. Do not treat local validator output as proof of prompt behavior.
5. Run the behavior cases in [evals](../evals/README.md). Record actual outputs, failures and missing checks. Fix reproducible issues before calling the release runtime-validated.
6. Create an empty GitHub repository named `anti-ai-slop-toolkit`, confirm visibility, then from this directory:

   ```sh
   git init -b main
   git add .
   git diff --cached --check
   git diff --cached --stat
   git commit -m "Initial anti-ai-slop toolkit"
   git remote add origin https://github.com/<owner>/anti-ai-slop-toolkit.git
   git push -u origin main
   ```

   If the repository already has a remote/history, inspect it rather than reinitializing or force-pushing. Replace the owner placeholder with your actual GitHub handle. If a local initial commit already exists, skip init/add/commit.
7. Verify marketplace discovery for the actual GitHub repository from a clean test checkout. Tag `v0.1.0` only after the desired checks pass; optionally publish a GitHub Release with the verification report and known limitations. Public plugin-store submission is a separate process.

No automatic publishing workflow, credentials, hooks, external service or destructive setup commands are included.
