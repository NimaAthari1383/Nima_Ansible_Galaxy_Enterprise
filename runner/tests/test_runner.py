import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from runner.runner import parse_task_tags, should_ignore, validate_target


class RunnerSafetyTests(unittest.TestCase):
    def test_ignores_git_and_vagrant_state(self):
        root = PROJECT_ROOT
        self.assertTrue(should_ignore(root / ".git/config"))
        self.assertTrue(should_ignore(root / ".vagrant/machines/test/private_key"))
        self.assertTrue(should_ignore(root / ".agents/local-skill.md"))

    def test_watches_playbooks_and_roles(self):
        root = PROJECT_ROOT
        self.assertFalse(should_ignore(root / "playbooks/baseline.yml"))
        self.assertFalse(should_ignore(root / "collections/ansible_collections/nima/platform/roles/linux_baseline/tasks/main.yml"))

    def test_ignores_installed_third_party_collections(self):
        root = PROJECT_ROOT
        self.assertTrue(should_ignore(root / "collections/ansible_collections/community/general/galaxy.yml"))

    def test_ignores_local_inventory_secret_files(self):
        root = PROJECT_ROOT
        self.assertTrue(should_ignore(root / "inventories/lab/group_vars/all/secret.yml"))

    def test_discovers_tags_from_all_plays(self):
        output = "  TASK TAGS: [bootstrap, common]\n  TASK TAGS: []\n  TASK TAGS: [common, docker]\n"
        self.assertEqual(parse_task_tags(output), ["bootstrap", "common", "docker"])
        self.assertEqual(parse_task_tags("No matching hosts"), [])

    def test_rejects_all_target(self):
        self.assertFalse(validate_target("all", {"host1"}, {"web"}))
        self.assertFalse(validate_target("*", {"host1"}, {"web"}))

    def test_accepts_exact_hosts_and_groups(self):
        hosts = {"web-1", "web-2"}
        groups = {"web_servers", "managed_linux"}
        self.assertTrue(validate_target("web-1", hosts, groups))
        self.assertTrue(validate_target("web_servers", hosts, groups))
        self.assertTrue(validate_target("web-1,web-2", hosts, groups))
        self.assertFalse(validate_target("web-1,unknown", hosts, groups))


if __name__ == "__main__":
    unittest.main()
