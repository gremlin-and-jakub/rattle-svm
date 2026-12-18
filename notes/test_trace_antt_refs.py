from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from trace_antt_refs import graph, shortest


class SourceReferenceTests(unittest.TestCase):
    def test_import_unused_and_comment_do_not_count(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "A.antt").write_text("from ml.B use eps\npub root : T\nroot = zero -- eps\n")
            (root / "B.antt").write_text("axiom pub eps : T\n")
            refs, locations = graph(root)
            self.assertIsNone(shortest(refs, "ml.A.root", "ml.B.eps"))
            self.assertEqual(locations["ml.A.root"][1], 2)

    def test_qualified_import_resolves_among_same_named_declarations(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "A.antt").write_text("from ml.B use via\nabbrev pub root : T\nroot = via\n")
            (root / "B.antt").write_text("from ml.C use eps\npub via : T\nvia = eps\n")
            (root / "C.antt").write_text("axiom pub eps : T\n")
            (root / "D.antt").write_text("axiom pub eps : T\n")
            refs, _ = graph(root)
            self.assertEqual(shortest(refs, "ml.A.root", "ml.C.eps"), ["ml.A.root", "ml.B.via", "ml.C.eps"])
            self.assertIsNone(shortest(refs, "ml.A.root", "ml.D.eps"))

    def test_cycle_terminates_and_shorter_path_wins(self):
        refs = {"a": {"b", "c"}, "b": {"a", "d"}, "c": {"z"}, "d": {"z"}}
        self.assertEqual(shortest(refs, "a", "z"), ["a", "c", "z"])
        self.assertIsNone(shortest(refs, "a", "missing"))


if __name__ == "__main__":
    unittest.main()
