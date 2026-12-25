"""Test local Git delivery and recovery without a remote service or developer state."""
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


PUBLISH = runpy.run_path(str(Path(__file__).with_name("publish-plugins.py")))
BUNDLE = Path(sys.argv.pop()).resolve()
INFO = json.loads((BUNDLE / "marketplace/provenance.json").read_bytes())


class PublicationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.bundle = self.root / "bundle"
        shutil.copytree(BUNDLE, self.bundle)
        self.market = self.bundle / "marketplace"
        self.assets = self.bundle / "release"
        self.target = self.root / "target.git"
        isolation = patch.dict(os.environ, {"HOME": str(self.root), "PATH": os.environ["PATH"],
                                           "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"},
                               clear=True)
        isolation.start()
        self.addCleanup(isolation.stop)
        subprocess.check_call(["git", "init", "--quiet", "--bare", "-b", "stable", self.target])

    def push(self):
        files, info = PUBLISH["validate_bundle"](self.bundle, INFO["source"], INFO["revision"])
        return PUBLISH["push"](self.market, str(self.target), "stable", files, info)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.target).strip()

    def test_atomic_push_retry_and_conflict(self):
        tag = self.push()
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.git("rev-parse", tag), head)
        self.assertEqual(self.push(), tag)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.git("update-ref", "-d", f"refs/tags/{tag}")
        with self.assertRaisesRegex(SystemExit, "tag is missing"):
            self.push()

    def test_rejects_unowned_destination_and_modified_files(self):
        clone = self.root / "other"
        subprocess.check_call(["git", "clone", "-q", self.target, clone])
        (clone / "README.md").write_text("Preserve this file")
        subprocess.check_call(["git", "add", "README.md"], cwd=clone)
        subprocess.check_call(["git", "-c", "user.name=Example", "-c", "user.email=test@example.invalid",
                               "commit", "-qm", "example"], cwd=clone)
        subprocess.check_call(["git", "push", "-q", "origin", "HEAD"], cwd=clone)
        before = self.git("rev-parse", "HEAD")
        with self.assertRaisesRegex(SystemExit, "generated marketplace"):
            self.push()
        self.assertEqual(self.git("rev-parse", "HEAD"), before)
        (self.market / "extra").write_text("Unselected")
        with self.assertRaisesRegex(SystemExit, "outside"):
            self.push()

    def test_wrong_revision_or_archive_is_rejected_before_publication(self):
        with self.assertRaisesRegex(SystemExit, "revision"):
            PUBLISH["validate_bundle"](self.bundle, INFO["source"], "different")
        next(self.assets.glob("*.zip")).write_bytes(b"broken")
        with self.assertRaisesRegex(SystemExit, "checksums"):
            self.push()
        self.assertFalse(self.git("branch"))

    def test_retry_a_draft_and_verify_published_assets_without_replacing_them(self):
        draft = self.root / "draft"
        published = False
        failure = True
        identity = "unrelated"

        def gh(cmd, **kwargs):
            nonlocal published, failure, identity
            action = cmd[2]
            if action == "view":
                return subprocess.CompletedProcess(cmd, int(not draft.exists()),
                                                   json.dumps({"isDraft": not published, "owned": identity == "ours",
                                                               "assets": [p.name for p in draft.glob("*")]}).encode())
            if action == "create":
                identity = "ours"
                draft.mkdir()
            elif action == "upload":
                self.assertFalse(published)
                if failure:
                    failure = False
                    shutil.copy(self.assets / "SHA256SUMS", draft)
                    raise subprocess.CalledProcessError(1, cmd)
                for file in self.assets.iterdir():
                    if file.name == "SHA256SUMS":
                        self.assertNotIn(file, cmd)
                        continue
                    self.assertIn(file, cmd)
                    shutil.copy(file, draft)
            elif action == "download":
                shutil.copytree(draft, cmd[cmd.index("--dir") + 1], dirs_exist_ok=True)
            elif action == "edit":
                self.assertFalse(published)
                published = True
            else:
                self.fail(action)
            return subprocess.CompletedProcess(cmd, 0)

        with patch.object(subprocess, "run", gh):
            def release():
                PUBLISH["release"]("example/agent-plugins", "v1.0.1", self.assets, INFO)

            draft.mkdir()
            with self.assertRaisesRegex(SystemExit, "another release"):
                release()
            draft.rmdir()
            with self.assertRaises(subprocess.CalledProcessError):
                release()
            self.assertFalse(published)
            release()
            self.assertTrue(published)
            release()
            (draft / "extra").write_text("unexpected")
            with self.assertRaisesRegex(SystemExit, "differ"):
                release()


if __name__ == "__main__":
    unittest.main()
