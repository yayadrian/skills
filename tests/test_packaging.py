import importlib.util
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


installer = load("install")
validator = load("validate")


class InstallationTests(unittest.TestCase):
    def test_all_discovery_links_resolve_to_complete_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            result = installer.install(ROOT, destination)
            self.assertEqual(len(result), 4)
            for item in result:
                installed = Path(item["path"])
                self.assertTrue(installed.is_symlink())
                self.assertTrue((installed / "SKILL.md").is_file())
                self.assertTrue((installed / "references" / "hosts.md").is_file())
                self.assertEqual(installed.resolve(), ROOT / "skills" / installed.name)

    def test_conflicts_do_not_partially_install_or_overwrite(self):
        for kind in ("file", "directory", "broken-link"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as directory:
                destination = Path(directory)
                conflict = destination / ".claude/skills/maintain-verification-skill"
                conflict.parent.mkdir(parents=True)
                if kind == "file":
                    conflict.write_text("existing work")
                elif kind == "directory":
                    conflict.mkdir()
                else:
                    conflict.symlink_to("missing-target")
                with self.assertRaisesRegex(ValueError, "Refusing existing"):
                    installer.install(ROOT, destination)
                self.assertTrue(os.path.lexists(conflict))
                self.assertFalse((destination / ".agents").exists())
                if kind == "file":
                    self.assertEqual(conflict.read_text(), "existing work")

    def test_failed_link_creation_rolls_back_links_from_this_run(self):
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            original = Path.symlink_to
            calls = 0

            def fail_second(path, target, **kwargs):
                nonlocal calls
                calls += 1
                if calls == 2:
                    raise OSError("simulated filesystem failure")
                return original(path, target, **kwargs)

            with patch.object(Path, "symlink_to", fail_second):
                with self.assertRaises(OSError):
                    installer.install(ROOT, destination)
            self.assertEqual(list(destination.rglob("SKILL.md")), [])
            self.assertFalse(any(path.is_symlink() for path in destination.rglob("*")))

    def test_redirected_discovery_roots_are_not_modified(self):
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "home"
            other = Path(directory) / "other"
            destination.mkdir()
            other.mkdir()
            (destination / ".agents").symlink_to(other, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "symlinked discovery root"):
                installer.install(ROOT, destination)
            self.assertEqual(list(other.iterdir()), [])


class PackagingTests(unittest.TestCase):
    def copy_repo(self, directory):
        destination = Path(directory)
        shutil.copytree(ROOT / "skills", destination / "skills")
        shutil.copy(ROOT / "LICENSE", destination / "LICENSE")
        return destination

    def test_distribution_is_valid(self):
        self.assertEqual(validator.validate(ROOT), [])

    def test_broken_bundled_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.copy_repo(directory)
            (root / "skills/create-verification-skill/references/hosts.md").unlink()
            errors = validator.validate(root)
            self.assertTrue(any("broken local link" in error for error in errors))

    def test_cross_skill_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.copy_repo(directory)
            entry = root / "skills/create-verification-skill/SKILL.md"
            with entry.open("a") as output:
                output.write("\n[other skill](../maintain-verification-skill/SKILL.md)\n")
            self.assertTrue(any("escapes distributed skill" in error for error in validator.validate(root)))

    def test_malformed_yaml_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.copy_repo(directory)
            entry = root / "skills/create-verification-skill/SKILL.md"
            entry.write_text("---\nname: [unclosed\n---\n")
            self.assertTrue(validator.validate(root))


if __name__ == "__main__":
    unittest.main()
