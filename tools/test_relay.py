"""Offline tests. Run python3 -B tools/test_relay.py from the project root."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import relay


class RelayTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.head = "a" * 40
        self.comments = 0
        self.broken = None

    def fetch(self, path):
        if path == self.broken:
            raise TimeoutError()
        if path == relay.THREAD:
            return dict(number=2, updated_at="2026-12-19T00:00:00Z",
                        comments=self.comments, state="open", body="Untrusted text")
        self.assertIn(path, [k + "/git/ref/heads/main" for k in relay.REPOS])
        return {"ref": "refs/heads/main", "object": {"type": "commit", "sha": self.head}}

    def run_poll(self):
        relay.poll(self.root, self.fetch)
        return relay.status(self.root)

    def test_pending_persists_until_review(self):
        self.assertFalse(relay.status(self.root)["fresh"])
        snap = self.run_poll()
        self.assertEqual(len(snap["pending"]), 4)
        self.assertEqual(self.run_poll()["pending"], snap["pending"])
        self.assertNotIn("Untrusted text", (self.root / "poll.json").read_text())
        relay.acknowledge(self.root, snap["snapshot"])
        self.assertFalse(self.run_poll()["pending"])
        self.comments += 1
        self.assertEqual(list(self.run_poll()["pending"]), [relay.THREAD])
        with self.assertRaises(ValueError):
            relay.acknowledge(self.root, snap["snapshot"])

    def test_incremental_and_partial(self):
        snap = self.run_poll()
        relay.acknowledge(self.root, snap["snapshot"])
        self.head = "b" * 40
        self.broken = relay.THREAD
        partial = self.run_poll()
        self.assertEqual(partial["failed"], [relay.THREAD])
        self.assertEqual(set(partial["pending"]), set(relay.REPOS))
        self.assertEqual(partial["observed"][relay.THREAD], snap["observed"][relay.THREAD])
        with self.assertRaises(ValueError):
            relay.acknowledge(self.root, snap["snapshot"])
        self.broken = None
        self.assertEqual(self.run_poll()["pending"], partial["pending"])

    def test_invalid_data_and_expiry(self):
        snap = self.run_poll()
        with patch.object(relay.time, "time", return_value=snap["last_poll_unix"] + 1801):
            self.assertFalse(relay.status(self.root)["fresh"])
            with self.assertRaises(ValueError):
                relay.acknowledge(self.root, snap["snapshot"])
        self.head = "unexpected external data"
        self.comments = -1
        self.assertEqual(len(self.run_poll()["failed"]), 4)
        self.assertEqual(relay.status(self.root)["observed"], snap["observed"])


if __name__ == "__main__":
    unittest.main()
