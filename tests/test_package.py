"""Test valid repo layout and rejection of representative broken packages."""
import json
import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import maintain


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "repo"
        shutil.copytree(maintain.ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__", "dist"))

    def change_json(self, relative, mutate):
        p = self.root / relative
        obj = json.loads(p.read_text(encoding="utf-8"))
        mutate(obj)
        p.write_text(json.dumps(obj), encoding="utf-8")

    def test_valid_layout(self):
        maintain.check(self.root)

    def test_generating_agents_is_idempotent(self):
        maintain.generate(self.root)
        first = {p: (self.root / p).read_bytes() for p in maintain.generated(self.root)}
        maintain.generate(self.root)
        self.assertEqual(first, {p: (self.root / p).read_bytes() for p in first})
        maintain.check(self.root)

    def test_stale_agent_is_detected_and_repaired(self):
        path = self.root / maintain.CODEX_AGENT
        path.write_text("name = 'wrong'", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "stale"):
            maintain.check(self.root)
        maintain.generate(self.root)
        maintain.check(self.root)

    def test_version_mismatch(self):
        self.change_json(maintain.PLUGIN / "plugin.json", lambda x: x.update(version="9.0.0"))
        with self.assertRaisesRegex(ValueError, "version"):
            maintain.check(self.root)

    def test_bad_marketplace_path(self):
        self.change_json(".agents/plugins/marketplace.json", lambda x: x["plugins"][0]["source"].update(path="../outside"))
        with self.assertRaisesRegex(ValueError, "plugin path"):
            maintain.check(self.root)

    def test_invalid_skill_metadata(self):
        p = self.root / maintain.SKILL
        p.write_text(p.read_text(encoding="utf-8").replace("name: anti-ai-slop", "name: wrong"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "wrong canonical"):
            maintain.check(self.root)

    def test_duplicate_metadata(self):
        p = self.root / maintain.SKILL
        p.write_text(p.read_text(encoding="utf-8").replace("name: anti-ai-slop", "name: anti-ai-slop\nname: another"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            maintain.check(self.root)

    def test_injection_of_external_integration_rejected(self):
        (self.root / maintain.PLUGIN / ".mcp.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unexpected"):
            maintain.check(self.root)

    def test_agent_instruction_parity(self):
        _, body = maintain.skill_sections(maintain.read_text(self.root, maintain.SKILL))
        agent = tomllib.loads(maintain.read_text(self.root, maintain.CODEX_AGENT))
        self.assertEqual(maintain.AUDIT_ONLY + "\n" + body + "\n", agent["developer_instructions"])
        self.assertIn("do not modify files", agent["developer_instructions"])
        self.assertIn(body, maintain.read_text(self.root, maintain.CLAUDE_AGENT))
        self.assertIn("tools: Read, Glob, Grep", maintain.read_text(self.root, maintain.CLAUDE_AGENT))

    def test_multiline_delimiter_fallback(self):
        p = self.root / maintain.SKILL
        with p.open("a", encoding="utf-8") as f:
            f.write("\nExample delimiter: '''\n")
        maintain.generate(self.root)
        _, body = maintain.skill_sections(maintain.read_text(self.root, maintain.SKILL))
        agent = tomllib.loads(maintain.read_text(self.root, maintain.CODEX_AGENT))
        self.assertEqual(maintain.AUDIT_ONLY + "\n" + body + "\n", agent["developer_instructions"])
        maintain.check(self.root)

    def test_duplicate_eval_case_rejected(self):
        p = self.root / "evals/cases.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data.append(data[0])
        p.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            maintain.check(self.root)

    def test_canonical_source_update_requires_regeneration(self):
        p = self.root / maintain.SKILL
        with p.open("a", encoding="utf-8") as f:
            f.write("\nAdditional review guidance.\n")
        with self.assertRaisesRegex(ValueError, "stale"):
            maintain.check(self.root)
        maintain.generate(self.root)
        maintain.check(self.root)


if __name__ == "__main__":
    unittest.main()
